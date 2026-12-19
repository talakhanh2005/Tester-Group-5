# F04 — Giỏ hàng
Phụ trách: Nguyễn Đỗ Thanh Phú. Nhánh dự kiến: test/f04-cart-phu. Ngày chạy: 19/12/2026 ICT.

## Phạm vi
20 ca hộp đen TC-F04-001–020 và 9 FR, 5 unit UT-F04-001–005, 2 ca hồi quy TC-F04-006/008 (nằm trong 20 ca hộp đen). Không thực thi thông tin checkout (F05), hoàn tất đơn (F06).
- Browser live: 17 Pass / 3 Fail; 9/9 FR có TC. Các ca có tiền điều kiện tiếp nối được ghi rõ trong Sheet.
- Lỗi 018: standard_user, reset làm UI không nhất quán. Lỗi 019 và 020 là hành vi lỗi mô phỏng problem_user; phân biệt với lỗi tài khoản chuẩn.
- Unit smoke: 5/5 Node test trên bản source thật đã trích đúng commit; mô phỏng localStorage, không giả lập ShoppingCart. Jest/jsdom và pytest chính thức chưa chạy do quyền GitHub và thiếu runner local.
- Hai luồng UI tương ứng đã quan sát đạt trực tiếp trong browser; điều này không phải kết quả chạy pytest.
- Không có bản sửa, PR, Issue hoặc CI run nếu chưa được xác nhận.

## Nguồn
https://github.com/saucelabs/sample-app-web/tree/ffc18c02fd8c676509f036844e6d51efe84a2b40
src/utils/shopping-cart.js; src/pages/Cart.jsx; src/components/CartItem.jsx; src/utils/InventoryData.js.
Hồ sơ: https://docs.google.com/spreadsheets/d/12WDB5N_z-A2byWznf-9L3TviHDZfrbLVNfeG0SREAts/edit

## Tái chạy
Tại thư mục repo nhóm:
```bash
git clone https://github.com/saucelabs/sample-app-web.git .upstream
git -C .upstream checkout ffc18c02fd8c676509f036844e6d51efe84a2b40
mkdir -p .upstream/src/course-unit
cp tests/unit/f04-cart.test.js .upstream/src/course-unit/
cp tests/jest.course.config.cjs .upstream/
(cd .upstream && HUSKY=0 npm ci && npm test -- --config=jest.course.config.cjs --runInBand --collectCoverageFrom=src/utils/shopping-cart.js)
python -m pip install -r tests/requirements-e2e.txt
python -m playwright install chromium
python -m pytest tests/e2e/test_f04_cart.py -v --browser chromium --screenshot=on --tracing=retain-on-failure
```
CI riêng F04 ở .github/workflows/f04-cart.yml, bảo toàn workflow nhóm. Khi tích hợp, thống nhất với Thắng xem gộp vào CI chung hay giữ riêng.

## Bàn giao
1. Tạo branch từ main, chép các file theo đúng đường dẫn (không ghi đè file nhóm nếu khác; đối chiếu config/deps trước).
2. Commit và push, mở PR đến main; yêu cầu thành viên review.
3. Tạo Issue từ evidence/F04/BUG-REPORTS.md, liên kết ID và link Actions vào Sheet (TestCase, BaoCaoLoi, TongKet).
4. Kiểm tra logs CI, không đánh dấu Pass khi chưa chạy. Không merge nếu chưa được review.

## Trình bày cá nhân (gợi ý 1–2 phút)
Slide: phạm vi + RTM 9/9; 20 TC và 17/3; lỗi reset, screenshot/DOM; phân biệt lỗi demo; 5 unit và 2 hồi quy. Demo: thêm Backpack/Bike Light, mở giỏ, xóa Bike Light, sau đó chạy script pytest khi runner sẵn sàng. Không ghi CI thành công khi chưa có kết quả.
