# F01 · Kiểm thử đăng nhập SauceDemo

Ngày 19/12/2026 · Chrome · 20 ca, 18 đạt, 2 không đạt sau khi bổ sung kiểm tra giao diện. Hai ca hồi quy 001 và 002 thuộc 20 ca này.

## TC-F01-004 · FR-F01-03 · BUG-F01-001

Để trống tên và nhập mật khẩu mẫu, nhấn Login, sau đó nhập abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ vào Username rồi nhấn Home. Biểu tượng lỗi che ký tự ở bên phải ô nhập, tái hiện 3/3 lần. Các ảnh [lần 1](overlap-1.jpg), [lần 2](overlap-2.jpg), [lần 3](overlap-3.jpg) ghi nhận phần sửa tên. Cảnh báo thiếu tên ban đầu đúng.

## TC-F01-019 · FR-F01-07 · BUG-F01-002

Gửi bằng Enter với tài khoản chuẩn thành công. Khi mở lại biểu mẫu trống và nhấn Tab từ Password tới Login, nút không có dấu hiệu nhận tiêu điểm. Tái hiện 3/3 lần. Đối chiếu [WCAG 2.2, 2.4.7](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html).

| Lượt | Trước Tab | Sau Tab | Trạng thái trước | Trạng thái sau |
|---|---|---|---|---|
| 1 | [Ảnh](focus-before-1.jpg) | [Ảnh](focus-after-1.jpg) | [Password](focus-before-1.txt) | [Login](focus-after-1.txt) |
| 2 | [Ảnh](focus-before-2.jpg) | [Ảnh](focus-after-2.jpg) | [Password](focus-before-2.txt) | [Login](focus-after-2.txt) |
| 3 | [Ảnh](focus-before-3.jpg) | [Ảnh](focus-after-3.jpg) | [Password](focus-before-3.txt) | [Login](focus-after-3.txt) |

Các ảnh initial ghi lại phép thử chức năng trước khi bổ sung kiểm tra giao diện. Ảnh missing ghi lại quan sát phụ của ca 006. Ảnh auto1, auto2 và JSON đi kèm là kết quả Chrome đám mây trước khi chạy CI.
