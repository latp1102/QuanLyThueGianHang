# TỔNG HỢP CÂU HỎI ÔN TẬP - TRẢ LỜI CHI TIẾT

---

## AGILE SCRUM

### 1. Agile là gì? Nêu 4 giá trị cốt lõi trong Tuyên ngôn Agile.

**Agile** là một triết lý phát triển phần mềm linh hoạt, tập trung vào việc giao giá trị liên tục cho khách hàng thông qua các vòng lặp ngắn và phản hồi nhanh với thay đổi.

**4 giá trị cốt lõi** (Manifesto for Agile Software Development, 2001):
1. **Cá nhân và tương tác** > Quy trình và công cụ
2. **Phần mềm chạy tốt** > Tài liệu đầy đủ
3. **Hợp tác với khách hàng** > Đàm phán hợp đồng
4. **Phản hồi với thay đổi** > Bám sát kế hoạch

---

### 2. Scrum là gì? Scrum khác Agile ở điểm nào?

**Scrum** là một framework cụ thể thuộc họ Agile, cung cấp các quy tắc, vai trò, sự kiện và artifacts để triển khai tư duy Agile.

**Khác biệt:**
| Agile                                        | Scrum |
|---                                           |---|
| Triết lý, tư duy (mindset)                   | Framework cụ thể |
| Không quy định vai trò hay sự kiện           | Có 3 vai trò, 5 sự kiện, 3 artifacts |
| Có nhiều phương pháp (XP, Kanban, Scrum...)  | Là một phương pháp cụ thể trong Agile |

---

### 3. Nêu 3 vai trò chính trong Scrum và nhiệm vụ cốt lõi của từng vai trò.

1. **Product Owner (PO)**
   - Quản lý Product Backlog, tối ưu value
   - Truyền đạt tầm nhìn, ưu tiên các hạng mục theo giá trị kinh doanh.
   - Là đầu mối duy nhất quyết định "làm gì tiếp theo"

2. **Scrum Master (SM)**
   - Đảm bảo Scrum được thực hiện đúng
Gỡ trở ngại (Impediment)
Hỗ trợ nhóm

3. **Development Team**
   - Developers
   - Thiết kế
   - Code
   - Test
   - Tạo Increment
---

### 4. Product Backlog là gì? Ai quản lý và ai được phép thay đổi nó?

**Product Backlog** là danh sách sống động, có thứ tự ưu tiên gồm tất cả những gì cần làm cho sản phẩm.

- **PO (Product Owner / Chủ sản phẩm) quản lý** (chịu trách nhiệm nội dung và thứ tự ưu tiên)
- **Ai cũng được đề xuất thay đổi** (stakeholder, dev team, SM...), nhưng **PO là người quyết định cuối cùng** có thêm, sửa, xóa hay sắp xếp lại hay không

---

### 5. Sprint Backlog khác Product Backlog như thế nào? Ai sở hữu Sprint Backlog?

| Product Backlog | Sprint Backlog |
|---|---|
| Toàn bộ việc cần làm cho sản phẩm | Việc cam kết trong một Sprint |
| PO (Chủ sản phẩm) quản lý | Dev Team sở hữu |
| Có thể thay đổi bất kỳ lúc nào | Chỉ Dev Team mới được thay đổi (trong Sprint) |
| Ước lượng sơ bộ | Chi tiết thành task nhỏ |

**Sprint Backlog thuộc sở hữu của Dev Team** — họ tự thêm/bớt/re-prioritize trong Sprint.

---

### 6. Increment là gì? Điều kiện để gọi một thứ là Increment hợp lệ?

**Increment** là tổng tất cả Product Backlog items đã hoàn thành trong Sprint cộng với value của các Sprint trước.

**Điều kiện Increment hợp lệ:**
- Phải đáp ứng **Definition of Done (DoD)** của nhóm
- Phải ở trạng thái có thể **sử dụng được (usable)** và **có thể phát hành (releasable)**
- Mỗi Increment phải cộng dồn — increment mới phải bao gồm tất cả increment cũ

---

### 7. Sprint là gì? Nêu 4 sự kiện chính trong một Sprint và mục đích của từng sự kiện.

**Sprint** là một khoảng thời gian cố định (timebox), thường 1-4 tuần, để tạo ra một Increment hoàn chỉnh.

**4 sự kiện chính (không kể Sprint là container):**
1. **Sprint Planning** — Xác định "What" (Sprint Goal) và "How" (task đầu tiên)
2. **Daily Scrum** — Đồng bộ, điều chỉnh kế hoạch trong 24h tới
3. **Sprint Review** — Demo kết quả cho stakeholder, nhận feedback, cập nhật Product Backlog
4. **Sprint Retrospective (Sprint tổng kết)** — Nhìn lại quy trình, tìm cách cải thiện

---

### 8. Sprint Planning nhằm mục đích gì? Đầu ra quan trọng nhất của buổi này là gì?

**Mục đích:** Trả lời 2 câu hỏi:
- **What** — Sprint này sẽ làm gì? (chọn PBIs từ Product Backlog)
- **How** — Sẽ làm như thế nào? (phân rã thành task)

**Đầu ra quan trọng nhất: Sprint Goal** — một mục tiêu ngắn gọn, định hướng cho cả Sprint, giúp team giữ sự tập trung.

---

### 9. Daily Scrum diễn ra trong bao lâu? Mục đích thực sự là gì — không phải báo cáo với quản lý?

**Timebox:** 15 phút, cùng thời gian, cùng địa điểm mỗi ngày.

**Mục đích thực sự:** 
- Kiểm tra tiến độ so với Sprint Goal
- Điều chỉnh kế hoạch trong 24h tới
- Phát hiện impediment sớm
- **Không phải** báo cáo với quản lý — nó là cuộc họp của Dev Team **cho** Dev Team

3 câu hỏi kinh điển (có thể linh hoạt):
- Hôm qua tôi đã làm gì giúp team đạt Sprint Goal?
- Hôm nay tôi sẽ làm gì?
- Có trở ngại nào không?

---

### 10. Sprint Review và Sprint Retrospective (Sprint tổng kết) khác nhau như thế nào? Ai tham dự mỗi buổi?

| Sprint Review | Sprint Retrospective (Sprint tổng kết) |
|---|---|
| Nhìn ra ngoài (sản phẩm) | Nhìn vào trong (quy trình) |
| Demo kết quả, nhận feedback | Phân tích cái gì tốt/cần cải thiện |
| **PO + Stakeholder + Dev Team + SM** | **Chỉ Dev Team + SM** (PO optional) |
| Thời gian: 1h/tuần Sprint (tối đa 4h) | Thời gian: 45ph/tuần Sprint (tối đa 3h) |
| Output: Cập nhật Product Backlog | Output: Action items cải tiến |

---

### 11. User Story là gì? Viết một User Story cho tính năng "Đăng nhập" của dự án bạn.

**User Story** là một mô tả ngắn gọn về tính năng từ góc nhìn người dùng, viết bằng ngôn ngữ tự nhiên.

**Format:** `Với tư cách là <role>, tôi muốn <action>, để <benefit>.`

**Ví dụ cho tính năng "Đăng nhập":**
> Với tư cách là **người dùng đã đăng ký**, tôi muốn **đăng nhập bằng email và mật khẩu**, để **truy cập vào tài khoản và dữ liệu cá nhân của tôi**.

**Tiêu chí chấp nhận (Acceptance Criteria):**
- Nhập email + password → click "Đăng nhập"
- Nếu đúng → chuyển đến trang dashboard
- Nếu sai → hiển thị lỗi "Email hoặc mật khẩu không đúng"
- Nếu để trống → hiển thị validation message

---

### 12. Tiêu chí INVEST dùng để đánh giá điều gì? Liệt kê đầy đủ 6 tiêu chí.

**INVEST** dùng để đánh giá **chất lượng của một User Story**.

**6 tiêu chí:**
- **I**ndependent — Độc lập: Có thể phát triển theo bất kỳ thứ tự nào
- **N**egotiable — Có thể thương lượng: Không phải hợp đồng cứng nhắc
- **V**aluable — Có giá trị: Mang lại value cho người dùng/business
- **E**stimable — Có thể ước lượng: Team đủ hiểu để estimate
- **S**mall — Nhỏ: Hoàn thành trong một Sprint
- **T**estable — Có thể kiểm thử: Có tiêu chí rõ ràng để biết "done"

---

### 13. Story Point là gì? Tại sao dùng Story Point thay vì Man-hour?

**Story Point** là đơn vị đo lường tương đối (relative estimation) về **nỗ lực tổng thể** để hoàn thành một User Story, bao gồm độ phức tạp, rủi ro, khối lượng công việc.

**Lý do dùng Story Point thay vì Man-hour:**
- Con người không giỏi ước lượng tuyệt đối (số giờ) nhưng giỏi ước lượng tương đối
- Story Point không bị áp lực "giờ công" — team không sợ bị đánh giá
- Không phụ thuộc vào năng suất cá nhân — cùng story, senior khác junior
- Velocity dùng để dự đoán, không phải để đo lường hiệu suất

---

### 14. Planning Poker là gì? Tại sao dùng dãy Fibonacci (1, 2, 3, 5, 8, 13...) thay vì số tự nhiên?

**Planning Poker** là kỹ thuật ước lượng dựa trên consensus: mỗi thành viên chọn thẻ estimate, giơ đồng loạt, nếu khác biệt thì thảo luận và vote lại.

**Lý do dùng Fibonacci:**
- Khoảng cách giữa các số tăng dần, phản ánh đúng bản chất: **càng lớn càng không chắc chắn**
- Số tự nhiên (1,2,3,4,5,6,7...) tạo ảo giác về độ chính xác giả tạo
- Ngăn team ngồi tranh luận "3 hay 4" — thay vào đó "3 hay 5" dễ quyết định hơn

---

### 15. Velocity trong Scrum là gì? Có nên dùng Velocity như mục tiêu ép buộc nhóm không?

**Velocity** là tổng Story Point hoàn thành trong một Sprint (trung bình qua 3-5 Sprint).

