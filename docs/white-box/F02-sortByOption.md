# Kiểm thử hộp trắng hàm `sortByOption`

**Người phụ trách:** Nguyễn Hữu Thắng

**Chức năng:** F02, danh sách và sắp xếp sản phẩm

**Nguồn:** [Inventory.jsx tại commit ffc18c0](https://github.com/saucelabs/sample-app-web/blob/ffc18c02fd8c676509f036844e6d51efe84a2b40/src/pages/Inventory.jsx)

Hàm đọc trạng thái tài khoản và giá trị dropdown để chọn cách cập nhật danh sách. CFG chỉ tính các nhánh trong handler.

## CFG

```mermaid
flowchart TD
  N1["1. Vào hàm"] --> N2{"2. isProblemUser?"}
  N2 -->|Có| N11["11. Thoát"]
  N2 -->|Không| N3{"3. isErrorUser?"}
  N3 -->|Có| N4["4. Gửi báo cáo và alert"]
  N4 --> N11
  N3 -->|Không| N5["5. setActiveOption"]
  N5 --> N6{"6. switch theo option"}
  N6 -->|az| N7["7. sortAsc"]
  N6 -->|za| N8["8. sortDesc"]
  N6 -->|hilo| N9["9. sortHiLo"]
  N6 -->|lohi| N10["10. sortLoHi"]
  N6 -->|default| N11
  N7 --> N11
  N8 --> N11
  N9 --> N11
  N10 --> N11
```

Tại các nút 7–10, hàm gọi cách sắp xếp tương ứng rồi gọi `setInventoryList`. Các lệnh `return` và điểm kết thúc đi về cùng một nút thoát.

## Độ phức tạp chu trình

**V(G) = E − N + 2P = 16 − 11 + 2 = 7.** Hai điều kiện nhị phân đóng góp 2. `switch` có năm lối ra nên đóng góp 4. Cộng đường cơ sở được 7.

| Mã | Đường đi | Điều kiện | Kết quả dự kiến | Minh chứng |
|---|---|---|---|---|
| WB-F02-P1 | 1 → 2 → 3 → 5 → 6 → 7 → 11 | `standard_user`, đổi về `az` | Tên A đến Z | TC-F02-011 |
| WB-F02-P2 | 1 → 2 → 3 → 5 → 6 → 8 → 11 | `standard_user`, `za` | Tên Z đến A | TC-F02-007 |
| WB-F02-P3 | 1 → 2 → 3 → 5 → 6 → 9 → 11 | `standard_user`, `hilo` | Giá giảm dần | TC-F02-009 |
| WB-F02-P4 | 1 → 2 → 3 → 5 → 6 → 10 → 11 | `standard_user`, `lohi` | Giá tăng dần | TC-F02-008 |
| WB-F02-P5 | 1 → 2 → 3 → 5 → 6 → 11 | Giá trị ngoài bốn lựa chọn | Đã gọi `setActiveOption`, thoát trước `setInventoryList` | Phân tích mã |
| WB-F02-P6 | 1 → 2 → 11 | `isProblemUser()` đúng | Thoát ngay | Phân tích mã |
| WB-F02-P7 | 1 → 2 → 3 → 4 → 11 | `isProblemUser()` sai, `isErrorUser()` đúng | Báo cáo, hiện alert rồi thoát | Phân tích mã |

Mỗi đường sau P1 đưa thêm ít nhất một cạnh mới. Bốn hành vi UI tương ứng được quan sát trong ca hộp đen. Ba đường còn lại được xác định từ mã nguồn. Coverage `Sorting.js` áp dụng cho các hàm sắp xếp, độc lập với coverage của handler này.
