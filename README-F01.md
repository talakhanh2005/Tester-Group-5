# F01 · Đăng nhập SauceDemo

Bộ hồi quy có hai ca trong 20 ca hộp đen. Nhánh CI dùng cấu hình của PR #11, ghim saucelabs/sample-app-web tại ffc18c02fd8c676509f036844e6d51efe84a2b40. Chỉ dùng dữ liệu demo công khai.

| Ca | Yêu cầu | Kiểm tra |
|---|---|---|
| TC-F01-001 | FR-F01-01 | standard_user vào /inventory.html và thấy Products |
| TC-F01-002 | FR-F01-02 | locked_out_user ở trang gốc, thấy cảnh báo khóa và nút Login |

## Unit

Job unit chép tests/unit/f01-login.test.js vào src/course-unit trong bản nguồn ghim. Jest gọi hàm verifyCredentials gốc. Năm bộ dữ liệu lần lượt kiểm tra cặp đúng, sai mật khẩu, tên lạ, tài khoản khóa có cặp đúng và sai chữ hoa. Tài khoản bị khóa vẫn vượt qua kiểm tra cặp giá trị. Bước sau trong Login.jsx ngăn chuyển trang.

Lệnh chạy trên Bash từ thư mục gốc với Node 24 và thư mục .upstream mới.

~~~bash
git clone https://github.com/saucelabs/sample-app-web.git .upstream
git -C .upstream checkout --detach ffc18c02fd8c676509f036844e6d51efe84a2b40
mkdir -p .upstream/src/course-unit
cp tests/unit/f01-login.test.js .upstream/src/course-unit/
cp tests/jest.course.config.cjs .upstream/
(cd .upstream && HUSKY=0 npm ci && npm test -- --config=jest.course.config.cjs --runInBand --runTestsByPath src/course-unit/f01-login.test.js)
~~~

## UI

Dùng Python 3.12 trong môi trường riêng. Fixture page của pytest-playwright tạo context riêng và hỗ trợ tùy chọn ảnh, trace, video của CI.

~~~bash
python -m pip install -r tests/requirements-e2e.txt
python -m playwright install chromium
python -m pytest tests/e2e/test_f01_login.py -v --browser chromium --headed --slowmo 650 --screenshot=on --tracing=retain-on-failure --junitxml=f01.xml
~~~

Minh chứng Chrome đám mây trong evidence/F01 được thu trước khi tích hợp CI. Thời gian 935 ms và 412 ms tính từ lúc nhấn Login đến khi đọc kết quả trên giao diện. Báo cáo của từng lần chạy CI nằm ở mục Artifacts của GitHub Actions.