**Không nên dùng Velocity làm mục tiêu ép buộc**, vì:
- Velocity là thước đo **dự đoán**, không phải hiệu suất
- Ép Velocity tăng → team "gian lận" (estimate cao hơn, cắt quality)
- Velocity tự nhiên ổn định khi team trưởng thành — mục tiêu là value, không phải tốc độ

---

### 16. Backlog Refinement là gì? Diễn ra khi nào trong Sprint?

**Backlog Refinement (Grooming)** là quá trình:
- Phân rã các item lớn thành nhỏ hơn
- Thêm Acceptance Criteria
- Estimate lại khi cần
- Sắp xếp thứ tự ưu tiên

**Thời điểm:** Diễn ra **xuyên suốt Sprint**, không phải sự kiện riêng. Thường dành 5-10% capacity mỗi Sprint để refine backlog.

---

### 17. So sánh Waterfall và Agile Scrum. Khi nào Waterfall phù hợp hơn Scrum?

| Waterfall | Agile Scrum |
|---|---|
| Tuần tự: Requirement → Design → Implement → Test → Deploy | Lặp: Planning → Implement → Review → Retro |
| Yêu cầu cố định từ đầu | Yêu cầu có thể thay đổi |
| Khách hàng thấy sản phẩm cuối cùng | Khách hàng thấy sản phẩm mỗi Sprint |
| Ít rủi ro về phạm vi, nhiều rủi ro về sai nhu cầu | Nhiều rủi ro về phạm vi, ít rủi ro về sai nhu cầu |

**Waterfall phù hợp khi:**
- Yêu cầu rõ ràng, ổn định, ít thay đổi
- Dự án nhỏ, ngắn hạn
- Sản phẩm có yêu cầu pháp lý/regulatory cứng nhắc (ví dụ: phần mềm y tế, hàng không)
- Khách hàng không thể tham gia thường xuyên

---

### 18. Impediment (trở ngại) là gì trong Scrum? Cho ví dụ và ai chịu trách nhiệm xử lý?

**Impediment** là bất kỳ yếu tố nào cản trở team đạt Sprint Goal.

**Ví dụ:**
- Server test bị hỏng
- Phụ thuộc vào team khác chưa xong
- Thành viên thiếu kiến thức kỹ thuật
- Quy trình phê duyệt chậm

**Ai xử lý:** **Scrum Master chịu trách nhiệm chính** loại bỏ impediment. Nếu SM không tự xử lý được thì escalate lên tổ chức.

---

### 19. Phân cấp Epic → User Story → Task. Lấy ví dụ từ dự án của bạn.

**Phân cấp:**
- **Epic**: Tính năng lớn, kéo dài nhiều Sprint
- **User Story**: Chức năng cụ thể trong Epic, hoàn thành trong 1 Sprint
- **Task**: Công việc kỹ thuật nhỏ để hoàn thành User Story

**Ví dụ với dự án E-commerce:**
- **Epic**: "Hệ thống thanh toán"
- **User Story**: "Với tư cách khách hàng, tôi muốn thanh toán qua VNPay để hoàn tất đơn hàng"
- **Task 1**: Tích hợp VNPay SDK
- **Task 2**: Tạo bảng payment_transactions
- **Task 3**: Viết unit test cho PaymentService
- **Task 4**: Frontend hiển thị QR VNPay

---

### 20. Nêu 3 thách thức phổ biến nhất khi nhóm sinh viên mới áp dụng Scrum. Cách khắc phục?

1. **Daily Scrum biến thành báo cáo với quản lý**
   - **Khắc phục**: Nhấn mạnh nó là cuộc họp của team, SM không phải manager. Xoay quanh Sprint Goal.

2. **Sprint Goal mơ hồ hoặc không có**
   - **Khắc phục**: Dành thời gian Sprint Planning để viết Sprint Goal cụ thể, đo lường được. Ghi lên board.

3. **Product Backlog không được refine → Sprint Planning kém hiệu quả**
   - **Khắc phục**: Dành ít nhất 1h/tuần để refine. PO chuẩn bị trước.

---

## SYSTEM DESIGN

### 21. Mục tiêu quan trọng nhất của giai đoạn "Phân tích thiết kế" trong SDLC (Software Development Life Cycle - Vòng đời phát triển phần mềm) là gì? Phân biệt Yêu cầu chức năng và Phi chức năng.

**Mục tiêu quan trọng nhất:** Chuyển đổi yêu cầu (requirements) thành **bản thiết kế kỹ thuật** đủ chi tiết để lập trình viên có thể implement.

**Phân biệt:**

| Yêu cầu chức năng (Functional) | Yêu cầu phi chức năng (Non-Functional) |
|---|---|
| "Hệ thống **làm gì**" | "Hệ thống **làm tốt đến đâu**" |
| Ví dụ: "Đăng nhập bằng email + password" | Ví dụ: "Thời gian đăng nhập < 2 giây" |
| "Tạo đơn hàng, gửi email xác nhận" | "Hỗ trợ 1000 concurrent users, uptime 99.9%" |

---

### 22. Khi nhận được yêu cầu thiết kế hệ thống mới, bạn sẽ đặt 5 câu hỏi đầu tiên nào cho Product Owner?

1. **Use case chính?** — Ai dùng? Làm gì? Kịch bản điển hình?
2. **Khối lượng (scale)?** — Bao nhiêu user? Bao nhiêu request/ngày?
3. **Non-functional requirements?** — Yêu cầu về performance, availability, security?
4. **Ràng buộc kỹ thuật?** — Có phải dùng công nghệ A/B? Có hệ thống cũ phải tích hợp?
5. **MVP scope?** — Tính năng nào là bắt buộc cho lần đầu ra mắt?

---

### 23. Tại sao xác định đúng Domain Model lại quan trọng trước khi thiết kế CSDL? Ví dụ với hệ thống thư viện.

**Domain Model** là mô hình khái niệm về các thực thể trong business và mối quan hệ giữa chúng. Xác định đúng Domain Model trước khi thiết kế CSDL giúp:
- Đảm bảo CSDL phản ánh đúng nghiệp vụ
- Tránh sai sót tốn kém khi phải redesign bảng sau
- Làm cơ sở cho cả backend, frontend, API design

**Ví dụ hệ thống thư viện:**
- Domain Model đúng: `Book` (đầu sách, nhiều bản copy) → `BookItem` (từng cuốn cụ thể) → `Member` → `Loan`
- Nếu thiếu `BookItem`, ta không biết cuốn "Dế Mèn" có 3 bản, chỉ biết có sách này trong thư viện → không quản lý được mượn/trả từng cuốn

---

### 24. Biểu đồ Use Case dùng để làm gì? Phân biệt Actor Primary và Actor Secondary. Cho ví dụ trong hệ thống thanh toán.

**Use Case Diagram:** Mô tả **chức năng** hệ thống từ góc nhìn **người dùng bên ngoài**, không mô tả chi tiết kỹ thuật hay thứ tự.

**Phân biệt Actor:**
- **Primary Actor**: Chủ động khởi tạo use case, mong đợi nhận value. Ví dụ: **Khách hàng** (chủ động "Thanh toán đơn hàng")
- **Secondary Actor**: Hỗ trợ use case hoàn thành, thường là hệ thống con. Ví dụ: **VNPay Gateway** (hệ thống xử lý thanh toán, được gọi bởi hệ thống chính)

---

### 25. Vẽ biểu đồ Use Case cho hệ thống ATM. Bao gồm quan hệ `<<include>>` và `<<extend>>`.

```
[Actor: Khách hàng]
    |
    ├── Rút tiền ──<<include>>──> Xác thực thẻ
    │                              └──<<include>>──> Xác thực PIN
    │                              └──<<include>>──> Kiểm tra số dư
    │
    ├── Chuyển khoản ──<<include>>──> Xác thực thẻ
    │
    ├── Xem số dư ──<<include>>──> Xác thực thẻ
    │
    └── Nạp tiền ──<<extend>>──> In biên lai (chỉ nếu khách hàng yêu cầu)
```

- **`<<include>>`**: Use case A luôn gọi use case B. Ví dụ: "Rút tiền" **luôn** cần "Xác thực thẻ"
- **`<<extend>>`**: Use case B được thêm vào use case A **khi có điều kiện**. Ví dụ: "In biên lai" chỉ xảy ra **nếu** khách hàng chọn

---

### 26. Mối quan hệ `<<include>>` và `<<extend>>` khác nhau về logic như thế nào?

| `<<include>>` | `<<extend>>` |
|---|---|
| Use case cha **bắt buộc** phải chạy use case con | Use case con **chỉ chạy khi có điều kiện** |
| Use case con hoàn thành trước, cha mới tiếp tục | Use case cha chạy độc lập, extension point được chèn vào |
| "Phải có" để hoàn thành chức năng chính | "Có thể có" — optional |
| Vẽ mũi tên từ cha → con | Vẽ mũi tên từ con → cha |

---

### 27. Chỉ ra 2 lỗi phổ biến nhất khi sinh viên vẽ Use Case Diagram.

1. **Vẽ quá chi tiết, lẫn với Flowchart/Sequence**
   - Sai: Vẽ "Nhập email → hệ thống kiểm tra → nếu đúng thì..."
   - Đúng: Chỉ vẽ "Đăng nhập" là một use case, không vẽ các bước

2. **Nhầm lẫn giữa `<<include>>` và `<<extend>>`**
   - Sai: `<<include>>` "Quên mật khẩu" vào "Đăng nhập" (vì đăng nhập không bắt buộc phải quên mật khẩu mới đăng nhập được)
   - Đúng: `<<extend>>` "Quên mật khẩu" từ "Đăng nhập" (optional, chỉ khi người dùng quên)

---

### 28. Biểu đồ Sequence thể hiện điều gì mà Use Case không thể hiện được? Tại sao Backend Developer cần nó?

**Sequence Diagram** thể hiện:
- **Thứ tự tương tác** giữa các đối tượng theo thời gian
- **Luồng message** (sync/async) giữa các component
- **Logic rẽ nhánh, vòng lặp** (alt, loop, opt)

Use Case chỉ cho biết "ai làm gì" — Sequence cho biết **"làm thế nào, theo thứ tự nào"**.

