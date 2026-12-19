# F06 — Xem lại và hoàn tất đơn

Người thực hiện: Hà Thái Khánh. Môi trường chạy: SauceDemo tại `https://www.saucedemo.com/`, Chromium headless trên macOS, ngày 19/12/2026 (UTC+7). Mã nguồn để đối chiếu unit test là [`saucelabs/sample-app-web` commit `ffc18c02fd8c676509f036844e6d51efe84a2b40`](https://github.com/saucelabs/sample-app-web/tree/ffc18c02fd8c676509f036844e6d51efe84a2b40).

## Phạm vi và căn cứ

Các yêu cầu F06 trong RTM được suy ra từ `src/pages/CheckOutStepTwo.jsx`, `src/pages/Finish.jsx`, `src/utils/orderCalculations.js` và `src/pdf/OrderReceipt.jsx` của commit trên. Giá sản phẩm lấy từ `InventoryData.js`; thuế trong mã nguồn là 8%. Hai kịch bản dùng `problem_user` kiểm tra tính đúng của đơn mua so với giá niêm yết và giỏ sau khi hoàn tất. Đây là tài khoản demo có lỗi được cài có chủ ý; issue ghi nhận lỗi chức năng quan sát được của ứng dụng thử nghiệm, không đề nghị sửa website của Sauce Labs.

Mỗi ca giao diện bắt đầu bằng trình duyệt mới, tài khoản `standard_user` (trừ `TC-F06-018/019` dùng `problem_user`), mật khẩu demo `secret_sauce`, giỏ trống, và tạo đơn với Backpack (ID 4). Các ca 002, 004, 006, 020 thêm Bike Light (ID 0). `problem_user` không thể đi qua F05 vì handler Last Name của tài khoản đó ghi vào First Name; để kiểm tra độc lập F06, script vào trực tiếp `/checkout-step-two.html` sau khi đăng nhập và thêm hàng. Không tính lỗi F05 vào kết quả F06.

Kết quả 20 ca được lưu trong [nhật ký chạy](../evidence/F06/2026-12-19-manual-run.json): **18 Pass, 2 Fail**. Các ca Fail là 018 (giá Backpack $29.99 bị tính $59.98; thuế $4.80; tổng $64.78) và 019 (giỏ vẫn còn 1 sản phẩm sau Finish và Back Home). Ảnh lỗi nằm dưới `evidence/F06/TC-F06-018/` và `evidence/F06/TC-F06-019/`.

## Unit test

Năm ca Jest ở `tests/unit/f06-checkout.test.js` chạy trên module thật trong checkout nguồn đã ghim, không dùng hàm nghiệp vụ giả. Kết quả cục bộ: **3 Pass, 2 Fail**. `UT-F06-004` xác nhận lỗi nhân đôi giá; `UT-F06-005` xác nhận nhánh `clearCart()` không gọi `ShoppingCart.resetCart()` cho `problem_user`. [Ảnh kết quả Jest](../evidence/F06/unit-failures-20261219.png) và [báo cáo JSON](../evidence/F06/unit-jest.json) lưu actual. Coverage của lần chạy này do Jest thu thập; không coi đó là coverage toàn ứng dụng.

```bash
git clone https://github.com/saucelabs/sample-app-web.git /tmp/sample-app-web-f06
git -C /tmp/sample-app-web-f06 checkout ffc18c02fd8c676509f036844e6d51efe84a2b40
mkdir -p /tmp/sample-app-web-f06/src/course-unit
cp tests/unit/*.test.js /tmp/sample-app-web-f06/src/course-unit/
cp tests/jest.course.config.cjs /tmp/sample-app-web-f06/
cd /tmp/sample-app-web-f06
HUSKY=0 npm ci
npm test -- --config=jest.course.config.cjs --runInBand --coverageDirectory=coverage-f06
```

## Hồi quy giao diện và CI

Hai ca trong `tests/e2e/test_f06.py` chạy bằng Python, pytest và Playwright. Lệnh chạy từ gốc repo nhóm:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r tests/requirements-e2e.txt
.venv/bin/python -m playwright install chromium
.venv/bin/python -m pytest tests/e2e/test_f06.py -v --browser chromium --screenshot=on --tracing=retain-on-failure
```

Lần chạy cục bộ: `TC-F06-001` Pass, `TC-F06-018` Fail đúng lỗi giá. Workflow `.github/workflows/ci.yml` có hai job unit và UI, lưu báo cáo/trace dưới Actions kể cả khi test fail. CI đỏ do hai lỗi đã xác nhận là kết quả dự kiến cho đến khi mã ứng dụng được sửa.

Lần [Actions trên nhánh F06](https://github.com/talakhanh2005/Tester-Group-5/actions/runs/50466823254) xác nhận cùng kết quả: unit 3 Pass/2 Fail và UI 1 Pass/1 Fail; cả hai job tải báo cáo. Lỗi được ghi tại [BUG-F06-001](https://github.com/talakhanh2005/Tester-Group-5/issues/13) và [BUG-F06-002](https://github.com/talakhanh2005/Tester-Group-5/issues/12). [Pull request #14](https://github.com/talakhanh2005/Tester-Group-5/pull/14) đang chờ đồng đội review.
