# Ghi nhận trùng — problem_user làm mất Last Name

- Môi trường: SauceDemo, Chromium (ChatGPT in-app), 19/12/2026.
- Tiền điều kiện: đăng nhập `problem_user`; có Sauce Labs Backpack trong giỏ; mở `Checkout: Your Information`.
- Dữ liệu: First Name `Tam`, Last Name `Tester`, ZIP `700000`.
- Mong đợi: mỗi giá trị nằm trong đúng trường; Continue mở Checkout: Overview.
- Thực tế: nhập Last Name làm First Name bị thay đổi; Last Name vẫn trống. Continue ở lại form và báo `Last Name is required`.
- Tần suất: tái hiện 3/3 lần khi điền từng trường bằng thao tác set value; kiểm tra nhập bàn phím cũng làm First Name bị đổi (còn lại ký tự `r`).
- Kết quả hồ sơ: TC-F05-015 và TC-F05-016 Fail cùng một nguyên nhân. Hiện tượng đã được báo ở [issue #10](https://github.com/talakhanh2005/Tester-Group-5/issues/10), dẫn về issue gốc #7; không tính là BUG-F05 riêng của Tâm.
- Không hoàn tất đơn. Ảnh giao diện đã được quan sát trong phiên nhưng chưa lưu thành tệp; ghi chú này là bản ghi bằng chứng.