**Backend Developer cần Sequence vì:**
- Xác định rõ API endpoints cần tạo
- Biết được thứ tự gọi service, DB, external API
- Phát hiện sớm các vấn đề về transaction, timing, concurrent access

---

### 29. Vẽ biểu đồ Sequence cho luồng "Người dùng đăng nhập" với kiến trúc 3 lớp.

```
Client (Browser)          Controller           Service              Repository          DB
      |                       |                    |                     |                |
      |-- POST /api/login --->|                    |                     |                |
      |                       |-- login(req) ----->|                     |                |
      |                       |                    |-- findByEmail() -->|                |
      |                       |                    |                     |-- SELECT ----->|
      |                       |                    |<-- User -----------|                |
      |                       |                    |                    |                |
      |                       |                    |-- verifyPassword() |                |
      |                       |                    |-- generateJWT()    |                |
      |                       |<-- token ---------|                     |                |
      |<-- 200 {token} -------|                    |                     |                |
```

---

### 30. Thêm nhánh `Alt` vào biểu đồ câu 29 để mô tả trường hợp sai mật khẩu.

```
Client          Controller          Service           Repository         DB
  |                  |                  |                  |               |
  |-- Login -------->|                  |                  |               |
  |                  |-- login() ------>|                  |               |
  |                  |                  |-- findByEmail()->|               |
  |                  |                  |                  |-- SELECT ---->|
  |                  |                  |<-- User ---------|               |
  |                  |                  |                  |               |
  |                  |                  |<--alt[correct]-->|               |
  |                  |                  |  verifyPassword()|               |
  |                  |                  |  generateJWT()   |               |
  |                  |<-- token --------|                  |               |
  |<-- 200 {token} --|                  |                  |               |
  |                  |                  |                  |               |
  |                  |                  |--[else]--------->|               |
  |                  |                  |  wrong password  |               |
  |<-- 401 ------    |<-- throw -------|                  |               |
  |  Unauthorized    |                  |                  |               |
```

---

### 31. Phân biệt Message đồng bộ (Sync) và Message bất đồng bộ (Async) trong biểu đồ Sequence.

| Sync | Async |
|---|---|
| Người gửi **chờ** response | Người gửi **không chờ**, tiếp tục xử lý |
| Mũi tên đặc, đầu mũi tên đặc (→-) | Mũi tên hở, đường nét liền (-→) |
| Lifeline của người gửi chờ → gọi method return | Không có method return |
| Ví dụ: HTTP REST, gọi method trực tiếp | Ví dụ: Gửi message queue, publish event |

---

### 32. Biểu đồ Component khác gì so với biểu đồ Class?

| Class Diagram | Component Diagram |
|---|---|
| Tĩnh — cấu trúc code (class, interface, attribute, method) | Kiến trúc — module, package, subsystem |
| Chi tiết đến method signature | Trừu tượng — chỉ exposed interfaces/ports |
| Dùng trong implementation | Dùng trong thiết kế kiến trúc tổng thể |
| Quan hệ: association, inheritance, dependency | Quan hệ: dependency giữa components qua interfaces |

---

### 33. Vẽ sơ đồ kiến trúc tổng thể (High-level Architecture) cho một hệ thống E-commerce.

```
[Client Layer]
    Browser / Mobile App
         |
    [CDN] -- static assets (images, JS, CSS)
         |
[API Gateway] -- rate limit, auth, routing
    /    |    \
[Auth] [Product] [Order]  (Microservices)
   |      |        |
[User DB] [Product DB] [Order DB]
    \      |        /
   [Message Queue] -- async events (email, notification, analytics)
         |
   [Background Workers]
         |
   [Search Service] (Elasticsearch)
         |
   [Cache Layer] (Redis) -- session, product cache
```

---

### 34. Cache-Aside (Lazy Loading) hoạt động thế nào? Và khi update dữ liệu thì Cache được xử lý ra sao?

**Cache-Aside (Lazy Loading) Flow:**
1. Application hỏi cache trước (key = "user:123")
2. Nếu có (cache hit) → trả về ngay
3. Nếu không (cache miss) → query DB
4. Lưu kết quả vào cache với TTL
5. Trả về cho client

**Khi update dữ liệu:**
- **Invalidate cache trước** (xóa key), **sau đó update DB**
- Hoặc update DB → delete cache → lần read sau sẽ cache lại (lazy)
- Lý do: Nếu update DB trước rồi mới cập nhật cache → race condition → dirty read

---

### 35. Khi nào dùng REST đồng bộ, khi nào dùng Message Queue bất đồng bộ?

| Dùng REST (Sync) | Dùng Message Queue (Async) |
|---|---|
| Cần response ngay (VD: đăng nhập, xem sản phẩm) | Không cần response ngay (VD: gửi email sau khi đặt hàng) |
| Flow đơn giản, ít bước | Flow dài, nhiều bước, có thể fail từng phần |
| User đang chờ kết quả | User không cần chờ (fire-and-forget) |
| Dễ debug, tracing | Cần monitoring, retry, DLQ |
| Tight coupling giữa services | Loose coupling, chịu lỗi tốt hơn |

---

### 36. Lợi điểm lớn nhất của kiến trúc Monolith khi bắt đầu dự án sinh viên/Startup là gì?

**Đơn giản và tốc độ phát triển ban đầu nhanh nhất:**
- Deploy 1 artifact (1 server, 1 CI/CD pipeline)
- Debug dễ — log tập trung, không có network call giữa services
- Transaction xuyên suốt — không lo distributed transaction
- Ít công sức cho infrastructure (no service mesh, no API gateway, no container orchestration)
- **Startup cần tìm product-market fit, không cần scale ngay** — Monolith là lựa chọn tối ưu

---

### 37. Khi nào KHÔNG NÊN chọn Microservices? Nêu 3 lý do cụ thể.

1. **Team nhỏ (< 10 người)** — Chi phí vận hành (CI/CD, monitoring, observability) quá lớn so với lợi ích
2. **Sản phẩm đơn giản, ít module** — Monolith chạy tốt, Microservices là over-engineering
3. **Chưa hiểu rõ domain boundaries** — Chia sai service → coupling cao, phải refactor tốn kém -> distributed monolith

---

### 38. Rủi ro của "Database per Service" trong Microservices khi cần làm báo cáo thống kê?

- Mỗi service có DB riêng, không thể JOIN trực tiếp
- Báo cáo xuyên service → phải aggregate data từ nhiều nguồn
- **Giải pháp:**
  - API Composition (gọi từng service, gom kết quả) — chậm, không realtime
  - CQRS + Event Sourcing — tạo read model riêng cho reporting
  - Change Data Capture (CDC) — đồng bộ dữ liệu vào data warehouse (e.g., Debezium → Kafka → ClickHouse)

---

### 39. REST đồng bộ vs. Message Queue bất đồng bộ — về độ tin cậy khi service đích bị down?

| REST (Sync) | Message Queue (Async) |
|---|---|
| Service đích down → request **fail immediately** | Service đích down → message **nằm trong queue**, chờ service up lại |
| Client phải tự retry (có thể gây thêm áp lực) | Queue có sẵn retry + dead letter queue |
| Không durable — mất request nếu không có retry logic | Durable — message lưu trên disk, không mất |
| Cần Circuit Breaker + Retry pattern | Hệ quả: Eventually Consistent, khó debug hơn |

---

### 40. Làm thế nào để phát hiện CPU/RAM Spike trong hệ thống đang chạy?

1. **Monitoring tool:**
   - Prometheus + Grafana (metrics)
   - Datadog, New Relic, Sentry (APM)
   - Cloud native: AWS CloudWatch, GCP Monitoring

2. **Alerting:**
   - Cấu hình threshold (CPU > 80% trong 5 phút)
   - Gửi alert qua Slack, PagerDuty, Email

3. **Profiling & Debug:**
   - `top` / `htop` / `Task Manager`
   - `jstack` (lấy thread dump Java)
   - `jmap` / `jstat` (heap memory)
   - VisualVM, YourKit, async-profiler

---

### 41. Giải thích N+1 Problem qua tình huống: `GET /api/orders` tải 5 giây khi có 50 đơn hàng.

**N+1 Problem** xảy ra khi:
1. Query 1 lần để lấy danh sách orders: `SELECT * FROM orders` (1 query)
2. Với mỗi order, lại query 1 lần để lấy order items: `SELECT * FROM order_items WHERE order_id = ?` (N=50 queries)

→ Tổng: **1 + 50 = 51 queries** = 5 giây (50 queries * ~100ms mỗi query)

Đây là lỗi điển hình của ORM khi lazy-loading quan hệ và không dùng JOIN FETCH.

---

### 42. Cách khắc phục N+1 trong JPA/Hibernate khi dùng quan hệ `@OneToMany`?

1. **Dùng JOIN FETCH trong JPQL:**
   ```java
   @Query("SELECT o FROM Order o JOIN FETCH o.items")
   List<Order> findAllWithItems();
   ```
   
2. **Dùng `@EntityGraph`:**
   ```java
   @EntityGraph(attributePaths = {"items"})
   @Query("SELECT o FROM Order o")
   List<Order> findAllWithItems();
   ```

3. **Dùng `@BatchSize` — giảm N+1 xuống N/batch:**
   ```java
   @OneToMany(mappedBy = "order")
   @BatchSize(size = 20)
   List<OrderItem> items;
   ```

4. **Dùng DTO projection** — chỉ select cột cần thiết

---

### 43. Nêu 3 nguyên nhân khác (ngoài N+1) khiến DB query chậm.

1. **Thiếu index** — Full table scan trên bảng lớn (triệu rows)
2. **Query không sargable** — Dùng hàm trên indexed column: `WHERE YEAR(created_at) = 2024` thay vì `WHERE created_at >= '2024-01-01' AND created_at < '2025-01-01'`
3. **Lock contention** — Transaction A giữ lock lâu, transaction B chờ → query chậm do waiting, không do executing

---

### 44. Redis là gì? Tại sao dùng Redis thay vì chỉ dùng biến static trong code?

**Redis** là in-memory data store, hỗ trợ cấu trúc dữ liệu đa dạng (String, Hash, List, Set, Sorted Set, Stream...).

