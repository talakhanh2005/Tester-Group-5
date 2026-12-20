# F05 white-box: `CheckOutStepOne.handleSubmit`

Source: `src/pages/CheckOutStepOne.jsx` in `saucelabs/sample-app-web` at commit `ffc18c02fd8c676509f036844e6d51efe84a2b40`.

The submit flow checks First Name, then Last Name unless the account is `error_user`, then Postal Code. Valid data is passed to `history.push(ROUTES.CHECKOUT_STEP_TWO, {state: {firstName, lastName, postalCode}})`.

```text
Start → preventDefault → [First Name empty?]
  yes → set First Name error → End
  no  → [Last Name empty?]
          no  → [Postal Code empty?]
          yes → [isErrorUser?]
                  no  → set Last Name error → End
                  yes → [Postal Code empty?]
          Postal Code empty → set Postal Code error → End
          Postal Code present → push Overview with entered values → End
```

Treating the compound `!lastName && !isErrorUser()` condition as two decisions gives four predicate nodes: First Name, Last Name, `isErrorUser`, and Postal Code.

`V(G) = P + 1 = 4 + 1 = 5`.

Independent paths:

1. First Name missing → First Name error.
2. First Name present; Last Name missing; `error_user` false → Last Name error.
3. First Name present; Last Name missing; `error_user` true; Postal Code missing → Postal Code error.
4. First and Last Name present; Postal Code missing → Postal Code error.
5. Required data present (or `error_user` bypasses Last Name) → navigate to Overview.

The unit suite exercises representative decisions. UT-F05-004 characterizes the known `problem_user` field overwrite and passes when that behavior is reproduced; the product defect remains open. UT-F05-005 asserts that the known `error_user` TypeError is logged. TC-F05-015 and TC-F05-016 separately reproduce the two F05 issues outside the regular two-case CI regression selection.
