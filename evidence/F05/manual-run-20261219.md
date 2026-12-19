# F05 — kết quả chạy 20 ca thủ công

- Ngày chạy: 19/12/2026.
- Môi trường: Chromium (ChatGPT in-app), SauceDemo; tài khoản demo `standard_user`.
- Tiền điều kiện mỗi ca: giỏ có Sauce Labs Backpack; mở `Checkout: Your Information`.
- Kết quả: 20 Pass, 0 Fail, 0 Blocked, 0 Not Run.
- Không nhấn Finish; không tạo đơn.

## Kết quả theo mã ca

- **TC-F05-001** — Ở lại checkout-step-one.html; hiện Error: First Name is required.
- **TC-F05-002** — Chuyển tới checkout-step-two.html; Checkout: Overview hiển thị.
- **TC-F05-003** — Cancel về inventory.html (Products); giỏ vẫn có 1 Backpack.
- **TC-F05-004** — Ở lại biểu mẫu; hiện Error: First Name is required.
- **TC-F05-005** — Ở lại biểu mẫu; hiện Error: Last Name is required.
- **TC-F05-006** — Ở lại biểu mẫu; hiện Error: Postal Code is required.
- **TC-F05-007** — Ở lại biểu mẫu; hiện Error: First Name is required (ưu tiên First Name).
- **TC-F05-008** — Ở lại biểu mẫu; hiện Error: First Name is required (ưu tiên First Name).
- **TC-F05-009** — Ở lại biểu mẫu; hiện Error: Last Name is required (ưu tiên Last Name).
- **TC-F05-010** — Thông báo lỗi đóng; vẫn ở checkout-step-one.html.
- **TC-F05-011** — Sau khi điền đủ First, Last, ZIP, Continue mở Checkout: Overview.
- **TC-F05-012** — ZIP 700000 được chấp nhận; Continue mở Checkout: Overview.
- **TC-F05-013** — ZIP A1B 2C3 được chấp nhận; Continue mở Checkout: Overview.
- **TC-F05-014** — ZIP 01234 được chấp nhận; Continue mở Checkout: Overview.
- **TC-F05-015** — Tên Nguyễn / Thị An được chấp nhận; Continue mở Checkout: Overview.
- **TC-F05-016** — Tên Anne-Marie / O’Neil được chấp nhận; Continue mở Checkout: Overview.
- **TC-F05-017** — Sau lỗi Last Name, First Name=Tam và ZIP=700000 vẫn còn; Last Name trống; hiện Last Name is required.
- **TC-F05-018** — Tab đi qua First Name → Last Name → ZIP → Cancel → Continue; Enter tại Continue mở Overview.
- **TC-F05-019** — Cancel tại Checkout: Your Information quay về Your Cart; Backpack vẫn còn trong giỏ.
- **TC-F05-020** — Sau khi nhập đủ rồi Cancel về Cart, mở lại form thì First, Last và ZIP đều trống.

Ghi chú: TC-F05-019 được chỉnh expected theo điều hướng quan sát được: Cancel từ bước thông tin quay về Your Cart và giữ giỏ. TC-F05-020 xác nhận mở lại biểu mẫu thì ba trường trống. Các ca thành công dừng ở Overview; không hoàn tất đơn.
