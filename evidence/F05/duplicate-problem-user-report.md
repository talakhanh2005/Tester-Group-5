# Duplicate finding — problem_user overwrites First Name

- **TC/UT:** TC-F05-015, TC-F05-016, UT-F05-004
- **FR:** FR-F05-05
- **URL/source:** `https://www.saucedemo.com/checkout-step-one.html`; upstream commit `ffc18c02fd8c676509f036844e6d51efe84a2b40`
- **Environment:** Chromium, 19/12/2026
- **Precondition:** Login as `problem_user`; Backpack in cart; open Checkout: Your Information.
- **Data:** First Name `Tam`, Last Name `Tester`, ZIP `700000`.
- **Steps:** Enter First Name, then Last Name; inspect both fields; click Continue.
- **Expected:** First Name remains `Tam`, Last Name is `Tester`, and Continue opens Overview.
- **Actual:** Last Name input replaces First Name and remains blank; Continue reports `Last Name is required`.
- **Frequency:** 3/3 repeated field-entry attempts; verified in the manual browser session and against the pinned source handler.
- **Severity/Priority:** Medium / P2
- **Status:** Duplicate of the existing report in [issue #10](https://github.com/talakhanh2005/Tester-Group-5/issues/10), which points to issue #7; not counted as a separate F05 issue for Tâm.
- **Evidence:** `evidence/F05/duplicate-problem-user-name-fields.md` contains the manual run observations. Browser screenshot was viewed during the session but not saved as a repository image.
