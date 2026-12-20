# F05 — Nhập thông tin thanh toán (Tâm)

## Phạm vi

- Form `Checkout: Your Information`: First Name, Last Name, Zip/Postal Code.
- RTM: `FR-F05-01`–`FR-F05-08`; hộp đen: 20 ca `TC-F05-001`–`020`.
- Nguồn unit test: [`saucelabs/sample-app-web`](https://github.com/saucelabs/sample-app-web/tree/ffc18c02fd8c676509f036844e6d51efe84a2b40), commit `ffc18c02fd8c676509f036844e6d51efe84a2b40`.
- Tài khoản demo: `standard_user`, `problem_user`, `error_user`; mật khẩu demo `secret_sauce`.

## Chạy unit test

Repo CI chép `tests/unit/` vào `src/course-unit/` của đúng commit nguồn rồi chạy Jest. Để chạy thủ công trên Windows, dùng Node 24 và lệnh nhóm trong README-F02-F03 của Thắng, thay thư mục unit bằng bộ trong nhánh này.

```powershell
git clone https://github.com/saucelabs/sample-app-web.git $env:TEMP\sample-app-web-f05
git -C $env:TEMP\sample-app-web-f05 checkout ffc18c02fd8c676509f036844e6d51efe84a2b40
New-Item -ItemType Directory -Force "$env:TEMP\sample-app-web-f05\src\course-unit" | Out-Null
Copy-Item tests\unit\* "$env:TEMP\sample-app-web-f05\src\course-unit" -Recurse
Copy-Item tests\jest.course.config.cjs "$env:TEMP\sample-app-web-f05"
Push-Location "$env:TEMP\sample-app-web-f05"
$env:HUSKY='0'
npm ci
npm test -- --config=jest.course.config.cjs --runInBand
Pop-Location
```

`UT-F05-004` characterizes the observed `problem_user` defect: Last Name overwrites First Name. It passes when the known behavior is reproduced; this does not mean the product requirement is met. `UT-F05-005` asserts that the known runtime TypeError is emitted and that Last Name is not retained.

## Chạy hồi quy UI

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r tests\requirements-e2e.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe -m pytest tests/e2e/test_f05.py -v --browser chromium --junitxml=artifacts\ui\f05-junit.xml --output=artifacts\ui\f05-runs --screenshot=on --tracing=retain-on-failure --video=retain-on-failure
```

The regular CI UI regression run selects `TC-F05-001` and `TC-F05-002` (2/2). Three defect probes (`TC-F05-015`, `TC-F05-016`, and the `error_user` reproduction for `UT-F05-005`) remain in the test file as strict expected-failure checks but are excluded from the regular CI run; their issues and manual evidence remain tracked separately.

## Defects

- `BUG-F05-001`: Checkout accepts whitespace-only values for required fields; exploratory UI run reproduced 2/2. See `evidence/F05/BUG-F05-001.md` and GitHub issue #22.
- `BUG-F05-002`: error_user's Last Name handler reads `evt.totallyUndefined.value` and throws a TypeError; linked case: `UT-F05-005`. UI confirmation and tracking: GitHub issue #21.
- `TC-F05-015` records the `problem_user` overwrite, which duplicates existing issue #10 (original issue #7). It is retained as historical evidence and not counted as a separate issue for Tâm.

See [white-box analysis](white-box/F05-handleSubmit.md) for the real function's CFG and V(G).
