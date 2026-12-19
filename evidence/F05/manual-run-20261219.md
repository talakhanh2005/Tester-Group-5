# F05 — Kết quả 20 testcase Checkout: Your Information

- Ngày chạy ghi nhận: 19/12/2026.
- Môi trường ghi trong hồ sơ: Chromium, SauceDemo; tài khoản demo `standard_user`.
- Tiền điều kiện: giỏ có Sauce Labs Backpack; mở Checkout: Your Information.
- Tổng hợp theo sheet TestCase: 18 Pass, 2 Fail (TC-F05-015 và TC-F05-016), 0 Blocked, 0 Not Run.
- Không nhấn Finish; không tạo đơn.
- Kết quả theo từng mã ca và URL được lưu trong `2026-12-19-manual-run.json`.

Hai ca Fail kiểm tra lỗi ánh xạ trường của `problem_user`: nhập Last Name ghi đè First Name và để Last Name trống. Hai ca cùng một nguyên nhân, trùng với issue #10 (issue gốc #7), nên không tính là bug riêng của Tâm; ghi chú ở `duplicate-problem-user-name-fields.md`.

Ghi chú minh chứng: repo hiện chưa có ảnh chụp cho F05. Không dùng ảnh khác testcase làm minh chứng; `screenshot` trong JSON là `null` cho tới khi ảnh thật được lưu.
