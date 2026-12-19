## [BUG-F04-001][Medium] Reset App State làm badge và danh sách giỏ không đồng bộ
- TC/FR: TC-F04-018 / FR-F04-08
- URL: https://www.saucedemo.com/cart.html
- Môi trường: Brave/Chromium, 19/12/2026 ICT; standard_user
- Tiền điều kiện: Giỏ có 6 sản phẩm hợp lệ, đang ở Your Cart.
- Dữ liệu: Backpack, Bike Light, Bolt T-Shirt, Fleece Jacket, Onesie, Red T-shirt
- Steps: 1. Đăng nhập standard_user và thêm đủ 6 sản phẩm. 2. Mở Cart. 3. Mở menu và nhấn Reset App State. 4. Đóng menu, đối chiếu badge và dòng hàng; reload.
- Expected: Giỏ trống ngay, không còn dòng; badge không hiển thị.
- Actual: Badge 0 nhưng còn 6 dòng, mỗi dòng QTY 1. Reload giỏ mới trống. Lượt thử 1 món cho biểu hiện khác: badge 1 và dòng vẫn hiện; không tính là tái hiện chính xác cùng lỗi.
- Severity/Priority: Medium/P2
- Tần suất: 1/2 lượt xác nhận đúng biểu hiện badge 0 + dòng tồn tại; 1 lượt có biểu hiện khác
- Evidence: [DOM log](./2026-12-19-browser-run.json)
- Trạng thái: Open (chưa tạo GitHub Issue, quyền ghi bị chặn)
- Lưu ý: Lỗi quan sát trên standard_user. Trạng thái Open, chưa có bản sửa. Minh chứng DOM trong hồ sơ Sheet; không tuyên bố lỗi đã sửa.

## [BUG-F04-002][Medium] problem_user không thêm được Fleece Jacket vào giỏ
- TC/FR: TC-F04-019 / FR-F04-02
- URL: https://www.saucedemo.com/inventory.html
- Môi trường: Brave/Chromium, 19/12/2026 ICT; problem_user
- Tiền điều kiện: problem_user; Products; giỏ có Backpack, badge 1.
- Dữ liệu: Fleece Jacket ID 5, giá $49.99
- Steps: 1. Kiểm tra badge 1 và Fleece Jacket Add to cart. 2. Nhấn Add to cart của Fleece Jacket. 3. Quan sát nút/badge. 4. Thử lần nữa.
- Expected: Badge tăng 1→2, nút Jacket thành Remove; Backpack giữ nguyên.
- Actual: Badge vẫn 1, Fleece Jacket vẫn Add to cart, Backpack vẫn Remove.
- Severity/Priority: Medium/P2
- Tần suất: 2/2 thao tác cùng trạng thái
- Evidence: [DOM log](./2026-12-19-browser-run.json)
- Trạng thái: Open (chưa tạo GitHub Issue, quyền ghi bị chặn)
- Lưu ý: Lỗi mô phỏng có chủ đích của tài khoản problem_user, ghi nhận so với hành vi nghiệp vụ chuẩn; không kết luận standard_user bị lỗi.

## [BUG-F04-003][Medium] problem_user bấm tên Backpack trong Cart nhưng mở Fleece Jacket
- TC/FR: TC-F04-020 / FR-F04-09
- URL: https://www.saucedemo.com/cart.html
- Môi trường: Brave/Chromium, 19/12/2026 ICT; problem_user
- Tiền điều kiện: problem_user; Cart có Backpack, badge 1.
- Dữ liệu: Backpack ID 4, $29.99
- Steps: 1. Mở Cart chứa Backpack. 2. Nhấn tên Backpack. 3. Kiểm tra tên, giá, URL. 4. Mở lại Cart và lặp lại.
- Expected: Chi tiết Backpack ID 4, $29.99; badge giữ 1.
- Actual: URL /inventory-item.html?id=5; Sauce Labs Fleece Jacket $49.99, badge 1.
- Severity/Priority: Medium/P2
- Tần suất: 2/2 lần
- Evidence: [DOM log](./2026-12-19-browser-run.json)
- Trạng thái: Open (chưa tạo GitHub Issue, quyền ghi bị chặn)
- Lưu ý: Lỗi mô phỏng có chủ đích của problem_user. Mã nguồn ghim ffc18c02, CartItem.jsx tăng linkId cho problem_user; không kết luận tài khoản chuẩn bị lỗi.