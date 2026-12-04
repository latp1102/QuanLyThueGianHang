"""Hệ thống quản lý thuê gian hàng thương mại — bản demo Streamlit.

Đây là bản demo Python tự chứa (SQLite + dữ liệu mẫu) mô phỏng đầy đủ nghiệp vụ
của đồ án: đăng nhập & phân quyền, quản lý gian hàng, khách thuê, hợp đồng,
hóa đơn, thanh toán trực tuyến và báo cáo doanh thu.

Chạy cục bộ:
    pip install -r requirements.txt
    streamlit run streamlit_app.py
"""

from __future__ import annotations

import calendar
import hashlib
import random
import sqlite3
import tempfile
import time
from datetime import date, datetime, timedelta
from pathlib import Path

import pandas as pd
import streamlit as st

FACE_MODEL_PATH = Path(__file__).resolve().parent / "assets" / "face_detection_yunet_2023mar.onnx"
try:
    import cv2
    import numpy as np

    FACE_DETECTION_READY = FACE_MODEL_PATH.exists()
except Exception:
    cv2 = None
    np = None
    FACE_DETECTION_READY = False

st.set_page_config(
    page_title="Quản lý thuê gian hàng",
    page_icon="🏬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------------------------------- #
# Hằng số hiển thị
# --------------------------------------------------------------------------- #
STATUS_BOOTH = {
    "available": "Còn trống",
    "rented": "Đang thuê",
    "maintenance": "Bảo trì",
}
STATUS_CONTRACT = {
    "active": "Đang hiệu lực",
    "expired": "Đã hết hạn",
    "terminated": "Đã thanh lý",
}
STATUS_INVOICE = {
    "unpaid": "Chưa thanh toán",
    "paid": "Đã thanh toán",
    "overdue": "Quá hạn",
}
STATUS_PAYMENT = {
    "completed": "Thành công",
    "pending": "Chờ xử lý",
    "failed": "Thất bại",
}
PAYMENT_METHOD = {
    "cash": "Tiền mặt",
    "bank_transfer": "Chuyển khoản",
    "vnpay": "VNPay (giả lập)",
    "momo": "MoMo (giả lập)",
}
ROLE_LABEL = {
    "Admin": "Quản trị viên",
    "Manager": "Quản lý vận hành",
    "Staff": "Nhân viên vận hành",
    "Customer": "Khách thuê",
}

PAGE_INFO = {
    "dashboard": ("Tổng quan", ["Admin", "Manager", "Staff"]),
    "booths": ("Gian hàng", ["Admin", "Manager", "Staff"]),
    "customers": ("Khách thuê", ["Admin", "Manager", "Staff"]),
    "contracts": ("Hợp đồng", ["Admin", "Manager", "Staff"]),
    "invoices": ("Hóa đơn", ["Admin", "Manager", "Staff"]),
    "payments": ("Thanh toán", ["Admin", "Manager", "Staff"]),
    "reports": ("Báo cáo doanh thu", ["Admin", "Manager"]),
    "accounts": ("Tài khoản hệ thống", ["Admin"]),
    "portal": ("Cổng khách thuê", ["Customer"]),
}

# --------------------------------------------------------------------------- #
# Cơ sở dữ liệu SQLite
# --------------------------------------------------------------------------- #
SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    full_name TEXT NOT NULL,
    role TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'active',
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS booths (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    area REAL NOT NULL,
    price REAL NOT NULL,
    floor INTEGER NOT NULL,
    zone TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'available',
    description TEXT DEFAULT ''
);
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    phone TEXT NOT NULL,
    id_card TEXT NOT NULL,
    company TEXT DEFAULT '',
    address TEXT DEFAULT '',
    status TEXT NOT NULL DEFAULT 'active'
);
CREATE TABLE IF NOT EXISTS contracts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    contract_code TEXT NOT NULL UNIQUE,
    booth_id INTEGER NOT NULL,
    customer_id INTEGER NOT NULL,
    deposit REAL NOT NULL,
    start_date TEXT NOT NULL,
    end_date TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'active',
    FOREIGN KEY (booth_id) REFERENCES booths (id) ON DELETE RESTRICT,
    FOREIGN KEY (customer_id) REFERENCES customers (id) ON DELETE RESTRICT
);
CREATE TABLE IF NOT EXISTS invoices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    invoice_code TEXT NOT NULL UNIQUE,
    contract_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    amount REAL NOT NULL,
    due_date TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'unpaid',
    created_at TEXT NOT NULL,
    FOREIGN KEY (contract_id) REFERENCES contracts (id) ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS payments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    payment_code TEXT NOT NULL UNIQUE,
    contract_id INTEGER NOT NULL,
    invoice_id INTEGER,
    amount REAL NOT NULL,
    payment_method TEXT NOT NULL,
    payment_date TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'completed',
    FOREIGN KEY (contract_id) REFERENCES contracts (id) ON DELETE CASCADE,
    FOREIGN KEY (invoice_id) REFERENCES invoices (id) ON DELETE SET NULL
);
"""


def _resolve_db_path() -> Path:
    """Chọn thư mục ghi được cho file SQLite (fallback sang thư mục tạm)."""
    candidate = Path(__file__).resolve().parent / "booth_rental.db"
    try:
        candidate.parent.mkdir(parents=True, exist_ok=True)
        probe = candidate.parent / ".streamlit_write_probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return candidate
    except OSError:
        return Path(tempfile.gettempdir()) / "booth_rental.db"


DB_PATH = _resolve_db_path()


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def execute(sql: str, params: tuple = ()) -> int:
    conn = get_conn()
    try:
        cur = conn.execute(sql, params)
        conn.commit()
        return int(cur.lastrowid or 0)
    finally:
        conn.close()


def query_df(sql: str, params: tuple = ()) -> pd.DataFrame:
    conn = get_conn()
    try:
        return pd.read_sql_query(sql, conn, params=params)
    finally:
        conn.close()


def scalar(sql: str, params: tuple = ()):
    conn = get_conn()
    try:
        row = conn.execute(sql, params).fetchone()
        return row[0] if row else None
    finally:
        conn.close()


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def add_months(day: date, months: int) -> date:
    month_index = day.month - 1 + months
    year = day.year + month_index // 12
    month = month_index % 12 + 1
    last_day = calendar.monthrange(year, month)[1]
    return date(year, month, min(day.day, last_day))


def gen_code(prefix: str, digits: int = 4) -> str:
    return f"{prefix}{random.randint(0, 10**digits - 1):0{digits}d}"


def unique_code(prefix: str, digits: int, table: str, column: str) -> str:
    for _ in range(50):
        code = gen_code(prefix, digits)
        if not scalar(f"SELECT 1 FROM {table} WHERE {column} = ?", (code,)):
            return code
    return f"{prefix}{int(datetime.now().timestamp() * 1000)}"


def init_db() -> None:
    conn = get_conn()
    try:
        conn.executescript(SCHEMA_SQL)
        conn.commit()
        if (conn.execute("SELECT COUNT(*) FROM users").fetchone()[0] or 0) == 0:
            seed_data(conn)
            conn.commit()
        conn.execute(
            "UPDATE invoices SET status = 'overdue' "
            "WHERE status = 'unpaid' AND due_date < ?",
            (date.today().isoformat(),),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        conn.rollback()
    finally:
        conn.close()


def seed_data(conn: sqlite3.Connection) -> None:
    random.seed(2026)
    today = date.today()
    now = datetime.now()

    users = [
        ("admin", "admin@booth.vn", "admin123", "Quản trị viên", "Admin"),
        ("manager", "manager@booth.vn", "manager123", "Trần Quản Lý", "Manager"),
        ("staff", "staff@booth.vn", "staff123", "Lê Nhân Viên", "Staff"),
        ("customer", "customer@booth.vn", "customer123", "Nguyễn Văn Khách", "Customer"),
    ]
    for username, email, pw, full_name, role in users:
        conn.execute(
            "INSERT INTO users (username, email, password_hash, full_name, role, status, created_at) "
            "VALUES (?, ?, ?, ?, ?, 'active', ?)",
            (username, email, hash_password(pw), full_name, role, now.isoformat(timespec="seconds")),
        )
    customer_user_id = conn.execute(
        "SELECT id FROM users WHERE username = 'customer'"
    ).fetchone()[0]

    customers = [
        ("Nguyễn Văn Khách", "customer@example.com", "0901234567", "001203001234",
         "Công ty TNHH Khách Hàng", "123 Lê Lợi, Quận 1, TP.HCM"),
        ("Trần Thị Mai", "mai.tran@example.com", "0912345678", "001203005678",
         "Cửa hàng Thời trang Mai", "45 Nguyễn Huệ, Quận 1, TP.HCM"),
        ("Lê Hoàng Nam", "nam.le@example.com", "0923456789", "001203009012",
         "Công ty CP Nam Phát", "78 Hai Bà Trưng, Quận 3, TP.HCM"),
        ("Phạm Thu Hà", "ha.pham@example.com", "0934567890", "001203003456",
         "Công ty TNHH Hà An", "12 Võ Văn Tần, Quận 3, TP.HCM"),
        ("Đỗ Minh Quân", "quan.do@example.com", "0945678901", "001203007890",
         "Shop Quân Mobile", "99 Cách Mạng Tháng 8, Quận 10, TP.HCM"),
        ("Vũ Thị Lan", "lan.vu@example.com", "0956789012", "001203002345",
         "Công ty TNHH Lan Chi", "202 Điện Biên Phủ, Bình Thạnh, TP.HCM"),
    ]
    customer_ids = []
    for name, email, phone, id_card, company, address in customers:
        cur = conn.execute(
            "INSERT INTO customers (user_id, name, email, phone, id_card, company, address, status) "
            "VALUES (NULL, ?, ?, ?, ?, ?, ?, 'active')",
            (name, email, phone, id_card, company, address),
        )
        customer_ids.append(cur.lastrowid)
    conn.execute(
        "UPDATE customers SET user_id = ? WHERE id = ?",
        (customer_user_id, customer_ids[0]),
    )

    booths = [
        ("A101", 1, "A", 24.0, 15000000.0, "Gian hàng góc, mặt tiền khu A"),
        ("A102", 1, "A", 18.0, 12000000.0, "Gần lối vào chính"),
        ("A103", 1, "A", 20.0, 13000000.0, "Khu ẩm thực"),
        ("B101", 1, "B", 16.0, 11000000.0, "Khu thời trang"),
        ("A201", 2, "A", 28.0, 17000000.0, "Diện tích lớn, trần cao"),
        ("B201", 2, "B", 22.0, 14000000.0, "Gần thang cuốn"),
        ("C201", 2, "C", 19.0, 12500000.0, "Khu công nghệ"),
        ("C202", 2, "C", 21.0, 13500000.0, "Đối diện khu vui chơi"),
        ("C301", 3, "C", 26.0, 16000000.0, "View hành lang trung tâm"),
        ("D301", 3, "D", 15.0, 10000000.0, "Gian hàng nhỏ, phù hợp startup"),
        ("D302", 3, "D", 23.0, 14500000.0, "Khu ẩm thực tầng 3"),
        ("D401", 4, "D", 30.0, 18000000.0, "Tầng cao, không gian yên tĩnh"),
        ("D402", 4, "D", 17.0, 11500000.0, "Gần khu giải trí"),
        ("B301", 3, "B", 20.0, 13000000.0, "Khu làm đẹp"),
    ]
    booth_ids = {}
    for name, floor, zone, area, price, desc in booths:
        cur = conn.execute(
            "INSERT INTO booths (name, area, price, floor, zone, status, description) "
            "VALUES (?, ?, ?, ?, ?, 'available', ?)",
            (name, area, price, floor, zone, desc),
        )
        booth_ids[name] = cur.lastrowid

    specs = [
        ("A101", 0, -150, 420, "active"),
        ("A201", 1, -90, 420, "active"),
        ("C301", 2, -240, 420, "active"),
        ("D401", 3, -400, 360, "expired"),
        ("D302", 4, -45, 420, "active"),
        ("B201", 5, -20, 420, "active"),
    ]
    contract_rows = []
    for idx, (booth_name, cust_idx, start_offset, duration, status) in enumerate(specs):
        booth_id = booth_ids[booth_name]
        price = conn.execute("SELECT price FROM booths WHERE id = ?", (booth_id,)).fetchone()[0]
        deposit = round(price * 1.5, -4)
        start = today + timedelta(days=start_offset)
        end = start + timedelta(days=duration)
        code = unique_code(f"HD-{start.year}-{booth_name}-", 4, "contracts", "contract_code")
        cur = conn.execute(
            "INSERT INTO contracts (contract_code, booth_id, customer_id, deposit, start_date, end_date, status) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (code, booth_id, customer_ids[cust_idx], deposit,
             start.isoformat(), end.isoformat(), status),
        )
        contract_id = cur.lastrowid
        contract_rows.append((contract_id, booth_id, price, deposit, start, status, booth_name))
        if status == "active":
            conn.execute("UPDATE booths SET status = 'rented' WHERE id = ?", (booth_id,))

    methods = ["cash", "bank_transfer", "vnpay", "momo"]
    for idx, (contract_id, booth_id, price, deposit, start, status, booth_name) in enumerate(contract_rows):
        dep_due = start + timedelta(days=7)
        dep_code = unique_code("INV-DEP-", 6, "invoices", "invoice_code")
        dep_id = conn.execute(
            "INSERT INTO invoices (invoice_code, contract_id, title, amount, due_date, status, created_at) "
            "VALUES (?, ?, ?, ?, ?, 'paid', ?)",
            (dep_code, contract_id, f"Tiền đặt cọc hợp đồng {booth_name}",
             deposit, dep_due.isoformat(), now.isoformat(timespec="seconds")),
        ).lastrowid
        pay_date = min(dep_due, today)
        conn.execute(
            "INSERT INTO payments (payment_code, contract_id, invoice_id, amount, payment_method, payment_date, status) "
            "VALUES (?, ?, ?, ?, ?, ?, 'completed')",
            (unique_code("PAY-", 6, "payments", "payment_code"), contract_id, dep_id,
             deposit, methods[idx % len(methods)], pay_date.isoformat()),
        )

        for k in range(5):
            period = add_months(date(today.year, today.month, 1), -k)
            due = date(period.year, period.month, 10)
            inv_status = "paid" if k > 0 else "unpaid"
            if k == 0 and idx == 0:
                due = today - timedelta(days=10)
            if k == 0 and idx != 0:
                due = today + timedelta(days=10)
            inv_code = unique_code(
                f"INV-{period.year}{period.month:02d}-", 4, "invoices", "invoice_code"
            )
            inv_id = conn.execute(
                "INSERT INTO invoices (invoice_code, contract_id, title, amount, due_date, status, created_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (inv_code, contract_id,
                 f"Phí thuê {booth_name} tháng {period.month:02d}/{period.year}",
                 price, due.isoformat(), inv_status, now.isoformat(timespec="seconds")),
            ).lastrowid
            if inv_status == "paid":
                paid_on = min(due, today)
                conn.execute(
                    "INSERT INTO payments (payment_code, contract_id, invoice_id, amount, payment_method, payment_date, status) "
                    "VALUES (?, ?, ?, ?, ?, ?, 'completed')",
                    (unique_code("PAY-", 6, "payments", "payment_code"), contract_id, inv_id,
                     price, methods[(idx + k) % len(methods)], paid_on.isoformat()),
                )


# --------------------------------------------------------------------------- #
# Tiện ích hiển thị
# --------------------------------------------------------------------------- #
def money(value) -> str:
    try:
        return f"{float(value):,.0f}".replace(",", ".") + " ₫"
    except (TypeError, ValueError):
        return "0 ₫"


def compact_money(value) -> str:
    value = float(value or 0)
    if value >= 1_000_000_000:
        return f"{value / 1_000_000_000:.1f} tỷ ₫"
    if value >= 1_000_000:
        return f"{value / 1_000_000:.0f} triệu ₫"
    return money(value)


def label_status(value, mapping):
    return mapping.get(value, value)


def ym_label(ym: str) -> str:
    try:
        year, month = ym.split("-")
        return f"T{int(month)}/{year}"
    except (ValueError, AttributeError):
        return str(ym)


def authenticate(username: str, password: str):
    row = query_df(
        "SELECT id, username, email, full_name, role, status FROM users WHERE username = ?",
        (username.strip(),),
    )
    if row.empty:
        return None
    stored = scalar("SELECT password_hash FROM users WHERE username = ?", (username.strip(),))
    if stored != hash_password(password):
        return None
    user = row.iloc[0].to_dict()
    if user.get("status") != "active":
        return None
    return user


def get_user(username: str):
    row = query_df(
        "SELECT id, username, email, full_name, role, status FROM users WHERE username = ?",
        (username,),
    )
    return None if row.empty else row.iloc[0].to_dict()


def quick_login(username: str) -> None:
    user = get_user(username)
    if user and user.get("status") == "active":
        st.session_state.user = user


def logout() -> None:
    st.session_state.pop("user", None)
    try:
        if st.user.is_logged_in:
            st.logout()
    except Exception:
        pass


def get_user_by_email(email: str):
    row = query_df(
        "SELECT id, username, email, full_name, role, status FROM users "
        "WHERE lower(email) = lower(?)",
        (email,),
    )
    return None if row.empty else row.iloc[0].to_dict()


def ensure_oauth_user(email: str, full_name: str, base_username: str):
    if not email:
        return None
    existing = get_user_by_email(email)
    if existing:
        return existing

    base = "".join(ch for ch in (base_username or "oauth").lower() if ch.isalnum()) or "oauth"
    username = base
    suffix = 0
    while get_user(username):
        suffix += 1
        username = f"{base}{suffix}"

    random_password = hashlib.sha256(
        f"{email}{datetime.now().isoformat()}".encode("utf-8")
    ).hexdigest()[:16]
    execute(
        "INSERT INTO users (username, email, password_hash, full_name, role, status, created_at) "
        "VALUES (?, ?, ?, ?, 'Manager', 'active', ?)",
        (username, email.lower(), hash_password(random_password), full_name,
         datetime.now().isoformat(timespec="seconds")),
    )
    return get_user_by_email(email)


def demo_oauth_login(provider: str) -> None:
    profiles = {
        "google": ("google.demo@booth.vn", "Google Demo", "google_demo"),
        "facebook": ("facebook.demo@booth.vn", "Facebook Demo", "facebook_demo"),
    }
    email, full_name, base = profiles[provider]
    user = ensure_oauth_user(email, full_name, base)
    if user and user.get("status") == "active":
        st.session_state.user = user


def auth_section():
    try:
        return st.secrets.get("auth", {})
    except Exception:
        return {}


def google_oauth_ready() -> bool:
    auth = auth_section()
    return "google" in auth or (
        "client_id" in auth and "client_secret" in auth
    )


def start_google_login() -> None:
    auth = auth_section()
    if "google" in auth:
        st.login("google")
    elif "client_id" in auth and "client_secret" in auth:
        st.login()
    else:
        demo_oauth_login("google")
        st.rerun()


def oidc_logged_in() -> bool:
    try:
        return bool(st.user.is_logged_in)
    except Exception:
        return False


def login_from_oidc():
    try:
        email = st.user.email
        name = st.user.name or (email.split("@")[0] if email else "OAuth User")
    except Exception:
        return None
    if not email:
        return None
    user = ensure_oauth_user(email, name, email.split("@")[0])
    if user and user.get("status") == "active":
        st.session_state.user = user
        return user
    return None


def available_customers():
    return query_df("SELECT id, name, email FROM customers WHERE status = 'active' ORDER BY name")


def booth_name_map() -> dict:
    df = query_df("SELECT id, name FROM booths")
    return {int(r.id): r.name for r in df.itertuples()}


# --------------------------------------------------------------------------- #
# Quét khuôn mặt (demo)
# --------------------------------------------------------------------------- #
@st.cache_resource(show_spinner=False)
def _face_detector():
    return cv2.FaceDetectorYN.create(
        str(FACE_MODEL_PATH), "", (320, 320), 0.9, 0.3, 5000
    )


def count_faces(image_bytes: bytes) -> int:
    if not FACE_DETECTION_READY:
        return 1
    arr = np.frombuffer(image_bytes, np.uint8)
    image = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    if image is None:
        return 0
    height, width = image.shape[:2]
    detector = _face_detector()
    detector.setInputSize((width, height))
    _, faces = detector.detect(image)
    return 0 if faces is None else int(len(faces))


def render_face_scan() -> None:
    st.subheader("Quét khuôn mặt")
    st.caption(
        "Đưa khuôn mặt vào giữa khung hình, đủ ánh sáng rồi bấm nút chụp của camera. "
        "Ảnh chỉ dùng để nhận diện trong phiên demo."
    )
    if not FACE_DETECTION_READY:
        st.caption(
            "Thiếu model/thư viện nhận diện trên máy chủ, hệ thống đang mô phỏng "
            "xác thực thành công."
        )
    with st.container(border=True):
        photo = st.camera_input("Camera quét khuôn mặt", key="face_camera")
        if photo is None:
            st.info("Chưa có ảnh. Hãy bật camera và chụp khuôn mặt để bắt đầu quét.")
        else:
            progress = st.progress(10, text="Đang tải khung hình...")
            time.sleep(0.2)
            progress.progress(45, text="Đang phát hiện khuôn mặt...")
            time.sleep(0.3)
            try:
                faces = count_faces(photo.getvalue())
            except Exception:
                faces = 0
            progress.progress(100, text="Đã quét xong")
            if faces > 0:
                st.success(f"Phát hiện {faces} khuôn mặt. Xác thực thành công!")
                time.sleep(0.5)
                quick_login("customer")
                st.session_state.pop("face_scan", None)
                st.rerun()
            else:
                st.error(
                    "Không phát hiện khuôn mặt rõ ràng. Vui lòng chụp lại, "
                    "giữ khuôn mặt chính giữa và đủ ánh sáng."
                )
        if st.button("Hủy quét", key="face_cancel", width="stretch"):
            st.session_state.pop("face_scan", None)
            st.rerun()


# --------------------------------------------------------------------------- #
# Trang: Đăng nhập
# --------------------------------------------------------------------------- #
def render_login() -> None:
    st.title("🏬 Hệ thống quản lý thuê gian hàng")
    st.caption("Bản demo Streamlit mô phỏng đầy đủ nghiệp vụ của đồ án tốt nghiệp")
    if st.session_state.get("face_scan"):
        render_face_scan()
        return

    left, right = st.columns([1.1, 1], gap="large")
    with left:
        with st.container(border=True):
            st.subheader("Đăng nhập")
            with st.form("login_form"):
                username = st.text_input("Tên đăng nhập", key="login_username")
                password = st.text_input("Mật khẩu", type="password", key="login_password")
                submitted = st.form_submit_button(
                    "Đăng nhập", type="primary", width="stretch"
                )
            if submitted:
                user = authenticate(username, password)
                if user:
                    st.session_state.user = user
                    st.rerun()
                else:
                    st.error("Tên đăng nhập hoặc mật khẩu không đúng.")

    with right:
        with st.container(border=True):
            st.subheader("Tài khoản demo")
            st.caption("Nhấn để đăng nhập nhanh bằng một vai trò có sẵn.")
            demo_accounts = [
                ("admin", "Quản trị viên", "Toàn quyền hệ thống"),
                ("manager", "Quản lý vận hành", "Quản lý, báo cáo doanh thu"),
                ("staff", "Nhân viên vận hành", "Nghiệp vụ hàng ngày"),
                ("customer", "Khách thuê", "Cổng tra cứu & thanh toán"),
            ]
            for username, title, desc in demo_accounts:
                st.button(
                    f"{title} — {username}",
                    key=f"quick_{username}",
                    width="stretch",
                    on_click=quick_login,
                    args=(username,),
                    help=desc,
                )
            st.caption("Mật khẩu dạng `username + 123`.")

    st.space("small")
    st.caption("Hoặc tiếp tục với")
    g1, g2, g3 = st.columns(3)
    if g1.button(
        "Đăng nhập với Google", key="oauth_google", width="stretch",
        icon=":material/mail:",
    ):
        start_google_login()
    if g2.button(
        "Đăng nhập với Facebook", key="oauth_facebook", width="stretch",
        icon=":material/thumb_up:",
    ):
        demo_oauth_login("facebook")
        st.rerun()
    if g3.button(
        "Khuôn mặt (AI)", key="oauth_face", width="stretch",
        icon=":material/face:",
    ):
        st.session_state.face_scan = True
        st.rerun()
    if google_oauth_ready():
        st.caption("Google OAuth thật đã cấu hình qua `[auth]` trong `.streamlit/secrets.toml`.")
    else:
        st.caption(
            "Google/Facebook đang ở chế độ demo. Cấu hình `[auth]` trong "
            "`.streamlit/secrets.toml` để bật Google OAuth thật."
        )


# --------------------------------------------------------------------------- #
# Trang: Tổng quan
# --------------------------------------------------------------------------- #
def page_dashboard(user) -> None:
    st.title("Tổng quan")
    st.caption("Bức tranh vận hành trung tâm thương mại")

    total_booths = scalar("SELECT COUNT(*) FROM booths") or 0
    rented = scalar("SELECT COUNT(*) FROM booths WHERE status = 'rented'") or 0
    available = scalar("SELECT COUNT(*) FROM booths WHERE status = 'available'") or 0
    revenue = scalar("SELECT COALESCE(SUM(amount), 0) FROM payments WHERE status = 'completed'") or 0
    outstanding = scalar(
        "SELECT COALESCE(SUM(amount), 0) FROM invoices WHERE status IN ('unpaid', 'overdue')"
    ) or 0
    occupancy = (rented / total_booths * 100) if total_booths else 0

    cols = st.columns(5)
    cols[0].metric("Tổng gian hàng", f"{total_booths}", border=True, height="stretch")
    cols[1].metric("Đang cho thuê", f"{rented}", border=True, height="stretch")
    cols[2].metric("Còn trống", f"{available}", border=True, height="stretch")
    cols[3].metric(
        "Tỷ lệ lấp đầy", f"{occupancy:.1f}%", border=True, height="stretch"
    )
    cols[4].metric(
        "Tổng doanh thu", compact_money(revenue), border=True, height="stretch"
    )

    st.space("small")
    c_left, c_right = st.columns([1.6, 1])

    with c_left:
        with st.container(border=True):
            st.subheader("Doanh thu 6 tháng gần nhất")
            rev = query_df(
                "SELECT substr(payment_date, 1, 7) AS ym, SUM(amount) AS total "
                "FROM payments WHERE status = 'completed' "
                "GROUP BY ym ORDER BY ym DESC LIMIT 6"
            )
            if rev.empty:
                st.info("Chưa có dữ liệu thanh toán.")
            else:
                rev = rev.sort_values("ym")
                rev["Tháng"] = rev["ym"].map(ym_label)
                rev["Doanh thu"] = rev["total"].astype(float)
                st.echarts_chart(
                    {
                        "tooltip": {"trigger": "axis", "valueFormatter": "compact"},
                        "grid": {"left": "3%", "right": "4%", "containLabel": True},
                        "dataset": {"source": rev[["Tháng", "Doanh thu"]]},
                        "xAxis": {"type": "category"},
                        "yAxis": {"type": "value"},
                        "series": [
                            {
                                "name": "Doanh thu",
                                "type": "bar",
                                "encode": {"x": "Tháng", "y": "Doanh thu"},
                            }
                        ],
                    },
                    height=300,
                    alt="Doanh thu theo tháng trong 6 tháng gần nhất, xu hướng tăng dần",
                )

    with c_right:
        with st.container(border=True):
            st.subheader("Hiện trạng gian hàng")
            occ = query_df("SELECT status, COUNT(*) AS n FROM booths GROUP BY status")
            if occ.empty:
                st.info("Chưa có gian hàng.")
            else:
                pie_data = [
                    {"name": STATUS_BOOTH.get(r.status, r.status), "value": int(r.n)}
                    for r in occ.itertuples()
                ]
                st.echarts_chart(
                    {
                        "tooltip": {"trigger": "item"},
                        "legend": {"bottom": 0},
                        "series": [
                            {
                                "type": "pie",
                                "radius": ["45%", "72%"],
                                "data": pie_data,
                                "label": {"formatter": "{b}: {c}"},
                            }
                        ],
                    },
                    height=300,
                    alt="Tỷ lệ gian hàng theo trạng thái còn trống, đang thuê và bảo trì",
                )

    st.space("small")
    with st.container(border=True):
        st.subheader("Hóa đơn cần thu")
        inv = query_df(
            "SELECT i.invoice_code AS 'Mã hóa đơn', b.name AS 'Gian hàng', "
            "c.name AS 'Khách thuê', i.amount AS 'Số tiền', i.due_date AS 'Hạn thanh toán', "
            "i.status AS 'Trạng thái' "
            "FROM invoices i "
            "JOIN contracts ct ON ct.id = i.contract_id "
            "JOIN booths b ON b.id = ct.booth_id "
            "JOIN customers c ON c.id = ct.customer_id "
            "WHERE i.status IN ('unpaid', 'overdue') ORDER BY i.due_date LIMIT 12"
        )
        if inv.empty:
            st.success("Không có hóa đơn nào cần thu.")
        else:
            inv["Số tiền"] = inv["Số tiền"].astype(float)
            inv["Hạn thanh toán"] = pd.to_datetime(inv["Hạn thanh toán"]).dt.date
            inv["Trạng thái"] = inv["Trạng thái"].map(STATUS_INVOICE)
            st.dataframe(
                inv,
                hide_index=True,
                alt="Danh sách hóa đơn chưa thanh toán hoặc quá hạn",
                column_config={
                    "Số tiền": st.column_config.NumberColumn(format="%d ₫"),
                    "Hạn thanh toán": st.column_config.DateColumn(format="DD/MM/YYYY"),
                },
            )
    st.caption(f"Tổng công nợ hiện tại: **{money(outstanding)}**")


# --------------------------------------------------------------------------- #
# Trang: Gian hàng
# --------------------------------------------------------------------------- #
def page_booths(user) -> None:
    st.title("Quản lý gian hàng")
    role = user["role"]

    with st.container(horizontal=True, vertical_alignment="bottom"):
        q = st.text_input(
            "Tìm kiếm", placeholder="Tên gian hàng…", label_visibility="collapsed"
        )
        floor = st.selectbox("Tầng", ["Tất cả", "1", "2", "3", "4"])
        zone = st.selectbox("Khu vực", ["Tất cả", "A", "B", "C", "D"])
        status = st.selectbox(
            "Trạng thái", ["Tất cả"] + list(STATUS_BOOTH.keys()),
            format_func=lambda x: x if x == "Tất cả" else STATUS_BOOTH.get(x, x),
        )

    df = query_df("SELECT * FROM booths ORDER BY name")
    if q:
        df = df[df["name"].str.contains(q, case=False, na=False)]
    if floor != "Tất cả":
        df = df[df["floor"] == int(floor)]
    if zone != "Tất cả":
        df = df[df["zone"] == zone]
    if status != "Tất cả":
        df = df[df["status"] == status]

    display = df.rename(
        columns={
            "name": "Tên gian hàng",
            "floor": "Tầng",
            "zone": "Khu",
            "area": "Diện tích (m²)",
            "price": "Giá thuê / tháng",
            "status": "Trạng thái",
            "description": "Mô tả",
        }
    )
    if not display.empty:
        display = display[["Tên gian hàng", "Tầng", "Khu", "Diện tích (m²)",
                           "Giá thuê / tháng", "Trạng thái", "Mô tả"]]
        display["Trạng thái"] = display["Trạng thái"].map(STATUS_BOOTH)
        display["Giá thuê / tháng"] = display["Giá thuê / tháng"].astype(float)
        st.dataframe(
            display,
            hide_index=True,
            alt="Danh sách gian hàng kèm tầng, khu vực, diện tích, giá thuê và trạng thái",
            column_config={
                "Giá thuê / tháng": st.column_config.NumberColumn(format="%d ₫"),
                "Diện tích (m²)": st.column_config.NumberColumn(format="%.1f"),
            },
        )
    else:
        st.info("Không tìm thấy gian hàng phù hợp.")

    can_write = role in ("Admin", "Manager")
    if not can_write:
        return

    st.divider()
    with st.expander("Thêm gian hàng mới"):
        with st.form("add_booth_form", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            name = c1.text_input("Tên gian hàng")
            floor_new = c2.number_input("Tầng", min_value=1, max_value=10, value=1, step=1)
            zone_new = c3.selectbox("Khu vực", ["A", "B", "C", "D"])
            c4, c5 = st.columns(2)
            area_new = c4.number_input("Diện tích (m²)", min_value=1.0, value=20.0, step=1.0)
            price_new = c5.number_input(
                "Giá thuê / tháng (₫)", min_value=0.0, value=12000000.0, step=500000.0
            )
            desc_new = st.text_area("Mô tả", height=80)
            if st.form_submit_button("Lưu gian hàng", type="primary"):
                if not name.strip():
                    st.error("Vui lòng nhập tên gian hàng.")
                else:
                    try:
                        execute(
                            "INSERT INTO booths (name, area, price, floor, zone, status, description) "
                            "VALUES (?, ?, ?, ?, ?, 'available', ?)",
                            (name.strip(), area_new, price_new, int(floor_new), zone_new, desc_new),
                        )
                        st.success(f"Đã thêm gian hàng {name}.")
                        st.rerun()
                    except sqlite3.IntegrityError:
                        st.error("Tên gian hàng đã tồn tại.")

    st.space("small")
    with st.expander("Chỉnh sửa / xóa gian hàng"):
        options = df["id"].astype(str).tolist()
        if not options:
            st.info("Không có gian hàng để chỉnh sửa (hãy xóa bộ lọc).")
        else:
            name_map = dict(zip(df["id"].astype(str), df["name"]))
            bid = st.selectbox(
                "Chọn gian hàng", options, format_func=lambda i, m=name_map: m.get(i, str(i)),
                key="edit_booth_select",
            )
            row = query_df("SELECT * FROM booths WHERE id = ?", (int(bid),)).iloc[0]
            with st.form(f"edit_booth_form_{bid}"):
                c1, c2, c3 = st.columns(3)
                e_name = c1.text_input("Tên", value=row["name"], key=f"e_name_{bid}")
                e_floor = c2.number_input(
                    "Tầng", min_value=1, max_value=10, value=int(row["floor"]), step=1,
                    key=f"e_floor_{bid}",
                )
                e_zone = c3.selectbox(
                    "Khu vực", ["A", "B", "C", "D"],
                    index=["A", "B", "C", "D"].index(row["zone"]) if row["zone"] in "ABCD" else 0,
                    key=f"e_zone_{bid}",
                )
                c4, c5 = st.columns(2)
                e_area = c4.number_input(
                    "Diện tích (m²)", min_value=1.0, value=float(row["area"]), step=1.0,
                    key=f"e_area_{bid}",
                )
                e_price = c5.number_input(
                    "Giá thuê / tháng (₫)", min_value=0.0, value=float(row["price"]),
                    step=500000.0, key=f"e_price_{bid}",
                )
                e_status = st.selectbox(
                    "Trạng thái", list(STATUS_BOOTH.keys()),
                    index=list(STATUS_BOOTH.keys()).index(row["status"]),
                    format_func=lambda x: STATUS_BOOTH.get(x, x), key=f"e_status_{bid}",
                )
                e_desc = st.text_area(
                    "Mô tả", value=row["description"] or "", height=80, key=f"e_desc_{bid}"
                )
                if st.form_submit_button("Cập nhật gian hàng", type="primary"):
                    try:
                        execute(
                            "UPDATE booths SET name = ?, area = ?, price = ?, floor = ?, "
                            "zone = ?, status = ?, description = ? WHERE id = ?",
                            (e_name.strip(), e_area, e_price, int(e_floor), e_zone,
                             e_status, e_desc, int(bid)),
                        )
                        st.success("Đã cập nhật gian hàng.")
                        st.rerun()
                    except sqlite3.IntegrityError:
                        st.error("Tên gian hàng đã tồn tại.")

            if role == "Admin":
                confirm = st.checkbox(
                    "Tôi chắc chắn muốn xóa gian hàng này", key=f"confirm_del_booth_{bid}"
                )
                if st.button(
                    "Xóa gian hàng", type="primary", disabled=not confirm,
                    key=f"del_booth_{bid}",
                ):
                    try:
                        execute("DELETE FROM booths WHERE id = ?", (int(bid),))
                        st.success("Đã xóa gian hàng.")
                        st.rerun()
                    except sqlite3.IntegrityError:
                        st.error("Không thể xóa: gian hàng đang có hợp đồng liên quan.")


# --------------------------------------------------------------------------- #
# Trang: Khách thuê
# --------------------------------------------------------------------------- #
def page_customers(user) -> None:
    st.title("Quản lý khách thuê")
    role = user["role"]

    q = st.text_input(
        "Tìm kiếm khách thuê", placeholder="Tên, email hoặc số điện thoại…",
        label_visibility="collapsed",
    )
    df = query_df("SELECT * FROM customers ORDER BY name")
    if q:
        mask = (
            df["name"].str.contains(q, case=False, na=False)
            | df["email"].str.contains(q, case=False, na=False)
            | df["phone"].str.contains(q, case=False, na=False)
        )
        df = df[mask]

    display = df.rename(
        columns={
            "name": "Họ tên",
            "email": "Email",
            "phone": "Điện thoại",
            "id_card": "Số CCCD",
            "company": "Doanh nghiệp",
            "address": "Địa chỉ",
            "status": "Trạng thái",
        }
    )
    if not display.empty:
        display["Trạng thái"] = display["Trạng thái"].map(
            {"active": "Đang hoạt động", "inactive": "Ngừng hoạt động"}
        )
        st.dataframe(
            display[["Họ tên", "Email", "Điện thoại", "Số CCCD", "Doanh nghiệp",
                     "Địa chỉ", "Trạng thái"]],
            hide_index=True,
            alt="Danh sách hồ sơ khách thuê",
        )
    else:
        st.info("Không có khách thuê phù hợp.")

    can_write = role in ("Admin", "Manager", "Staff")
    if not can_write:
        return

    st.divider()
    with st.expander("Thêm khách thuê mới"):
        with st.form("add_customer_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            name = c1.text_input("Họ và tên")
            email = c2.text_input("Email")
            c3, c4 = st.columns(2)
            phone = c3.text_input("Số điện thoại")
            id_card = c4.text_input("Số CCCD (12 chữ số)")
            c5, c6 = st.columns(2)
            company = c5.text_input("Doanh nghiệp (nếu có)")
            address = c6.text_input("Địa chỉ")
            if st.form_submit_button("Lưu khách thuê", type="primary"):
                errors = []
                if not name.strip():
                    errors.append("Họ tên không được để trống.")
                if "@" not in email or "." not in email:
                    errors.append("Email không hợp lệ.")
                if not id_card.isdigit() or len(id_card) != 12:
                    errors.append("Số CCCD phải gồm đúng 12 chữ số.")
                if not phone.isdigit() or len(phone) < 9:
                    errors.append("Số điện thoại không hợp lệ.")
                if errors:
                    for err in errors:
                        st.error(err)
                else:
                    try:
                        execute(
                            "INSERT INTO customers (name, email, phone, id_card, company, address, status) "
                            "VALUES (?, ?, ?, ?, ?, ?, 'active')",
                            (name.strip(), email.strip(), phone.strip(), id_card.strip(),
                             company.strip(), address.strip()),
                        )
                        st.success(f"Đã thêm khách thuê {name}.")
                        st.rerun()
                    except sqlite3.IntegrityError:
                        st.error("Email này đã tồn tại trên hệ thống.")

    st.space("small")
    can_delete = role in ("Admin", "Manager")
    with st.expander("Chỉnh sửa / xóa khách thuê"):
        options = df["id"].astype(str).tolist()
        if not options:
            st.info("Không có khách thuê để chỉnh sửa (hãy xóa bộ lọc).")
        else:
            name_map = dict(zip(df["id"].astype(str), df["name"]))
            cid = st.selectbox(
                "Chọn khách thuê", options,
                format_func=lambda i, m=name_map: m.get(i, str(i)), key="edit_customer_select",
            )
            row = query_df("SELECT * FROM customers WHERE id = ?", (int(cid),)).iloc[0]
            with st.form(f"edit_customer_form_{cid}"):
                c1, c2 = st.columns(2)
                e_name = c1.text_input("Họ và tên", value=row["name"], key=f"c_name_{cid}")
                e_email = c2.text_input("Email", value=row["email"], key=f"c_email_{cid}")
                c3, c4 = st.columns(2)
                e_phone = c3.text_input("Điện thoại", value=row["phone"], key=f"c_phone_{cid}")
                e_idcard = c4.text_input("Số CCCD", value=row["id_card"], key=f"c_id_{cid}")
                c5, c6 = st.columns(2)
                e_company = c5.text_input(
                    "Doanh nghiệp", value=row["company"] or "", key=f"c_company_{cid}"
                )
                e_address = c6.text_input(
                    "Địa chỉ", value=row["address"] or "", key=f"c_address_{cid}"
                )
                e_status = st.selectbox(
                    "Trạng thái", ["active", "inactive"],
                    index=0 if row["status"] == "active" else 1,
                    format_func=lambda x: "Đang hoạt động" if x == "active" else "Ngừng hoạt động",
                    key=f"c_status_{cid}",
                )
                if st.form_submit_button("Cập nhật khách thuê", type="primary"):
                    try:
                        execute(
                            "UPDATE customers SET name = ?, email = ?, phone = ?, id_card = ?, "
                            "company = ?, address = ?, status = ? WHERE id = ?",
                            (e_name.strip(), e_email.strip(), e_phone.strip(), e_idcard.strip(),
                             e_company.strip(), e_address.strip(), e_status, int(cid)),
                        )
                        st.success("Đã cập nhật khách thuê.")
                        st.rerun()
                    except sqlite3.IntegrityError:
                        st.error("Email này đã tồn tại trên hệ thống.")

            if can_delete:
                confirm = st.checkbox(
                    "Tôi chắc chắn muốn xóa khách thuê này", key=f"confirm_del_cust_{cid}"
                )
                if st.button(
                    "Xóa khách thuê", type="primary", disabled=not confirm,
                    key=f"del_cust_{cid}",
                ):
                    try:
                        execute("DELETE FROM customers WHERE id = ?", (int(cid),))
                        st.success("Đã xóa khách thuê.")
                        st.rerun()
                    except sqlite3.IntegrityError:
                        st.error("Không thể xóa: khách thuê đang có hợp đồng liên quan.")


# --------------------------------------------------------------------------- #
# Trang: Hợp đồng
# --------------------------------------------------------------------------- #
def page_contracts(user) -> None:
    st.title("Quản lý hợp đồng")
    role = user["role"]

    status = st.selectbox(
        "Trạng thái", ["Tất cả"] + list(STATUS_CONTRACT.keys()),
        format_func=lambda x: x if x == "Tất cả" else STATUS_CONTRACT.get(x, x),
    )
    sql = (
        "SELECT ct.id, ct.contract_code AS 'Mã hợp đồng', b.name AS 'Gian hàng', "
        "c.name AS 'Khách thuê', ct.deposit AS 'Tiền cọc', "
        "ct.start_date AS 'Ngày bắt đầu', ct.end_date AS 'Ngày kết thúc', "
        "ct.status AS 'status' "
        "FROM contracts ct "
        "JOIN booths b ON b.id = ct.booth_id "
        "JOIN customers c ON c.id = ct.customer_id "
    )
    params: tuple = ()
    if status != "Tất cả":
        sql += "WHERE ct.status = ? "
        params = (status,)
    sql += "ORDER BY ct.start_date DESC"
    df = query_df(sql, params)
    if not df.empty:
        df["Trạng thái"] = df["status"].map(STATUS_CONTRACT)
        df["Tiền cọc"] = df["Tiền cọc"].astype(float)
        df["Ngày bắt đầu"] = pd.to_datetime(df["Ngày bắt đầu"]).dt.date
        df["Ngày kết thúc"] = pd.to_datetime(df["Ngày kết thúc"]).dt.date
        st.dataframe(
            df[["Mã hợp đồng", "Gian hàng", "Khách thuê", "Tiền cọc",
                "Ngày bắt đầu", "Ngày kết thúc", "Trạng thái"]],
            hide_index=True,
            alt="Danh sách hợp đồng thuê gian hàng",
            column_config={
                "Tiền cọc": st.column_config.NumberColumn(format="%d ₫"),
                "Ngày bắt đầu": st.column_config.DateColumn(format="DD/MM/YYYY"),
                "Ngày kết thúc": st.column_config.DateColumn(format="DD/MM/YYYY"),
            },
        )
    else:
        st.info("Không có hợp đồng phù hợp.")

    if role not in ("Admin", "Manager", "Staff"):
        return

    st.divider()
    with st.expander("Ký hợp đồng mới"):
        available_booths = query_df(
            "SELECT id, name, price FROM booths WHERE status = 'available' ORDER BY name"
        )
        customers = available_customers()
        if available_booths.empty:
            st.warning("Hiện không còn gian hàng trống để ký hợp đồng.")
        elif customers.empty:
            st.warning("Chưa có khách thuê để ký hợp đồng.")
        else:
            with st.form("add_contract_form"):
                booth_map = dict(zip(available_booths["id"].astype(str), available_booths["name"]))
                cust_map = dict(zip(customers["id"].astype(str), customers["name"]))
                booth_id = st.selectbox(
                    "Gian hàng", available_booths["id"].astype(str).tolist(),
                    format_func=lambda i, m=booth_map: m.get(i, str(i)),
                )
                customer_id = st.selectbox(
                    "Khách thuê", customers["id"].astype(str).tolist(),
                    format_func=lambda i, m=cust_map: m.get(i, str(i)),
                )
                c1, c2 = st.columns(2)
                start = c1.date_input("Ngày bắt đầu", value=date.today())
                end = c2.date_input("Ngày kết thúc", value=today_plus(365))
                deposit = st.number_input(
                    "Tiền đặt cọc (₫)", min_value=0.0, value=20000000.0, step=1000000.0
                )
                if st.form_submit_button("Ký hợp đồng", type="primary"):
                    if end <= start:
                        st.error("Ngày kết thúc phải sau ngày bắt đầu.")
                    else:
                        booth_row = query_df(
                            "SELECT name, status FROM booths WHERE id = ?", (int(booth_id),)
                        ).iloc[0]
                        if booth_row["status"] != "available":
                            st.error("Gian hàng không còn trống.")
                        else:
                            code = unique_code(
                                f"HD-{start.year}-{booth_row['name']}-", 4,
                                "contracts", "contract_code",
                            )
                            contract_id = execute(
                                "INSERT INTO contracts (contract_code, booth_id, customer_id, deposit, "
                                "start_date, end_date, status) VALUES (?, ?, ?, ?, ?, ?, 'active')",
                                (code, int(booth_id), int(customer_id), deposit,
                                 start.isoformat(), end.isoformat()),
                            )
                            execute(
                                "UPDATE booths SET status = 'rented' WHERE id = ?", (int(booth_id),)
                            )
                            execute(
                                "INSERT INTO invoices (invoice_code, contract_id, title, amount, "
                                "due_date, status, created_at) VALUES (?, ?, ?, ?, ?, 'unpaid', ?)",
                                (unique_code("INV-DEP-", 6, "invoices", "invoice_code"),
                                 contract_id, f"Tiền đặt cọc hợp đồng {booth_row['name']}",
                                 deposit, (start + timedelta(days=7)).isoformat(),
                                 datetime.now().isoformat(timespec="seconds")),
                            )
                            st.success(f"Đã ký hợp đồng {code} và tạo hóa đơn đặt cọc.")
                            st.rerun()

    st.space("small")
    with st.expander("Gia hạn hợp đồng"):
        active = query_df(
            "SELECT ct.id, ct.contract_code, ct.end_date, b.name AS booth_name "
            "FROM contracts ct JOIN booths b ON b.id = ct.booth_id "
            "WHERE ct.status = 'active' ORDER BY ct.end_date"
        )
        if active.empty:
            st.info("Không có hợp đồng đang hiệu lực.")
        else:
            labels = {
                str(r.id): f"{r.contract_code} — {r.booth_name}"
                for r in active.itertuples()
            }
            cid = st.selectbox(
                "Chọn hợp đồng", list(labels.keys()),
                format_func=lambda i, m=labels: m.get(i, str(i)), key="extend_contract_select",
            )
            current_end = pd.to_datetime(
                active.loc[active["id"].astype(str) == cid, "end_date"].iloc[0]
            ).date()
            new_end = st.date_input(
                "Ngày kết thúc mới", value=current_end + timedelta(days=365),
                key="extend_new_end",
            )
            if st.button("Gia hạn", key="extend_btn", type="primary"):
                if new_end <= current_end:
                    st.error("Ngày kết thúc mới phải sau ngày hiện tại của hợp đồng.")
                else:
                    execute(
                        "UPDATE contracts SET end_date = ? WHERE id = ?",
                        (new_end.isoformat(), int(cid)),
                    )
                    st.success("Đã gia hạn hợp đồng.")
                    st.rerun()

    if role in ("Admin", "Manager"):
        st.space("small")
        with st.expander("Thanh lý hợp đồng"):
            active = query_df(
                "SELECT ct.id, ct.contract_code, b.name AS booth_name, ct.booth_id "
                "FROM contracts ct JOIN booths b ON b.id = ct.booth_id "
                "WHERE ct.status = 'active' ORDER BY ct.contract_code"
            )
            if active.empty:
                st.info("Không có hợp đồng đang hiệu lực.")
            else:
                labels = {
                    str(r.id): f"{r.contract_code} — {r.booth_name}"
                    for r in active.itertuples()
                }
                cid = st.selectbox(
                    "Chọn hợp đồng", list(labels.keys()),
                    format_func=lambda i, m=labels: m.get(i, str(i)), key="terminate_contract_select",
                )
                confirm = st.checkbox(
                    "Hợp đồng sẽ kết thúc trước hạn và giải phóng gian hàng",
                    key="terminate_confirm",
                )
                if st.button(
                    "Thanh lý hợp đồng", type="primary", disabled=not confirm,
                    key="terminate_btn",
                ):
                    booth_id = int(
                        active.loc[active["id"].astype(str) == cid, "booth_id"].iloc[0]
                    )
                    execute(
                        "UPDATE contracts SET status = 'terminated' WHERE id = ?", (int(cid),)
                    )
                    execute(
                        "UPDATE booths SET status = 'available' WHERE id = ?", (booth_id,)
                    )
                    st.success("Đã thanh lý hợp đồng và giải phóng gian hàng.")
                    st.rerun()


def today_plus(days: int) -> date:
    return date.today() + timedelta(days=days)


# --------------------------------------------------------------------------- #
# Trang: Hóa đơn
# --------------------------------------------------------------------------- #
def page_invoices(user) -> None:
    st.title("Quản lý hóa đơn")
    role = user["role"]

    status = st.selectbox(
        "Trạng thái", ["Tất cả"] + list(STATUS_INVOICE.keys()),
        format_func=lambda x: x if x == "Tất cả" else STATUS_INVOICE.get(x, x),
    )
    sql = (
        "SELECT i.id, i.invoice_code AS 'Mã hóa đơn', b.name AS 'Gian hàng', "
        "c.name AS 'Khách thuê', i.title AS 'Nội dung', i.amount AS 'Số tiền', "
        "i.due_date AS 'Hạn thanh toán', i.status AS 'status' "
        "FROM invoices i "
        "JOIN contracts ct ON ct.id = i.contract_id "
        "JOIN booths b ON b.id = ct.booth_id "
        "JOIN customers c ON c.id = ct.customer_id "
    )
    params: tuple = ()
    if status != "Tất cả":
        sql += "WHERE i.status = ? "
        params = (status,)
    sql += "ORDER BY i.due_date DESC"
    df = query_df(sql, params)

    c1, c2, c3 = st.columns(3)
    c1.metric(
        "Tổng hóa đơn", len(df), border=True, height="stretch"
    )
    c2.metric(
        "Chưa thu",
        money(df.loc[df["status"].isin(["unpaid", "overdue"]), "Số tiền"].sum())
        if not df.empty else money(0),
        border=True,
        height="stretch",
    )
    c3.metric(
        "Đã thu",
        money(df.loc[df["status"] == "paid", "Số tiền"].sum())
        if not df.empty else money(0),
        border=True,
        height="stretch",
    )

    if not df.empty:
        view = df.copy()
        view["Trạng thái"] = view["status"].map(STATUS_INVOICE)
        view["Số tiền"] = view["Số tiền"].astype(float)
        view["Hạn thanh toán"] = pd.to_datetime(view["Hạn thanh toán"]).dt.date
        st.dataframe(
            view[["Mã hóa đơn", "Gian hàng", "Khách thuê", "Nội dung", "Số tiền",
                  "Hạn thanh toán", "Trạng thái"]],
            hide_index=True,
            alt="Danh sách hóa đơn dịch vụ thuê gian hàng",
            column_config={
                "Số tiền": st.column_config.NumberColumn(format="%d ₫"),
                "Hạn thanh toán": st.column_config.DateColumn(format="DD/MM/YYYY"),
            },
        )
        csv = view.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            "Tải danh sách hóa đơn (CSV)",
            data=csv,
            file_name="hoa-don.csv",
            mime="text/csv",
            icon=":material/download:",
        )
    else:
        st.info("Không có hóa đơn phù hợp.")

    if role not in ("Admin", "Manager"):
        return

    st.divider()
    with st.expander("Phát hành hóa đơn mới"):
        active = query_df(
            "SELECT ct.id, ct.contract_code, b.name AS booth_name, b.price "
            "FROM contracts ct JOIN booths b ON b.id = ct.booth_id "
            "WHERE ct.status = 'active' ORDER BY ct.contract_code"
        )
        if active.empty:
            st.info("Không có hợp đồng đang hiệu lực.")
        else:
            labels = {
                str(r.id): f"{r.contract_code} — {r.booth_name}"
                for r in active.itertuples()
            }
            with st.form("add_invoice_form"):
                cid = st.selectbox(
                    "Hợp đồng", list(labels.keys()),
                    format_func=lambda i, m=labels: m.get(i, str(i)),
                )
                title = st.text_input("Nội dung hóa đơn", value="Phí thuê gian hàng")
                amount = st.number_input(
                    "Số tiền (₫)", min_value=0.0, value=13000000.0, step=500000.0
                )
                due = st.date_input("Hạn thanh toán", value=today_plus(15))
                if st.form_submit_button("Phát hành hóa đơn", type="primary"):
                    code = unique_code(
                        f"INV-{date.today().year}{date.today().month:02d}-", 4,
                        "invoices", "invoice_code",
                    )
                    execute(
                        "INSERT INTO invoices (invoice_code, contract_id, title, amount, due_date, "
                        "status, created_at) VALUES (?, ?, ?, ?, ?, 'unpaid', ?)",
                        (code, int(cid), title.strip() or "Phí thuê gian hàng", amount,
                         due.isoformat(), datetime.now().isoformat(timespec="seconds")),
                    )
                    st.success(f"Đã phát hành hóa đơn {code}.")
                    st.rerun()

    st.space("small")
    with st.expander("Ghi nhận thu tiền hóa đơn"):
        pending = query_df(
            "SELECT i.id, i.invoice_code, i.amount, b.name AS booth_name "
            "FROM invoices i "
            "JOIN contracts ct ON ct.id = i.contract_id "
            "JOIN booths b ON b.id = ct.booth_id "
            "WHERE i.status IN ('unpaid', 'overdue') ORDER BY i.due_date"
        )
        if pending.empty:
            st.success("Không còn hóa đơn cần thu.")
        else:
            labels = {
                str(r.id): f"{r.invoice_code} — {r.booth_name} ({money(r.amount)})"
                for r in pending.itertuples()
            }
            inv_id = st.selectbox(
                "Chọn hóa đơn", list(labels.keys()),
                format_func=lambda i, m=labels: m.get(i, str(i)), key="pay_invoice_select",
            )
            amount = float(pending.loc[pending["id"].astype(str) == inv_id, "amount"].iloc[0])
            st.metric("Số tiền cần thu", money(amount))
            method = st.selectbox(
                "Phương thức", list(PAYMENT_METHOD.keys()),
                format_func=lambda x: PAYMENT_METHOD.get(x, x), key="pay_invoice_method",
            )
            if st.button("Xác nhận đã thu", type="primary", key="pay_invoice_btn"):
                inv_row = query_df(
                    "SELECT contract_id FROM invoices WHERE id = ?", (int(inv_id),)
                ).iloc[0]
                execute(
                    "INSERT INTO payments (payment_code, contract_id, invoice_id, amount, "
                    "payment_method, payment_date, status) VALUES (?, ?, ?, ?, ?, ?, 'completed')",
                    (unique_code("PAY-", 6, "payments", "payment_code"),
                     int(inv_row["contract_id"]), int(inv_id), amount, method,
                     date.today().isoformat()),
                )
                execute("UPDATE invoices SET status = 'paid' WHERE id = ?", (int(inv_id),))
                st.success("Đã ghi nhận thanh toán.")
                st.rerun()


# --------------------------------------------------------------------------- #
# Trang: Thanh toán
# --------------------------------------------------------------------------- #
def page_payments(user) -> None:
    st.title("Thanh toán")
    role = user["role"]

    total = scalar("SELECT COALESCE(SUM(amount), 0) FROM payments WHERE status = 'completed'") or 0
    this_month = scalar(
        "SELECT COALESCE(SUM(amount), 0) FROM payments "
        "WHERE status = 'completed' AND substr(payment_date, 1, 7) = ?",
        (date.today().strftime("%Y-%m"),),
    ) or 0
    count = scalar("SELECT COUNT(*) FROM payments WHERE status = 'completed'") or 0

    c1, c2, c3 = st.columns(3)
    c1.metric("Tổng đã thu", compact_money(total), border=True, height="stretch")
    c2.metric("Thu trong tháng", compact_money(this_month), border=True, height="stretch")
    c3.metric("Số giao dịch", count, border=True, height="stretch")

    st.space("small")
    pending = query_df(
        "SELECT i.id, i.invoice_code, i.amount, b.name AS booth_name, ct.id AS contract_id "
        "FROM invoices i "
        "JOIN contracts ct ON ct.id = i.contract_id "
        "JOIN booths b ON b.id = ct.booth_id "
        "WHERE i.status IN ('unpaid', 'overdue') ORDER BY i.due_date"
    )
    with st.container(border=True):
        st.subheader("Ghi nhận thanh toán")
        if pending.empty:
            st.success("Tất cả hóa đơn đã được thanh toán.")
        else:
            labels = {
                str(r.id): f"{r.invoice_code} — {r.booth_name} ({money(r.amount)})"
                for r in pending.itertuples()
            }
            inv_id = st.selectbox(
                "Hóa đơn cần thu", list(labels.keys()),
                format_func=lambda i, m=labels: m.get(i, str(i)), key="payment_invoice_select",
            )
            amount = float(pending.loc[pending["id"].astype(str) == inv_id, "amount"].iloc[0])
            contract_id = int(pending.loc[pending["id"].astype(str) == inv_id, "contract_id"].iloc[0])
            c1, c2 = st.columns([1, 1])
            with c1:
                st.metric("Số tiền", money(amount))
            with c2:
                method = st.selectbox(
                    "Phương thức thanh toán", list(PAYMENT_METHOD.keys()),
                    format_func=lambda x: PAYMENT_METHOD.get(x, x),
                    key="payment_method_select",
                )
            if method in ("vnpay", "momo"):
                st.info(
                    f"Đang mô phỏng cổng thanh toán {PAYMENT_METHOD[method]}. "
                    "Giao dịch sẽ được ghi nhận thành công.",
                    icon=":material/credit_card:",
                )
            if st.button("Ghi nhận giao dịch", type="primary", key="payment_submit"):
                execute(
                    "INSERT INTO payments (payment_code, contract_id, invoice_id, amount, "
                    "payment_method, payment_date, status) VALUES (?, ?, ?, ?, ?, ?, 'completed')",
                    (unique_code("PAY-", 6, "payments", "payment_code"), contract_id,
                     int(inv_id), amount, method, date.today().isoformat()),
                )
                execute("UPDATE invoices SET status = 'paid' WHERE id = ?", (int(inv_id),))
                st.success("Giao dịch đã được ghi nhận thành công.")
                st.rerun()

    st.space("small")
    with st.container(border=True):
        st.subheader("Lịch sử giao dịch")
        pm = query_df(
            "SELECT p.payment_code AS 'Mã giao dịch', b.name AS 'Gian hàng', "
            "c.name AS 'Khách thuê', p.amount AS 'Số tiền', "
            "p.payment_method AS 'method', p.payment_date AS 'Ngày thanh toán', "
            "p.status AS 'status' "
            "FROM payments p "
            "JOIN contracts ct ON ct.id = p.contract_id "
            "JOIN booths b ON b.id = ct.booth_id "
            "JOIN customers c ON c.id = ct.customer_id "
            "ORDER BY p.payment_date DESC, p.id DESC LIMIT 100"
        )
        if pm.empty:
            st.info("Chưa có giao dịch.")
        else:
            pm["Phương thức"] = pm["method"].map(PAYMENT_METHOD)
            pm["Trạng thái"] = pm["status"].map(STATUS_PAYMENT)
            pm["Số tiền"] = pm["Số tiền"].astype(float)
            pm["Ngày thanh toán"] = pd.to_datetime(pm["Ngày thanh toán"]).dt.date
            st.dataframe(
                pm[["Mã giao dịch", "Gian hàng", "Khách thuê", "Số tiền",
                    "Phương thức", "Ngày thanh toán", "Trạng thái"]],
                hide_index=True,
                alt="Lịch sử giao dịch thanh toán",
                column_config={
                    "Số tiền": st.column_config.NumberColumn(format="%d ₫"),
                    "Ngày thanh toán": st.column_config.DateColumn(format="DD/MM/YYYY"),
                },
            )


# --------------------------------------------------------------------------- #
# Trang: Báo cáo
# --------------------------------------------------------------------------- #
def page_reports(user) -> None:
    st.title("Báo cáo doanh thu & thống kê")

    c1, c2 = st.columns(2)
    start = c1.date_input("Từ ngày", value=today_plus(-180))
    end = c2.date_input("Đến ngày", value=date.today())
    if start > end:
        st.error("Khoảng thời gian không hợp lệ.")
        return

    revenue = scalar(
        "SELECT COALESCE(SUM(amount), 0) FROM payments "
        "WHERE status = 'completed' AND payment_date BETWEEN ? AND ?",
        (start.isoformat(), end.isoformat()),
    ) or 0
    tx_count = scalar(
        "SELECT COUNT(*) FROM payments "
        "WHERE status = 'completed' AND payment_date BETWEEN ? AND ?",
        (start.isoformat(), end.isoformat()),
    ) or 0
    issued = scalar(
        "SELECT COALESCE(SUM(amount), 0) FROM invoices WHERE due_date BETWEEN ? AND ?",
        (start.isoformat(), end.isoformat()),
    ) or 0
    collection_rate = (float(revenue) / float(issued) * 100) if issued else 0

    cols = st.columns(4)
    cols[0].metric("Doanh thu thu được", compact_money(revenue), border=True, height="stretch")
    cols[1].metric("Số giao dịch", tx_count, border=True, height="stretch")
    cols[2].metric("Giá trị hóa đơn phát hành", compact_money(issued), border=True, height="stretch")
    cols[3].metric("Tỷ lệ thu hồi", f"{collection_rate:.1f}%", border=True, height="stretch")

    st.space("small")
    c_left, c_right = st.columns(2)
    with c_left:
        with st.container(border=True):
            st.subheader("Doanh thu theo tháng")
            rev = query_df(
                "SELECT substr(payment_date, 1, 7) AS ym, SUM(amount) AS total "
                "FROM payments WHERE status = 'completed' AND payment_date BETWEEN ? AND ? "
                "GROUP BY ym ORDER BY ym",
                (start.isoformat(), end.isoformat()),
            )
            if rev.empty:
                st.info("Không có dữ liệu trong khoảng thời gian này.")
            else:
                rev["Tháng"] = rev["ym"].map(ym_label)
                rev["Doanh thu"] = rev["total"].astype(float)
                st.echarts_chart(
                    {
                        "tooltip": {"trigger": "axis", "valueFormatter": "compact"},
                        "grid": {"left": "3%", "right": "4%", "containLabel": True},
                        "dataset": {"source": rev[["Tháng", "Doanh thu"]]},
                        "xAxis": {"type": "category"},
                        "yAxis": {"type": "value"},
                        "series": [
                            {
                                "type": "bar",
                                "name": "Doanh thu",
                                "encode": {"x": "Tháng", "y": "Doanh thu"},
                            }
                        ],
                    },
                    height=320,
                    alt="Doanh thu theo tháng trong khoảng thời gian đã chọn",
                )

    with c_right:
        with st.container(border=True):
            st.subheader("Doanh thu theo phương thức")
            by_method = query_df(
                "SELECT payment_method AS method, SUM(amount) AS total "
                "FROM payments WHERE status = 'completed' AND payment_date BETWEEN ? AND ? "
                "GROUP BY payment_method ORDER BY total DESC",
                (start.isoformat(), end.isoformat()),
            )
            if by_method.empty:
                st.info("Không có dữ liệu trong khoảng thời gian này.")
            else:
                by_method["Phương thức"] = by_method["method"].map(PAYMENT_METHOD)
                by_method["Doanh thu"] = by_method["total"].astype(float)
                st.echarts_chart(
                    {
                        "tooltip": {"trigger": "axis", "valueFormatter": "compact"},
                        "grid": {"left": "3%", "right": "4%", "containLabel": True},
                        "dataset": {"source": by_method[["Phương thức", "Doanh thu"]]},
                        "xAxis": {"type": "category"},
                        "yAxis": {"type": "value"},
                        "series": [
                            {
                                "type": "bar",
                                "name": "Doanh thu",
                                "encode": {"x": "Phương thức", "y": "Doanh thu"},
                            }
                        ],
                    },
                    height=320,
                    alt="Doanh thu phân theo phương thức thanh toán",
                )

    st.space("small")
    with st.container(border=True):
        st.subheader("Khách thuê đóng góp doanh thu cao nhất")
        top = query_df(
            "SELECT c.name AS 'Khách thuê', b.name AS 'Gian hàng', "
            "SUM(p.amount) AS 'Doanh thu' "
            "FROM payments p "
            "JOIN contracts ct ON ct.id = p.contract_id "
            "JOIN customers c ON c.id = ct.customer_id "
            "JOIN booths b ON b.id = ct.booth_id "
            "WHERE p.status = 'completed' AND p.payment_date BETWEEN ? AND ? "
            "GROUP BY c.id, b.id ORDER BY SUM(p.amount) DESC LIMIT 10",
            (start.isoformat(), end.isoformat()),
        )
        if top.empty:
            st.info("Không có dữ liệu trong khoảng thời gian này.")
        else:
            top["Doanh thu"] = top["Doanh thu"].astype(float)
            st.dataframe(
                top,
                hide_index=True,
                alt="Bảng xếp hạng khách thuê theo doanh thu đóng góp",
                column_config={
                    "Doanh thu": st.column_config.NumberColumn(format="%d ₫"),
                },
            )
        if not top.empty:
            csv = top.to_csv(index=False).encode("utf-8-sig")
            st.download_button(
                "Tải báo cáo (CSV)",
                data=csv,
                file_name="bao-cao-doanh-thu.csv",
                mime="text/csv",
                icon=":material/download:",
            )


# --------------------------------------------------------------------------- #
# Trang: Tài khoản hệ thống
# --------------------------------------------------------------------------- #
def page_accounts(user) -> None:
    st.title("Tài khoản hệ thống")
    st.caption("Quản trị viên quản lý người dùng và phân quyền vai trò")

    users = query_df(
        "SELECT id, username, email, full_name, role, status FROM users ORDER BY id"
    )
    display = users.rename(
        columns={
            "username": "Tên đăng nhập",
            "email": "Email",
            "full_name": "Họ tên",
            "role": "Vai trò",
            "status": "Trạng thái",
        }
    )
    display["Vai trò"] = display["Vai trò"].map(ROLE_LABEL)
    display["Trạng thái"] = display["Trạng thái"].map(
        {"active": "Đang hoạt động", "locked": "Đã khóa"}
    )
    st.dataframe(
        display.drop(columns=["id"]),
        hide_index=True,
        alt="Danh sách tài khoản người dùng hệ thống",
    )

    st.divider()
    with st.expander("Thêm tài khoản"):
        with st.form("add_user_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            username = c1.text_input("Tên đăng nhập")
            email = c2.text_input("Email")
            c3, c4 = st.columns(2)
            full_name = c3.text_input("Họ tên")
            role_new = c4.selectbox(
                "Vai trò", list(ROLE_LABEL.keys()),
                format_func=lambda x: ROLE_LABEL.get(x, x),
            )
            password = st.text_input("Mật khẩu", type="password")
            if st.form_submit_button("Tạo tài khoản", type="primary"):
                if not username.strip() or not password:
                    st.error("Tên đăng nhập và mật khẩu không được để trống.")
                else:
                    try:
                        execute(
                            "INSERT INTO users (username, email, password_hash, full_name, role, "
                            "status, created_at) VALUES (?, ?, ?, ?, ?, 'active', ?)",
                            (username.strip(), email.strip(), hash_password(password),
                             full_name.strip(), role_new,
                             datetime.now().isoformat(timespec="seconds")),
                        )
                        st.success("Đã tạo tài khoản.")
                        st.rerun()
                    except sqlite3.IntegrityError:
                        st.error("Tên đăng nhập hoặc email đã tồn tại.")

    st.space("small")
    with st.expander("Khóa / mở khóa và đặt lại mật khẩu"):
        options = users["id"].astype(str).tolist()
        labels = dict(zip(users["id"].astype(str), users["username"]))
        uid = st.selectbox(
            "Chọn tài khoản", options, format_func=lambda i, m=labels: m.get(i, str(i)),
            key="admin_user_select",
        )
        target = users.loc[users["id"].astype(str) == uid].iloc[0]
        c1, c2 = st.columns(2)
        if c1.button(
            "Mở khóa" if target["status"] == "locked" else "Khóa tài khoản",
            key="toggle_user_status", width="stretch",
        ):
            if int(uid) == int(user["id"]):
                st.error("Bạn không thể khóa tài khoản đang đăng nhập.")
            else:
                new_status = "active" if target["status"] == "locked" else "locked"
                execute("UPDATE users SET status = ? WHERE id = ?", (new_status, int(uid)))
                st.success("Đã cập nhật trạng thái tài khoản.")
                st.rerun()
        with c2.form("reset_pw_form"):
            new_pw = st.text_input("Mật khẩu mới", type="password")
            if st.form_submit_button("Đặt lại mật khẩu", type="primary", width="stretch"):
                if len(new_pw) < 6:
                    st.error("Mật khẩu cần ít nhất 6 ký tự.")
                else:
                    execute(
                        "UPDATE users SET password_hash = ? WHERE id = ?",
                        (hash_password(new_pw), int(uid)),
                    )
                    st.success("Đã đặt lại mật khẩu.")
                    st.rerun()


# --------------------------------------------------------------------------- #
# Trang: Cổng khách thuê
# --------------------------------------------------------------------------- #
def page_portal(user) -> None:
    st.title("Cổng khách thuê")
    customer = query_df("SELECT * FROM customers WHERE user_id = ?", (user["id"],))
    if customer.empty:
        st.warning(
            "Tài khoản chưa được liên kết với hồ sơ khách thuê. "
            "Vui lòng liên hệ ban quản lý."
        )
        return
    customer = customer.iloc[0]
    customer_id = int(customer["id"])

    with st.container(border=True):
        st.subheader(f"Xin chào, {customer['name']}")
        c1, c2, c3 = st.columns(3)
        c1.markdown(f"**Email**  \n{customer['email']}")
        c2.markdown(f"**Điện thoại**  \n{customer['phone']}")
        c3.markdown(f"**Doanh nghiệp**  \n{customer['company'] or '—'}")

    contracts = query_df(
        "SELECT ct.id, ct.contract_code, b.name AS booth_name, ct.deposit, "
        "ct.start_date, ct.end_date, ct.status "
        "FROM contracts ct JOIN booths b ON b.id = ct.booth_id "
        "WHERE ct.customer_id = ? ORDER BY ct.start_date DESC",
        (customer_id,),
    )
    st.space("small")
    with st.container(border=True):
        st.subheader("Hợp đồng của tôi")
        if contracts.empty:
            st.info("Bạn chưa có hợp đồng nào.")
        else:
            view = contracts.rename(
                columns={
                    "contract_code": "Mã hợp đồng",
                    "booth_name": "Gian hàng",
                    "deposit": "Tiền cọc",
                    "start_date": "Ngày bắt đầu",
                    "end_date": "Ngày kết thúc",
                    "status": "Trạng thái",
                }
            )
            view["Trạng thái"] = view["Trạng thái"].map(STATUS_CONTRACT)
            view["Tiền cọc"] = view["Tiền cọc"].astype(float)
            view["Ngày bắt đầu"] = pd.to_datetime(view["Ngày bắt đầu"]).dt.date
            view["Ngày kết thúc"] = pd.to_datetime(view["Ngày kết thúc"]).dt.date
            st.dataframe(
                view[["Mã hợp đồng", "Gian hàng", "Tiền cọc", "Ngày bắt đầu",
                      "Ngày kết thúc", "Trạng thái"]],
                hide_index=True,
                alt="Danh sách hợp đồng của khách thuê đang đăng nhập",
                column_config={
                    "Tiền cọc": st.column_config.NumberColumn(format="%d ₫"),
                    "Ngày bắt đầu": st.column_config.DateColumn(format="DD/MM/YYYY"),
                    "Ngày kết thúc": st.column_config.DateColumn(format="DD/MM/YYYY"),
                },
            )

    invoices = query_df(
        "SELECT i.id, i.invoice_code, b.name AS booth_name, i.title, i.amount, "
        "i.due_date, i.status "
        "FROM invoices i "
        "JOIN contracts ct ON ct.id = i.contract_id "
        "JOIN booths b ON b.id = ct.booth_id "
        "WHERE ct.customer_id = ? ORDER BY i.due_date DESC",
        (customer_id,),
    )
    st.space("small")
    with st.container(border=True):
        st.subheader("Hóa đơn của tôi")
        if invoices.empty:
            st.info("Bạn chưa có hóa đơn nào.")
        else:
            view = invoices.rename(
                columns={
                    "invoice_code": "Mã hóa đơn",
                    "booth_name": "Gian hàng",
                    "title": "Nội dung",
                    "amount": "Số tiền",
                    "due_date": "Hạn thanh toán",
                    "status": "Trạng thái",
                }
            )
            view["Trạng thái"] = view["Trạng thái"].map(STATUS_INVOICE)
            view["Số tiền"] = view["Số tiền"].astype(float)
            view["Hạn thanh toán"] = pd.to_datetime(view["Hạn thanh toán"]).dt.date
            st.dataframe(
                view[["Mã hóa đơn", "Gian hàng", "Nội dung", "Số tiền",
                      "Hạn thanh toán", "Trạng thái"]],
                hide_index=True,
                alt="Danh sách hóa đơn của khách thuê đang đăng nhập",
                column_config={
                    "Số tiền": st.column_config.NumberColumn(format="%d ₫"),
                    "Hạn thanh toán": st.column_config.DateColumn(format="DD/MM/YYYY"),
                },
            )

            unpaid = invoices[invoices["status"].isin(["unpaid", "overdue"])]
            if not unpaid.empty:
                st.space("small")
                st.subheader("Thanh toán trực tuyến")
                labels = {
                    str(r.id): f"{r.invoice_code} — {r.booth_name} ({money(r.amount)})"
                    for r in unpaid.itertuples()
                }
                inv_id = st.selectbox(
                    "Chọn hóa đơn cần thanh toán", list(labels.keys()),
                    format_func=lambda i, m=labels: m.get(i, str(i)), key="portal_invoice_select",
                )
                row = unpaid.loc[unpaid["id"].astype(str) == inv_id].iloc[0]
                c1, c2 = st.columns(2)
                c1.metric("Số tiền", money(row["amount"]))
                method = c2.selectbox(
                    "Cổng thanh toán", ["vnpay", "momo"],
                    format_func=lambda x: PAYMENT_METHOD.get(x, x),
                    key="portal_method_select",
                )
                if st.button(
                    "Thanh toán ngay", type="primary", key="portal_pay_btn"
                ):
                    contract_id = scalar(
                        "SELECT contract_id FROM invoices WHERE id = ?", (int(inv_id),)
                    )
                    execute(
                        "INSERT INTO payments (payment_code, contract_id, invoice_id, amount, "
                        "payment_method, payment_date, status) VALUES (?, ?, ?, ?, ?, ?, 'completed')",
                        (unique_code("PAY-", 6, "payments", "payment_code"),
                         int(contract_id), int(inv_id), float(row["amount"]), method,
                         date.today().isoformat()),
                    )
                    execute("UPDATE invoices SET status = 'paid' WHERE id = ?", (int(inv_id),))
                    st.success("Thanh toán thành công. Hóa đơn đã được cập nhật.")
                    st.rerun()

    st.space("small")
    with st.container(border=True):
        st.subheader("Lịch sử thanh toán")
        history = query_df(
            "SELECT p.payment_code AS 'Mã giao dịch', b.name AS 'Gian hàng', "
            "p.amount AS 'Số tiền', p.payment_method AS 'method', "
            "p.payment_date AS 'Ngày thanh toán', p.status AS 'status' "
            "FROM payments p "
            "JOIN contracts ct ON ct.id = p.contract_id "
            "JOIN booths b ON b.id = ct.booth_id "
            "WHERE ct.customer_id = ? ORDER BY p.payment_date DESC",
            (customer_id,),
        )
        if history.empty:
            st.info("Chưa có giao dịch nào.")
        else:
            history["Phương thức"] = history["method"].map(PAYMENT_METHOD)
            history["Trạng thái"] = history["status"].map(STATUS_PAYMENT)
            history["Số tiền"] = history["Số tiền"].astype(float)
            history["Ngày thanh toán"] = pd.to_datetime(history["Ngày thanh toán"]).dt.date
            st.dataframe(
                history[["Mã giao dịch", "Gian hàng", "Số tiền", "Phương thức",
                         "Ngày thanh toán", "Trạng thái"]],
                hide_index=True,
                alt="Lịch sử thanh toán của khách thuê",
                column_config={
                    "Số tiền": st.column_config.NumberColumn(format="%d ₫"),
                    "Ngày thanh toán": st.column_config.DateColumn(format="DD/MM/YYYY"),
                },
            )


PAGE_FUNCS = {
    "dashboard": page_dashboard,
    "booths": page_booths,
    "customers": page_customers,
    "contracts": page_contracts,
    "invoices": page_invoices,
    "payments": page_payments,
    "reports": page_reports,
    "accounts": page_accounts,
    "portal": page_portal,
}


# --------------------------------------------------------------------------- #
# Điều hướng chính
# --------------------------------------------------------------------------- #
def render_sidebar(user):
    role = user["role"]
    with st.sidebar:
        st.markdown("## 🏬 Quản lý gian hàng")
        st.caption(f"{user['full_name']} · {ROLE_LABEL.get(role, role)}")
        options = [key for key, (_, roles) in PAGE_INFO.items() if role in roles]
        nav_key = f"nav_{role}"
        if st.session_state.get(nav_key) not in options:
            st.session_state[nav_key] = options[0]
        choice = st.radio(
            "Điều hướng",
            options,
            format_func=lambda key: PAGE_INFO[key][0],
            label_visibility="collapsed",
            key=nav_key,
        )
        st.divider()
        if st.button("Đăng xuất", icon=":material/logout:", width="stretch"):
            logout()
            st.rerun()
        st.caption("Demo Streamlit · Dữ liệu mẫu SQLite")
    return choice


def main() -> None:
    init_db()
    user = st.session_state.get("user")
    if not user and oidc_logged_in():
        user = login_from_oidc()
    if not user:
        render_login()
        return
    choice = render_sidebar(user)
    page_func = PAGE_FUNCS.get(choice)
    if page_func:
        page_func(user)


if __name__ == "__main__":
    main()
else:
    main()
