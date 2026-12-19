# Chạy kiểm thử F02 và F03

**Nhóm 5 · COMP1307 · Nguyễn Hữu Thắng**

- Môi trường UI mặc định là [SauceDemo](https://www.saucedemo.com/), ca dùng tài khoản demo chuẩn.
- Nguồn cho unit test là [saucelabs/sample-app-web tại commit ffc18c02](https://github.com/saucelabs/sample-app-web/tree/ffc18c02fd8c676509f036844e6d51efe84a2b40). Node 24 đáp ứng yêu cầu của nguồn. CI cài đúng cây npm theo lockfile của commit này.
- Đặt ba test UI ở `tests/e2e/` và các test Jest của nhóm ở `tests/unit/`. Workflow chép test Jest sang `src/course-unit/` của bản checkout nguồn, giữ nguyên các thư mục con.

## UI trên Windows PowerShell

Mở terminal tại thư mục gốc của repo nhóm. Dùng Python 3.12 và môi trường ảo riêng.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r tests\requirements-e2e.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe -m pytest tests/e2e -v --browser chromium --junitxml=artifacts/ui/junit.xml --output=artifacts/ui/runs --screenshot=on --tracing=retain-on-failure --video=retain-on-failure
```

Các mã cần có là `TC-F02-008`, `TC-F02-009` và `TC-F03-001`. Khi quay demo, thêm `--headed` và đổi thành `--video=on` để lưu video của cả ca đạt. Có thể chạy riêng một ca giá giảm dần bằng cách thêm `-k "TC-F02-009"`. Biến `SAUCE_BASE_URL` cho phép chọn bản chạy local có cùng bộ dữ liệu sáu sản phẩm.

## Unit trên Windows PowerShell

Chốt Jest với giảng viên trước khi dùng kết quả làm số liệu nộp. Các lệnh dưới đây chạy từ repo nhóm, dùng một bản sao nguồn trong thư mục tạm mới.

```powershell
$sauceCourseSource = Join-Path ([System.IO.Path]::GetTempPath()) ("sample-app-web-" + [guid]::NewGuid().ToString("N"))
$sauceCourseSha = "ffc18c02fd8c676509f036844e6d51efe84a2b40"
$sauceUnitReport = Join-Path (Get-Location).Path 'artifacts\unit'
git clone https://github.com/saucelabs/sample-app-web.git $sauceCourseSource
git -C $sauceCourseSource checkout --detach $sauceCourseSha
git -C $sauceCourseSource rev-parse HEAD
New-Item -ItemType Directory -Path "$sauceCourseSource\src\course-unit",$sauceUnitReport -Force | Out-Null
Copy-Item -Path 'tests\unit\*' -Destination "$sauceCourseSource\src\course-unit" -Recurse
Copy-Item -LiteralPath 'tests\jest.course.config.cjs' -Destination $sauceCourseSource
Push-Location -LiteralPath $sauceCourseSource
$env:HUSKY = '0'
npm ci
npm test -- --config=jest.course.config.cjs --runInBand --json --outputFile="$sauceUnitReport\jest.json" --coverageDirectory="$sauceUnitReport\coverage"
Pop-Location
```

Báo cáo coverage của runner là coverage trên các module đã nạp bởi bộ test của nhóm. Phần hộp trắng của F02 nằm ở [CFG của sortByOption](white-box/F02-sortByOption.md). Một lần chạy độc lập bằng `node:test` với chính năm test này và hàm gốc của `Sorting.js` đã đạt 5/5. Xem [log unit](../evidence/F02-F03/2026-12-19-unit-node-test.tap).

## Kiểm tra CI khi lên GitHub

Workflow `.github/workflows/ci.yml` chạy khi push, mở PR hoặc bấm Run workflow. Hai job tải riêng `unit-reports` và `ui-reports`. Khi chạy toàn bộ test của nhóm, xác nhận mục đích, mã ca và số lượng trong từng log. Nếu một job fail, mở log và file đính kèm để phân biệt kết quả sai với lỗi cài đặt hoặc kết nối.

Ghi link PR, commit SHA và link chạy Actions trong hồ sơ. Trước khi mở PR, đối chiếu file thay đổi trên branch và thêm mục hướng dẫn này vào README của nhóm. Giữ `artifacts/` và môi trường ảo ở máy hoặc trong Artifacts của Actions.

Nguồn tham khảo: [Playwright Python CI](https://playwright.dev/python/docs/ci), [tham số pytest-playwright](https://playwright.dev/python/docs/test-runners), [GitHub Actions artifacts](https://docs.github.com/en/actions/tutorials/store-and-share-data).