**Lý do dùng Redis thay vì biến static:**
| Biến static | Redis |
|---|---|
| Chỉ tồn tại trong 1 instance | **Shared** giữa nhiều instances |
| Mất khi restart application | Persistent (RDB/AOF) |
| Không có TTL | Có TTL tự động expire |
| Không có cơ chế đồng bộ | Cluster, replication, sentinel |
| Không hỗ trợ cấu trúc dữ liệu nâng cao | List, Set, Sorted Set, Stream, HyperLogLog |

---

### 45. Mô tả chi tiết chiến lược Cache-Aside và cách Invalidation khi dữ liệu thay đổi.

**Cache-Aside Flow:**
```
READ:
1. req get(key) → cache hit? → return
2. cache miss → query DB
3. set(key, value, TTL)
4. return value

WRITE:
1. delete(key)  // invalidate cache trước
2. update DB
// Lần read sau → cache miss → query DB → set cache
```

**Cache Invalidation Strategy khi update:**
- **Write-Through**: Update DB + cache cùng lúc (nhưng vẫn có race condition)
- **Write-Behind**: Update cache trước, async update DB sau
- **Cache eviction**: Dùng TTL + LRU/LFU (Redis mặc định: noeviction, allkeys-lru, volatile-lru...)

---

### 46. Giải pháp cho Cache Penetration và Cache Avalanche là gì?

**Cache Penetration** — Request liên tục query key không tồn tại → bypass cache → đánh thẳng DB.
- **Giải pháp:** Cache giá trị "null" / "empty" với TTL ngắn
- **Bloom Filter**: Kiểm tra key có tồn tại trước khi query

**Cache Avalanche** — Nhiều key cùng lúc expire → tất cả request đổ dồn vào DB.
- **Giải pháp:** 
  - Random TTL: `TTL = baseTTL + random(0, 300s)`
  - Redis Cluster — phân tán load
  - Rate limiter ở DB layer
  - Pre-warm cache trước khi expire

---

### 47. Khi nào KHÔNG NÊN dùng Cache?

1. **Dữ liệu thay đổi liên tục, không có tính locality** (mỗi request khác nhau) → cache miss rate cao
2. **Dữ liệu nhạy cảm, cần realtime tuyệt đối** (giá cổ phiếu, số dư tài khoản ngân hàng) → stale data không chấp nhận được
3. **Dữ liệu nhỏ, query DB đã nhanh** (< 5ms) → thêm cache chỉ tăng độ phức tạp, không cải thiện đáng kể
4. **Hệ thống đơn giản, 1 instance** — biến static đã đủ

---

### 48. Database Index (B-Tree) hoạt động thế nào? Tại sao nhiều Index lại làm INSERT chậm?

**B-Tree Index:**
- Cấu trúc **cây cân bằng** (balanced tree), mỗi node chứa nhiều key
- Root → Internal → Leaf nodes
- Leaf nodes chứa **con trỏ đến row data** (hoặc primary key, tùy clustered/non-clustered)
- Search: O(log n) thay vì O(n) full scan
- Dùng binary search tại mỗi node

**Tại sao nhiều index làm INSERT chậm?**
- Mỗi INSERT cần **cập nhật tất cả index** trên bảng đó
- B-Tree có maintain **balance** khi insert (split node)
- Mỗi index là một B-Tree riêng — 10 indexes = 10 lần ghi + 10 lần rebalance

---

## JAVA BACKEND

### 49. Trong dự án của bạn, lấy một ví dụ thể hiện đầy đủ 4 tính chất OOP. Tại sao bạn thiết kế như vậy?

Ví dụ với module **Payment**:

```java
// 1. ABSTRACTION — chỉ public method xử lý thanh toán, ẩn chi tiết
public interface PaymentProcessor {
    PaymentResult process(PaymentRequest request);
}

// 2. ENCAPSULATION — dữ liệu riêng tư, chỉ truy cập qua getter
public class PaymentRequest {
    private String orderId;
    private BigDecimal amount;
    private String currency;

    public String getOrderId() { return orderId; }
    // ...
}

// 3. INHERITANCE — các phương thức thanh toán kế thừa
public abstract class BasePaymentProcessor implements PaymentProcessor {
    protected void validate(PaymentRequest req) { /* chung */ }
}

public class VnPayProcessor extends BasePaymentProcessor {
    @Override
    public PaymentResult process(PaymentRequest request) { /* riêng */ }
}

// 4. POLYMORPHISM — xử lý đồng nhất qua interface
PaymentProcessor processor = PaymentFactory.getProcessor("VNPAY");
processor.process(request); // cùng method signature, behavior khác nhau
```

**Tại sao?** — Dễ mở rộng thêm phương thức thanh toán mới (COD, PayPal) mà không sửa code cũ (Open/Closed Principle).

---

### 50. Khi thiết kế module thanh toán (VNPay, Momo, COD, PayPal), khi nào dùng Interface, khi nào dùng Abstract Class?

- **Interface**: Dùng cho **hành vi (behavior)** mà các class không liên quan đều có thể implement:
  ```java
  public interface PaymentProcessor {
      PaymentResult process(PaymentRequest request);
      PaymentRefund refund(RefundRequest request);
  }
  ```
  Interface dùng khi các implementation không share code chung.

- **Abstract Class**: Dùng khi các implementation **share code chung**:
  ```java
  public abstract class BasePaymentProcessor implements PaymentProcessor {
      protected void validateRequest(PaymentRequest req) { ... }
      protected void logTransaction(PaymentResult res) { ... }
      // Subclass chỉ cần implement process(), không cần viết lại validate
  }
  ```

**Pattern điển hình:** Interface `PaymentProcessor` + Abstract `BasePaymentProcessor` + Concrete classes (`VnPayProcessor extends BasePaymentProcessor`).

---

### 51. Trong JVM, dữ liệu nào nằm ở Heap, dữ liệu nào nằm ở Stack? Garbage Collector thu hồi khi nào?

| Stack | Heap |
|---|---|
| Primitive local variables (`int x = 5`) | Objects (`new User()`) |
| Object references (con trỏ đến Heap) | Instance fields, static fields |
| Method call frames | Arrays |
| Mỗi thread có stack riêng | Shared giữa các thread |

**Garbage Collector thu hồi:**
- Khi object **không còn được tham chiếu** từ GC Root (stack frame, static field, JNI reference)
- GC chạy định kỳ hoặc khi heap đầy (minor GC → Eden, major GC → Old Gen)
- Không thể ép GC chạy ngay (`System.gc()` chỉ là hint)

---

### 52. Trong các tình huống sau, bạn chọn ArrayList, LinkedList, HashSet hay HashMap? Tại sao?

**(a) Danh sách sinh viên có thứ tự**
→ **ArrayList**: Truy xuất nhanh O(1) theo index, duy trì thứ tự chèn. Dùng khi chủ yếu đọc, ít chèn/xóa giữa.

**(b) Danh sách email không trùng**
→ **HashSet**: Tự động loại bỏ trùng lặp, kiểm tra tồn tại O(1). `Set<String>` là lựa chọn tự nhiên.

**(c) Tra cứu user theo username**
→ **HashMap<String, User>**: Tìm kiếm O(1) theo key (username). Map là cấu trúc tra cứu nhanh nhất.

**(d) Queue xử lý đơn hàng FIFO**
→ **LinkedList** (khi dùng như Queue): Hoặc dùng `ArrayDeque` (nhanh hơn). LinkedList implement Queue/Deque, thêm đầu/xóa cuối O(1).

---

### 53. Nếu không có IoC Container, việc phát triển ứng dụng Spring sẽ gặp vấn đề gì? DI giải quyết thế nào?

**Không có IoC Container:**
- Phải tự new object everywhere → coupling cao
- Khó test — phải new real dependency
- Không quản lý lifecycle — singleton phải tự implement
- Khó swap implementation

**DI giải quyết:**
- **IoC Container** (ApplicationContext) quản lý tạo, lifecycle, wiring
- Constructor Injection → dependency được inject từ ngoài
- Dễ test — mock dependencies
- Dễ swap implementation — chỉ cần thay bean config

---

### 54. Tại sao Spring phân biệt `@Component`, `@Service`, `@Repository`, `@Controller` dù chúng đều là Bean?

Mặc dù kỹ thuật chúng đều tạo bean, nhưng khác nhau về **mục đích ngữ nghĩa** và **AOP behavior**:

