// CI copies this file to src/course-unit/ in the pinned SauceDemo checkout.
import { verifyCredentials } from "../utils/Credentials";

describe("F01 - verifyCredentials", () => {
  test.each([
    ["UT-F01-01", "standard_user", "secret_sauce", true],
    ["UT-F01-02", "standard_user", "wrong", false],
    ["UT-F01-03", "unknown", "secret_sauce", false],
    // The login page applies the lock after checking the credential pair.
    ["UT-F01-04", "locked_out_user", "secret_sauce", true],
    ["UT-F01-05", "Standard_user", "secret_sauce", false],
  ])("%s | %s", (_id, username, password, expected) => {
    expect(verifyCredentials(username, password)).toBe(expected);
  });
});