| Annotation | Layer | Spring thêm behavior |
|---|---|---|
| `@Controller` | Presentation | Cho phép exception handling (`@ExceptionHandler`), view resolution |
| `@Service` | Business logic | Chỉ là marker, không có behavior đặc biệt |
| `@Repository` | Data access | Tự động chuyển đổi **PersistenceException** thành **DataAccessException** (Spring's exception translation) |
| `@Component` | Generic | Chỉ là generic bean, không behavior đặc biệt |

Ngoài ra, dùng đúng annotation giúp **code self-documenting** và hỗ trợ **component scanning theo tầng**.

---

### 55. Mô tả Bean Lifecycle của Spring từ lúc khởi tạo đến khi bị hủy. Bạn đã từng dùng `@PostConstruct` hoặc `@PreDestroy` chưa?

**Bean Lifecycle (tóm tắt):**
1. Instantiate: Spring tạo instance qua constructor
2. Populate properties: Inject dependencies (field/setter/constructor)
3. **BeanNameAware** — `setBeanName()`
4. **BeanFactoryAware** — `setBeanFactory()`
5. **ApplicationContextAware** — `setApplicationContext()`
6. **`@PostConstruct`** — init callback
7. **InitializingBean** — `afterPropertiesSet()`
8. Bean sẵn sàng sử dụng
9. **`@PreDestroy`** — cleanup callback (khi context close)
10. **DisposableBean** — `destroy()`

**Có dùng:** `@PostConstruct` thường dùng để khởi tạo dữ liệu (load config, warm cache), `@PreDestroy` để đóng kết nối, giải phóng tài nguyên.

---

### 56. Tại sao hiện nay ưu tiên Constructor Injection thay vì Field Injection (`@Autowired` trực tiếp)?

| Constructor Injection | Field Injection |
|---|---|
| **Immutable** — dùng `final` fields | Không thể final |
| **Testable** — không cần Spring, tự new với mock | Cần Reflection/Spring để inject → không test thuần được |
| **Null safety** — compiler bắt buộc inject | Runtime error nếu quên inject |
| **Dependency rõ ràng** — thấy ngay dependencies qua constructor | Phải đọc toàn bộ class mới biết |
| **Circular dependency** — detect ngay khi compile | Chỉ phát hiện runtime |

Spring hiện khuyến nghí dùng Constructor Injection (từ Spring 4.x).

---

### 57. Thiết kế API cho module Quản lý Sinh viên đúng chuẩn RESTful. Mô tả URL, HTTP Method và Status Code cho các thao tác thêm, sửa, xóa, tìm kiếm.

| Thao tác | HTTP Method | URL | Status Code |
|---|---|---|---|
| Lấy danh sách | `GET` | `/api/v1/students` | `200 OK` |
| Lấy chi tiết (theo ID) | `GET` | `/api/v1/students/{id}` | `200 OK` / `404 Not Found` |
| Thêm mới | `POST` | `/api/v1/students` | `201 Created` |
| Cập nhật toàn bộ | `PUT` | `/api/v1/students/{id}` | `200 OK` / `404` |
| Cập nhật một phần | `PATCH` | `/api/v1/students/{id}` | `200 OK` / `404` |
| Xóa | `DELETE` | `/api/v1/students/{id}` | `204 No Content` / `404` |
| Tìm kiếm theo tên | `GET` | `/api/v1/students?name=phong` | `200 OK` |
| Phân trang | `GET` | `/api/v1/students?page=0&size=20` | `200 OK` |

**Nguyên tắc:**
- URL chỉ danh từ (resources) số nhiều
- HTTP Method chỉ hành động
- Status Code chuẩn REST

---

### 58. Khi nào dùng `@PathVariable`, `@RequestParam`, `@RequestBody`? Cho ví dụ thực tế trong dự án.

| Annotation | Khi nào | Ví dụ |
|---|---|---|
| `@PathVariable` | Lấy giá trị từ **URL path** | `GET /api/students/{id}` → `@PathVariable Long id` |
| `@RequestParam` | Lấy giá trị từ **query string** | `GET /api/students?name=phong&page=1` → `@RequestParam String name` |
| `@RequestBody` | Lấy dữ liệu từ **body của request** (POST, PUT, PATCH) | `POST /api/students` → `@RequestBody CreateStudentRequest request` |

**Ví dụ thực tế:**
```java
@GetMapping("/students/{id}/courses")
public List<Course> getStudentCourses(
    @PathVariable Long id,                    // từ URL
    @RequestParam(defaultValue = "0") int page,  // từ query
    @RequestParam(defaultValue = "ACTIVE") String status
) { ... }

@PostMapping("/students")
public Student createStudent(
    @RequestBody @Valid CreateStudentRequest request  // từ body
) { ... }
```

---

### 59. Nếu toàn bộ API phải trả về cùng định dạng JSON khi lỗi, bạn thiết kế thế nào? Tại sao nên dùng `@ControllerAdvice`?

**Thiết kế response format:**
```json
{
  "status": 400,
  "error": "BAD_REQUEST",
  "message": "Email không được để trống",
  "path": "/api/v1/students",
  "timestamp": "2024-01-15T10:30:00Z",
  "errors": ["field: email, message: không được để trống"]
}
```

**Tại sao dùng `@ControllerAdvice`:**
- **Centralized** — tất cả exception xử lý một chỗ
- **Tách biệt khỏi business logic** — controller không cần try-catch
- **Dễ maintain** — thêm/sửa format ở một nơi
- **Tự động áp dụng cho tất cả controller** (hoặc selective package)

```java
@ControllerAdvice
public class GlobalExceptionHandler {
    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ResponseEntity<ErrorResponse> handleValidation(MethodArgumentNotValidException ex) {
        // mapping + trả về ErrorResponse
    }

    @ExceptionHandler(ResourceNotFoundException.class)
    public ResponseEntity<ErrorResponse> handleNotFound(ResourceNotFoundException ex) {
        return ResponseEntity.status(HttpStatus.NOT_FOUND).body(...);
    }
}
```

---

### 60. Mô tả quy trình xác thực bằng JWT trong Spring Security từ lúc đăng nhập đến khi gọi API tiếp theo. JWT gồm những phần nào? Access Token và Refresh Token khác nhau ra sao?

**Quy trình:**
1. **Login:** `POST /api/auth/login` → gửi `email + password`
2. **Server xác thực** → tạo **Access Token** (JWT) + **Refresh Token** (JWT hoặc opaque)
3. **Trả về:** `{ accessToken, refreshToken, expiresIn }`
4. **Client lưu token** (thường: accessToken trong memory, refreshToken trong httpOnly cookie)
5. **Gọi API:** `GET /api/students` → header `Authorization: Bearer <accessToken>`
6. **Spring Security Filter** (`JwtAuthenticationFilter`) verify signature + expiry → set SecurityContext
7. **Khi accessToken hết hạn** → gọi `POST /api/auth/refresh` với refreshToken → nhận accessToken mới

**JWT structure (3 parts, base64-encoded):**
`HEADER.PAYLOAD.SIGNATURE`
- **Header**: `{ "alg": "RS256", "typ": "JWT" }`
- **Payload**: claims (`sub`, `iat`, `exp`, `roles`)
- **Signature**: `HMACSHA256(base64UrlEncode(header) + "." + base64UrlEncode(payload), secret)`

**Access Token vs Refresh Token:**
| Access Token | Refresh Token |
|---|---|
| Short-lived (15-30 phút) | Long-lived (7-30 ngày) |
| Gửi trong mọi request | Chỉ gửi khi refresh |
| Nếu bị lộ → attacker chỉ dùng được trong thời gian ngắn | Nếu bị lộ → attacker refresh được (cần rotation + reuse detection) |

---

### 61. Trong API tạo đơn hàng cần lưu Order, OrderDetail và trừ tồn kho — nếu bước cuối lỗi thì sao? Tại sao phải dùng `@Transactional`?

**Nếu không có `@Transactional`:**
- Đã lưu Order + OrderDetail (DB đã ghi)
- Trừ tồn kho lỗi (exception)
- → **Dữ liệu không nhất quán**: Order tồn tại nhưng tồn kho không giảm

**`@Transactional` giải quyết:**
- Tất cả operations trong cùng một **database transaction**
- Nếu bất kỳ bước nào fail → **rollback toàn bộ**
- Order, OrderDetail, và update inventory hoặc là **tất cả thành công, hoặc không có gì thay đổi** (atomicity)

---

### 62. Giải thích `Propagation.REQUIRED` và `Propagation.REQUIRES_NEW` bằng tình huống thực tế: tạo đơn hàng + ghi log.

**`Propagation.REQUIRED` (default):**
```java
@Transactional
public void createOrder(Order order) {
    orderRepo.save(order);        // tham gia transaction hiện tại
    logService.log("created");    // cùng transaction
    // Nếu logService.log() fail → createOrder cũng rollback
}
```
→ Cả order + log cùng một transaction. Log fail → order cũng mất.

**`Propagation.REQUIRES_NEW`:**
```java
@Transactional
public void createOrder(Order order) {
    orderRepo.save(order);
    logService.log("created");    // REQUIRES_NEW → transaction riêng
    // Nếu logService.log() fail → chỉ log rollback, order vẫn commit
}
```
→ Log có transaction riêng, không ảnh hưởng đến main transaction. Dùng khi **không muốn log ảnh hưởng đến business transaction** (hoặc ngược lại).

---

### 63. Bạn đã từng gặp `@Transactional` không rollback? Nêu các nguyên nhân phổ biến.

1. **Exception bị catch trong method** — Spring chỉ rollback khi exception **throws ra khỏi method**:
   ```java
   @Transactional
   public void create() {
       try { repo.save(...); } catch (Exception e) {
           log.error(e); // không throw → không rollback!
       }
   }
   ```

2. **Checked Exception** — Mặc định `@Transactional` chỉ rollback trên **RuntimeException** và **Error**, không rollback checked exception trừ khi cấu hình `rollbackFor = Exception.class`

3. **Self-invocation (proxy không hoạt động)** — Gọi method `@Transactional` từ **cùng class** → bypass proxy:
   ```java
   public void outer() {
       this.innerTransactional(); // không qua proxy → không transactional
   }
   @Transactional
   public void innerTransactional() { ... }
   ```
   → Giải pháp: inject self proxy, hoặc tách class riêng

4. **Transaction không bắt đầu được do propagation hoặc datasource config sai**

---

### 64. Theo nguyên tắc FIRST, thế nào là một Unit Test tốt? Trong dự án bạn thường test lớp nào?

**FIRST:**
- **F**ast — Chạy nhanh (ms)
- **I**solated — Không phụ thuộc lẫn nhau, không phụ thuộc DB/network
- **R**epeatable — Chạy lần nào cũng cùng kết quả
- **S**elf-validating — Tự pass/fail, không cần kiểm tra thủ công
- **T**imely — Viết đúng lúc (TDD: trước code production)

**Trong dự án:** Thường test **Service Layer** — vì chứa business logic phức tạp nhất. Repository và Controller có integration test riêng.

---

### 65. Phân biệt `@Mock`, `@Spy` và `@InjectMocks` trong Mockito. Khi nào dùng `@Spy` thay vì `@Mock`?

| Annotation | Mô tả |
|---|---|
| `@Mock` | Tạo **mock object hoàn toàn** — mọi method trả về default (null, 0, false). Không gọi code thật. |
| `@Spy` | Tạo **wrapper quanh object thật** — mặc định gọi code thật, nhưng có thể `when().thenReturn()` để override từng method. |
| `@InjectMocks` | Tạo instance của class cần test và **inject các mock/spy** vào class đó (qua constructor, setter, field). |

**Khi nào dùng `@Spy` thay vì `@Mock`:**
- Khi muốn **giữ behavior thật** của hầu hết methods, chỉ mock một vài method
- Ví dụ: Spy một List → thêm phần tử thật, nhưng mock `size()` trả về 100

---

### 66. Service phụ thuộc vào Repository và EmailService — bạn viết Unit Test như thế nào? Mock những gì?

```java
@ExtendWith(MockitoExtension.class)
class OrderServiceTest {

    @Mock
    private OrderRepository orderRepository;

    @Mock
    private EmailService emailService;

    @InjectMocks
    private OrderService orderService;

    @Test
    void createOrder_Success() {
        // Given
        Order order = new Order();
        when(orderRepository.save(any(Order.class))).thenReturn(order);
        when(emailService.sendConfirmation(anyString())).thenReturn(true);

        // When
        Order result = orderService.createOrder(order);

        // Then
        assertNotNull(result);
        verify(orderRepository).save(order);
        verify(emailService).sendConfirmation(order.getEmail());
    }

    @Test
    void createOrder_EmailFails_StillSavesOrder() {
        // Given
        Order order = new Order();
        when(orderRepository.save(any(Order.class))).thenReturn(order);
        when(emailService.sendConfirmation(anyString())).thenThrow(new EmailException("SMTP down"));

        // When
        Order result = orderService.createOrder(order);

        // Then
        assertNotNull(result);
        verify(orderRepository).save(order);
        verify(emailService).sendConfirmation(anyString());
        // Nếu business rule: email fail không rollback order
    }
}
```

**Mock:** `OrderRepository` + `EmailService` — vì chúng là external dependencies (DB, SMTP). Chỉ test logic của `OrderService`.

---

### 67. API đang chạy rất chậm khi có 2.000 người dùng đồng thời. Bạn phân tích nguyên nhân theo thứ tự nào? Những công cụ nào bạn sử dụng để debug?

**Thứ tự phân tích:**
1. **Monitoring overview** — Kiểm tra CPU, RAM, Disk IO, Network (Grafana, CloudWatch)
2. **DB bottleneck** — Slow query log, connection pool exhaustion, lock contention
   - Tool: `EXPLAIN ANALYZE`, pg_stat_activity (PostgreSQL), MySQL slow_query_log
3. **Application profiling** — Thread dump, heap dump, memory leak
   - Tool: VisualVM, async-profiler, JProfiler
4. **External dependencies** — API calls to 3rd party timeout
   - Tool: Distributed tracing (Jaeger, Zipkin), APM (Datadog, New Relic)
5. **Infrastructure** — Kubernetes pod resource limit, network bandwidth
6. **Code review** — N+1 query, missing cache, blocking calls trong thread pool

**Công cụ debug:**
- **APM:** Datadog, New Relic, Elastic APM
- **Profiling:** async-profiler, VisualVM, JMC (JDK Mission Control)
- **Database:** pgBadger, MySQLTuner, `SHOW PROCESSLIST`
- **Logging:** ELK Stack (Elasticsearch, Logstash, Kibana), Loki + Grafana

---

### 68. API bị timeout khi gọi đến một external service. Bạn xử lý thế nào để hệ thống không bị ảnh hưởng?

1. **Set timeout:** `RestTemplate` / `WebClient` / `Feign` — luôn set connect + read timeout (VD: 2s)
2. **Circuit Breaker** (Resilience4j):
   - Nếu fail > threshold → mở circuit → trả về fallback ngay, không gọi external
3. **Fallback mechanism:**
   - Trả về cached data
   - Retry với exponential backoff
   - Trả về response mặc định (graceful degradation)
4. **Bulkhead / Thread pool isolation:**
   - Dùng thread pool riêng cho external call → không ảnh hưởng thread pool chính
5. **Async + Queue:** Nếu không cần response ngay → gửi message queue, xử lý sau

---

### 69. Tại sao không dùng `ddl-auto=update` trên Production? Thay thế bằng gì?

**Lý do không dùng:**
- **Nguy hiểm — có thể xóa dữ liệu**: Nếu mapping sai, Hibernate có thể drop column/table
- **Không kiểm soát được thứ tự migration** — không biết thay đổi nào đã chạy
- **Không rollback được** — nếu migration lỗi, không revert
- **Không review được** — thay đổi schema tự động, không qua code review

**Thay thế bằng:** **Database Migration Tool** (Flyway hoặc Liquibase)
- Script SQL versioned (`V1__create_user_table.sql`, `V2__add_email_column.sql`)
- Có thể rollback (Flyway undo hoặc viết migration mới)
- Track trạng thái qua bảng `flyway_schema_history`
- An toàn, có review, có thể chạy CI/CD

---

## FRONTEND & REACTJS

### 70. ReactJS là gì và tư duy Component-Based Architecture nghĩa là gì?

**ReactJS** là thư viện JavaScript (do Facebook phát triển) để xây dựng giao diện người dùng (UI), dựa trên **component** và **declarative rendering**.

**Component-Based Architecture:** 
- UI được chia thành các **component độc lập, tái sử dụng**
- Mỗi component quản lý **state và UI riêng**
- Component có thể lồng nhau, ghép lại thành UI phức tạp
- **"Think in React"**: Bắt đầu từ UI mockup → phân rã thành component tree → build từ dưới lên

---

### 71. JSX là gì và trình biên dịch xử lý JSX như thế nào?

**JSX (JavaScript XML)** là cú pháp mở rộng của JavaScript trông giống HTML, dùng để mô tả UI trong React.

**Cách trình biên dịch xử lý:**
JSX → **Babel** (hoặc TypeScript compiler) → `React.createElement()` → Virtual DOM element

```jsx
// JSX:
<div className="container">
  <h1>Hello {name}</h1>
</div>

// Sau khi Babel biên dịch:
React.createElement("div", { className: "container" },
  React.createElement("h1", null, `Hello ${name}`)
)
```

---

### 72. Sự khác biệt cơ bản giữa Class Component và Functional Component?

| Class Component | Functional Component |
|---|---|
| `class MyComp extends React.Component` | `function MyComp(props)` hoặc `const MyComp = (props) => ...` |
| Có `this.state`, `this.setState()` | Dùng `useState` hook |
| Lifecycle methods: `componentDidMount`, `componentDidUpdate`, `componentWillUnmount` | Dùng `useEffect` |
| Có `this` context (bind cần thiết) | Không có `this` |
| Dài dòng hơn | Ngắn gọn, dễ đọc |
| **Không còn được khuyến khích** (React 16.8+) | **Được khuyến khích** (hiện tại) |

---

### 73. Cơ chế Virtual DOM và Diffing Algorithm hoạt động như thế nào?

**Virtual DOM** là bản sao nhẹ của Real DOM dưới dạng object JavaScript.

**Quy trình:**
1. **Render** → Tạo Virtual DOM tree mới
2. **Diff** → So sánh Virtual DOM cũ và mới
3. **Reconciliation** → Tính toán "minimal set of changes" cần update
4. **Commit** → Apply changes vào Real DOM

**Diffing Algorithm (Reconciliation):**
- **Different types** → Replace whole subtree (VD: `<div>` → `<span>`)
- **Same type** → Update attributes, recursive diff children
- **Key prop** → Xác định element nào thay đổi, xóa, thêm (không dùng index)

**Kết quả:** Chỉ cập nhật đúng node cần thay đổi trên Real DOM, không re-render toàn bộ.

---

### 74. Sự khác biệt cơ bản giữa props và state?

| Props | State |
|---|---|
| **Read-only** (immutable) | **Mutable** (qua setter) |
| **Từ cha truyền xuống** | **Nội bộ trong component** |
| Component con **không thể thay đổi** props | Component tự quản lý và thay đổi state |
| Giống "function parameters" | Giống "local variables" |
| Khi props thay đổi → component re-render | Khi state thay đổi → component re-render |

---

### 75. 4 trường hợp khiến React Component bị Re-render?

1. **State thay đổi** — `setState()` / `useState` setter được gọi
2. **Props thay đổi** — Component cha truyền props khác
3. **Parent re-render** — Component cha re-render → tất cả con cũng re-render (mặc định)
4. **Context thay đổi** — Component dùng `useContext()` với context value thay đổi

---

### 76. Thuộc tính `key` khi render danh sách bằng `.map()` có vai trò gì? Tại sao không nên dùng `index` làm key?

**Vai trò của `key`:**
- Giúp React **nhận diện từng element** trong danh sách
- Tối ưu reconciliation — React biết element nào thêm, xóa, sửa
- Duy trì state của component con khi thứ tự thay đổi

**Tại sao không nên dùng `index`:**
- Nếu danh sách **thay đổi thứ tự** (sort, filter, thêm/xóa đầu):
  - React không biết element nào di chuyển → re-render **toàn bộ danh sách**
  - State của component con **bị sai** (VD: `<input>` trong mỗi item mất giá trị khi thêm item mới)
- **Chỉ dùng index khi:** danh sách tĩnh, không thêm/xóa/sắp xếp

---

### 77. Tính chất "bất đồng bộ" của `useState` nghĩa là gì? Cách cập nhật state đúng khi giá trị mới phụ thuộc vào giá trị cũ?

**"Bất đồng bộ":** `setState()` không cập nhật state ngay lập tức. React **batch** các setState và update trong một lần re-render.

```jsx
const [count, setCount] = useState(0);

const handleClick = () => {
  setCount(count + 1); // count = 0
  setCount(count + 1); // count = 0 (chưa update)
  // Kết quả: count = 1, không phải 2!
};
```

**Cách đúng khi value mới phụ thuộc value cũ — dùng functional update:**
```jsx
setCount(prev => prev + 1);
setCount(prev => prev + 1);
// Kết quả: count = 2
```

---

### 78. Ý nghĩa của các trường hợp truyền Dependency Array vào `useEffect`?

| Dependency Array | Behavior |
|---|---|
| `useEffect(() => {...})` | **Không dependency array** — chạy **mỗi lần component re-render** |
| `useEffect(() => {...}, [])` | **Mảng rỗng** — chạy **1 lần** khi mount (giống `componentDidMount`) |
| `useEffect(() => {...}, [dep1, dep2])` | Chạy lại **khi `dep1` hoặc `dep2` thay đổi** |

---

### 79. Hàm Cleanup trong `useEffect` được gọi khi nào và dùng để làm gì?

**Khi được gọi:**
1. Trước khi component **unmount** (rời khỏi DOM)
2. Trước khi effect **chạy lại** (khi dependency thay đổi) — cleanup effect cũ rồi mới chạy effect mới

**Dùng để:** Dọn dẹp tài nguyên:
- Hủy subscription / WebSocket connection
- Clear interval / timeout
- Hủy AbortController (hủy fetch request)
- Remove event listener

```jsx
useEffect(() => {
  const timer = setInterval(() => {...}, 1000);
  return () => clearInterval(timer); // cleanup
}, []);
```

---

### 80. Sự khác biệt bản chất giữa `useMemo` và `useCallback`? Khi nào thực sự cần dùng?

| `useMemo` | `useCallback` |
|---|---|
| **Cache giá trị** (value) | **Cache function** |
| `const result = useMemo(() => computeExpensive(a, b), [a, b])` | `const handleClick = useCallback(() => {...}, [dep])` |
| Trả về **kết quả của function** | Trả về **chính function** |
| Dùng khi computation nặng | Dùng khi truyền callback xuống component con (để tránh re-render con không cần thiết) |

**Khi nào thực sự cần:**
- `useMemo`: Khi computation thực sự nặng (VD: filter 10,000 items, tính toán phức tạp). **Không dùng cho mọi thứ** — overhead của useMemo còn lớn hơn benefit với tính toán đơn giản.
- `useCallback`: Khi component con dùng `React.memo()` và nhận callback làm props. Nếu không dùng `useCallback`, mỗi lần re-render tạo function mới → `React.memo` không có tác dụng.

---

### 81. Hai Quy tắc bắt buộc khi sử dụng React Hooks (Rules of Hooks)?

1. **Chỉ gọi Hooks ở top-level:**
   - Không gọi trong điều kiện (`if`), vòng lặp (`for`), hay hàm lồng
   - React dựa vào **thứ tự gọi hooks** giữa các lần render — nếu thứ tự thay đổi, state bị sai

2. **Chỉ gọi Hooks từ React functions:**
   - Từ **Functional Component** hoặc **Custom Hook**
   - Không gọi từ regular JavaScript function, class component, callback

---

### 82. Custom Hook là gì và điều kiện bắt buộc khi tạo?

**Custom Hook** là một hàm JavaScript tái sử dụng, dùng để **trích xuất logic có state** từ component.

**Điều kiện bắt buộc:**
- Tên bắt đầu bằng `use` (VD: `useAuth`, `useLocalStorage`)
- Bên trong có thể gọi các React hooks khác (`useState`, `useEffect`, `useContext`...)
- Tuân thủ Rules of Hooks

```js
function useLocalStorage(key, initialValue) {
  const [value, setValue] = useState(() => {
    const stored = localStorage.getItem(key);
    return stored ? JSON.parse(stored) : initialValue;
  });

  useEffect(() => {
    localStorage.setItem(key, JSON.stringify(value));
  }, [key, value]);

  return [value, setValue];
}
```

---

### 83. Hiện tượng "Stale Closure" trong React Hooks là gì? Cho ví dụ cụ thể.

**Stale Closure** xảy ra khi một closure (callback) "nhớ" giá trị **cũ** của state/variable, không phải giá trị hiện tại, do closure được tạo tại thời điểm render trước.

**Ví dụ:**
```jsx
function Counter() {
  const [count, setCount] = useState(0);

  useEffect(() => {
    const timer = setInterval(() => {
      setCount(count + 1); // Stale closure: count luôn là 0
    }, 1000);
    return () => clearInterval(timer);
  }, []); // dependency array rỗng → không chạy lại

  return <div>{count}</div>;
}
// count luôn là 1 — không bao giờ tăng lên 2
```

**Giải pháp:**
```jsx
// Cách 1: Functional update
setCount(prev => prev + 1);

// Cách 2: Thêm dependency
useEffect(() => {
  const timer = setInterval(() => setCount(count + 1), 1000);
  return () => clearInterval(timer);
}, [count]);

// Cách 3: useRef
const countRef = useRef(count);
countRef.current = count;
setInterval(() => setCount(countRef.current + 1), 1000);
```

---

### 84. Hai điểm khác biệt chính giữa `useRef` và `useState`?

| `useRef` | `useState` |
|---|---|
| **Không gây re-render** khi thay đổi `.current` | **Gây re-render** khi setter được gọi |
| **Mutable** — có thể thay đổi `.current` trực tiếp | **Immutable** — phải qua setter |
| Dùng để lưu giá trị không ảnh hưởng UI (DOM ref, interval ID, previous value) | Dùng cho dữ liệu hiển thị trên UI |
| `const ref = useRef(initialValue)` | `const [state, setState] = useState(initialValue)` |
| Đọc/ghi: `ref.current = newValue` | Đọc: `state`, Ghi: `setState(newValue)` |

---

### 85. Khái niệm "Unidirectional Data Flow" trong React nghĩa là gì?

**Unidirectional Data Flow (Luồng dữ liệu một chiều)**:
- Dữ liệu chỉ đi **từ trên xuống dưới** (parent → child) qua props
- Component con **không thể trực tiếp thay đổi** dữ liệu của cha
- Component con tác động ngược lên cha bằng cách **gọi callback** mà cha truyền xuống

```
Parent State → Parent Component → props → Child Component
                  ↑                                  |
                  |──── callback (gọi lên) ←──────────|
```

**Lợi ích:** Dễ debug, dễ predict — biết chính xác state thay đổi từ đâu.

---

### 86. Vấn đề "Prop Drilling" là gì và cách khắc phục?

**Prop Drilling:** Khi phải truyền props qua nhiều cấp component trung gian không cần dùng đến nó, chỉ để đưa dữ liệu xuống component sâu nhất.

```
App → Header (không cần user) → NavBar (không cần) → UserMenu (cần user)
                                                                    ↑
                                                 user phải đi qua 3 lớp
```

**Cách khắc phục:**
1. **Context API** — Tạo context, component sâu nhất dùng `useContext()`
2. **Component Composition** — "Nâng" component lên cao hơn:
   ```jsx
   // Thay vì:
   <Header user={user} />
   // Làm:
   <Header><UserMenu user={user} /></Header>
   // Header nhận children, không cần biết user
   ```
3. **State Management** (Zustand, Redux)

---

### 87. Nhược điểm lớn nhất về hiệu năng của Context API khi ứng dụng phình to?

**Vấn đề:** Khi Context value thay đổi → **tất cả component dùng context đó đều re-render**, kể cả component không liên quan đến phần dữ liệu vừa thay đổi.

**Ví dụ:** Một context chứa cả `user` và `theme`:
- Khi `theme` thay đổi → component chỉ dùng `user` cũng re-render vì context value thay đổi

**Giải pháp:**
- Tách context nhỏ (UserContext riêng, ThemeContext riêng)
- Dùng `React.memo` + `useMemo` để kiểm soát re-render
- Chuyển sang Zustand hoặc Redux (có selector, chỉ re-render component nào dùng đúng phần data thay đổi)

---

### 88. "Client State" và "Server State" khác nhau như thế nào? Tại sao cần phân biệt?

| Client State | Server State |
|---|---|
| Dữ liệu chỉ tồn tại ở client (local) | Dữ liệu được lưu trên server (DB) |
| Không cần đồng bộ với server | Cần đồng bộ (fetch, cache, invalidate, refetch) |
| Ví dụ: `isModalOpen`, `form input`, `theme` | Ví dụ: danh sách user, product, order |
| Quản lý đơn giản (useState) | Cần cache, stale-while-revalidate, background refetch |

**Tại sao cần phân biệt:** Server state cần các thư viện chuyên biệt (TanStack Query, SWR) để xử lý caching, background refetch, optimistic update, loading/error states — nếu dùng `useState` + `useEffect` thủ công thì code dài, dễ bug.

---

### 89. Trong React Router v6, component `<Outlet />` đóng vai trò gì?

**`<Outlet />`** là nơi để render **nội dung của route con** trong layout route.

```jsx
<Routes>
  <Route path="/dashboard" element={<DashboardLayout />}>
    <Route index element={<Overview />} />
    <Route path="users" element={<UserList />} />
    <Route path="users/:id" element={<UserDetail />} />
  </Route>
</Routes>

// DashboardLayout.jsx
function DashboardLayout() {
  return (
    <div>
      <Sidebar />
      <main>
        <Outlet /> {/* Đây là nơi Overview / UserList / UserDetail được render */}
      </main>
    </div>
  );
}
```

**Gọi là "nested routes" pattern** — layout chung, nội dung thay đổi theo route.

---

### 90. Pattern để tạo Protected Route bảo vệ trang cần đăng nhập?

```jsx
// ProtectedRoute.jsx
function ProtectedRoute({ children }) {
  const { user, loading } = useAuth();
  const location = useLocation();

  if (loading) return <Spinner />;
  if (!user) return <Navigate to="/login" state={{ from: location }} replace />;

  return children;
}

// App.jsx
<Routes>
  <Route path="/login" element={<Login />} />
  <Route path="/dashboard" element={
    <ProtectedRoute>
      <Dashboard />
    </ProtectedRoute>
  } />
</Routes>
```

**Pattern:**
- Component `ProtectedRoute` kiểm tra authentication status
- Nếu chưa login → `Navigate` (redirect đến `/login`, nhớ lại trang định đến)
- Nếu đã login → render `children`
- Dùng `replace` để không push vào history

---

### 91. Thư viện State Management tập trung (Zustand/Redux) giải quyết gì tốt hơn Context API?

1. **Selective re-render:** Zustand/Redux chỉ re-render component nào dùng đúng phần state thay đổi (qua selector). Context API re-render tất cả consumer.
2. **Middleware:** Redux có middleware (Redux Thunk, Saga, Logger). Zustand có subscribe + devtools.
3. **DevTools:** Redux DevTools mạnh — time-travel debugging, trace action → state change.
4. **Tách logic khỏi component:** Actions/reducers ở ngoài, component chỉ dispatch + select.
5. **Dễ test:** Redux reducer là pure function — test dễ hơn context với component.

---

### 92. `React.memo` tối ưu hiệu năng bằng cơ chế nào? Khi nào nó vô dụng?

**Cơ chế:** `React.memo` **shallow compare** props của component. Nếu props giống với lần render trước → **skip re-render** (dùng lại kết quả cũ).

```jsx
const ExpensiveList = React.memo(({ items }) => {
  return items.map(item => <div key={item.id}>{item.name}</div>);
});

// Chỉ re-render khi items reference thay đổi
```

**Khi nào vô dụng:**
1. **Props luôn thay đổi** — nếu parent tạo object/function mới mỗi lần render, React.memo không có tác dụng
2. **Component đã nhẹ** — overhead của shallow compare còn lớn hơn cost re-render
3. **Props chứa function inline** — nếu không dùng `useCallback`, mỗi lần render tạo function mới → memo không detect được
4. **Children thay đổi** — `React.memo` chỉ check props, không check children

---

### 93. Code Splitting giải quyết vấn đề gì? Cách implement trong React?

**Vấn đề:** Bundle JavaScript quá lớn → thời gian tải trang lần đầu chậm (FP, FCP, LCP).

**Giải pháp:** **Code Splitting** — chia bundle thành nhiều chunk nhỏ, chỉ tải chunk cần thiết cho trang hiện tại.

**Cách implement trong React:**
```jsx
import { lazy, Suspense } from 'react';

// Code splitting tại route level:
const Dashboard = lazy(() => import('./pages/Dashboard'));
const AdminPanel = lazy(() => import('./pages/AdminPanel'));

function App() {
  return (
    <Suspense fallback={<Loading />}>
      <Routes>
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/admin" element={<AdminPanel />} />
      </Routes>
    </Suspense>
  );
}
```

**Kết quả:** Mỗi page là một chunk riêng. User chỉ tải chunk của page họ truy cập.

---

### 94. `React.lazy` và `Suspense` phối hợp như thế nào để thực hiện Lazy Loading?

**Quy trình:**
1. **`React.lazy(() => import('./Component'))`** — Tạo một component đặc biệt, chỉ dynamic import khi component được render lần đầu
2. **`<Suspense fallback={<Loading />}>`** — Wrap component lazy, hiển thị `fallback` trong khi chunk đang tải
3. Khi chunk tải xong → React render component thật
4. Nếu chunk fail → error boundary bắt lỗi

```jsx
const MarketingPage = lazy(() => import('./MarketingPage'));

function App() {
  return (
    <ErrorBoundary>
      <Suspense fallback={<PageSkeleton />}>
        <MarketingPage />
      </Suspense>
    </ErrorBoundary>
  );
}
```

---

### 95. Controlled Component và Uncontrolled Component khác nhau thế nào?

| Controlled Component | Uncontrolled Component |
|---|---|
| Form data được quản lý bởi **React state** | Form data được quản lý bởi **DOM** |
| `value={state} onChange={setState}` | `defaultValue="..."` + `ref` để đọc value |
| React là "single source of truth" | DOM là source of truth |
| Validate realtime dễ | Validate khi submit (dùng ref) |
| Mỗi lần gõ → re-render | Không re-render khi gõ |

```jsx
// Controlled
const [email, setEmail] = useState('');
<input value={email} onChange={e => setEmail(e.target.value)} />;

// Uncontrolled
const inputRef = useRef(null);
<input ref={inputRef} defaultValue="user@example.com" />;
// Đọc: inputRef.current.value
```

**Khuyến khích dùng Controlled** — React document khuyến nghĩ dùng controlled trong hầu hết trường hợp.

---

### 96. Tại sao KHÔNG nên mutate trực tiếp State/Props?

**Với state:**
```jsx
// SAI:
const [users, setUsers] = useState([{ id: 1, name: 'A' }]);
users[0].name = 'B'; // mutate trực tiếp
setUsers(users); // React không detect được thay đổi → không re-render

// ĐÚNG:
setUsers(users.map(u => u.id === 1 ? { ...u, name: 'B' } : u));
```

**Với props:**
- Props là **read-only** — mutate props là anti-pattern, source of truth bị phá vỡ

**Vì sao?**
- **React so sánh bằng reference** (shallow compare) — mutate object không đổi reference → React không biết thay đổi → không re-render
- **Bug khó debug** — dữ liệu thay đổi nhưng UI không update
- **Side effect khó lường** — mutation ảnh hưởng đến component khác dùng cùng reference

---

### 97. Sự khác biệt giữa `useLayoutEffect` và `useEffect`?

| `useEffect` | `useLayoutEffect` |
|---|---|
| Chạy **sau khi** browser paint (async) | Chạy **trước khi** browser paint (sync) |
| Không block UI update | Block UI update — chạy xong mới paint |
| Dùng cho: fetch data, subscription, log, side effect không ảnh hưởng layout | Dùng cho: đo kích thước DOM, đọc scroll position, set state ảnh hưởng layout ngay |
| Thường dùng | Chỉ dùng **khi thực sự cần** (VD: đo tooltip position rồi setState → tránh flicker) |

**Khuyến nghị:** Mặc định dùng `useEffect`. Nếu thấy UI bị flicker (layout thay đổi sau paint) → thử `useLayoutEffect`.

---

### 98. TanStack Query (React Query) tự động hóa những gì so với việc tự dùng `useState` + `useEffect` để fetch data?

| Tự làm (useState + useEffect) | TanStack Query |
|---|---|
| Tự quản lý loading, error, data state | Tự động: `{ data, isLoading, isError }` |
| Phải tự viết cache logic | **Cache tự động** — stale-while-revalidate |
| Không có background refetch | **Background refetch** khi window focus, reconnect |
| Không có retry | **Auto retry** với exponential backoff |
| Không có pagination/cache cho pagination | `useInfiniteQuery`, `keepPreviousData` |
| Không có optimistic update | `onMutate` optimistic update + rollback |
| Không có devtools | **React Query DevTools** — debug cache, queries |
| Code dài, khó maintain | Code ngắn gọn, declarative |

```jsx
// Tự làm: 50+ dòng
// TanStack Query:
const { data, isLoading } = useQuery({
  queryKey: ['users'],
  queryFn: () => fetch('/api/users').then(r => r.json())
});
```

---

### 99. Tại sao lưu JWT vào `localStorage` lại nguy hiểm? Bạn đang lưu token ở đâu trong dự án?

**Nguy hiểm của `localStorage`:**
- **XSS vulnerability** — Nếu có XSS, attacker đọc được `localStorage` → lấy token → toàn quyền
- Không có cơ chế bảo vệ (không httpOnly, không sameSite)

**Các phương án an toàn hơn:**
1. **httpOnly cookie** — Không thể đọc bằng JavaScript → an toàn trước XSS
   - Nhưng dễ bị **CSRF** (cần SameSite=Strict + CSRF token)
2. **Memory (React state) + refresh token trong httpOnly cookie** — AccessToken ở memory, mất khi reload → phải refresh
3. **BFF (Backend For Frontend)** — Token hoàn toàn ở server, client không thấy

**Trong dự án nên dùng:**
- `accessToken` trong memory (hoặc sessionStorage tạm)
- `refreshToken` trong httpOnly cookie với `Secure`, `SameSite=Strict`
- Hoặc dùng BFF pattern

---

### 100. Trong React, bạn nên test những gì? Chiến lược testing cho Frontend là gì?

**Nên test:**
1. **User interactions** — Click, input, submit → UI thay đổi đúng
2. **Rendering logic** — Render đúng theo props/state (VD: loading → spinner, error → error message)
3. **Business logic trong custom hooks** — Logic thuần túy
4. **Component behavior** — Không test implementation detail (state, internal method)
5. **Edge cases** — Empty list, error state, loading state

**Không nên test:**
- Implementation details (state, internal functions)
- Style / CSS
- Third-party library behavior

**Chiến lược (Testing Trophy):**
- **Unit Test** — Logic, hooks, utils
- **Integration Test** — Component + user interaction (RTL) — **quan trọng nhất**
- **E2E Test** — Cypress / Playwright — critical user flows

---

### 101. Tại sao nên dùng React Testing Library thay vì Enzyme hoặc test trực tiếp state/DOM?

| React Testing Library | Enzyme |
|---|---|
| Test **từ góc nhìn người dùng** (component behavior) | Test **implementation detail** (state, internal methods) |
| Tìm element bằng text/role (accessibility) | Tìm bằng class, ID, instance |
| Không cho phép truy cập state/instance → đúng triết lý React | Cho phép `.state()`, `.instance()` → test implementation, dễ fragile |
| Khuyến khích từ React team | Không còn được React khuyến khích |
| Dễ maintain — refactor code không ảnh hưởng test nếu behavior giữ nguyên | Dễ break khi refactor |

**Triết lý RTL:** "The more your tests resemble the way your software is used, the more confidence they can give you."

```jsx
// RTL (đúng):
expect(screen.getByText('Welcome back!')).toBeInTheDocument();

// Enzyme (sai - test implementation):
expect(wrapper.state('user')).toBeTruthy();
```

---

### 102. Làm sao mock một API call trong Jest khi component gọi fetch/axios?

**Với `fetch` (Jest built-in mock):**
```jsx
global.fetch = jest.fn();

test('loads users', async () => {
  const mockUsers = [{ id: 1, name: 'Alice' }];
  fetch.mockResolvedValueOnce({
    ok: true,
    json: async () => mockUsers,
  });

  render(<UserList />);

  expect(await screen.findByText('Alice')).toBeInTheDocument();
  expect(fetch).toHaveBeenCalledWith('/api/users');
});
```

**Với `axios` (jest.mock):**
```jsx
import axios from 'axios';
jest.mock('axios');

test('loads users', async () => {
  const mockUsers = [{ id: 1, name: 'Alice' }];
  axios.get.mockResolvedValueOnce({ data: mockUsers });

  render(<UserList />);

  expect(await screen.findByText('Alice')).toBeInTheDocument();
  expect(axios.get).toHaveBeenCalledWith('/api/users');
});
```

**Với MSW (Mock Service Worker) — khuyến nghị:**
```jsx
// setup msw server
const server = setupServer(
  rest.get('/api/users', (req, res, ctx) =>
    res(ctx.json([{ id: 1, name: 'Alice' }]))
  )
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

test('loads users', async () => {
  render(<UserList />);
  expect(await screen.findByText('Alice')).toBeInTheDocument();
});
```

**MSW là khuyến nghị** — mock ở network level, không cần mock axios/fetch, code test sạch hơn.
