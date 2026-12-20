// Jest runs this file inside the pinned SauceDemo source checkout.
import React from "react";
import { fireEvent, render, screen } from "@testing-library/react";
jest.mock("../utils/withRouter", () => ({
  withRouter: (Component) => {
    Component.WrappedComponent = Component;
    return Component;
  },
}));
import * as Credentials from "../utils/Credentials";
import { ROUTES } from "../utils/Constants";
import CheckOutStepOne from "../pages/CheckOutStepOne";

afterEach(() => jest.restoreAllMocks());

function renderCheckout() {
  const history = { push: jest.fn() };
  const view = render(
    <CheckOutStepOne.WrappedComponent history={history} />,
  );
  return { ...view, history };
}

function fill(input, value) {
  fireEvent.change(input, { target: { value } });
}

test("UT-F05-001 standard user submits three distinct fields", () => {
  jest.spyOn(Credentials, "isProblemUser").mockReturnValue(false);
  jest.spyOn(Credentials, "isErrorUser").mockReturnValue(false);
  const { history } = renderCheckout();
  fill(screen.getByPlaceholderText("First Name"), "Tam");
  fill(screen.getByPlaceholderText("Last Name"), "Tester");
  fill(screen.getByPlaceholderText("Zip/Postal Code"), "700000");
  fireEvent.click(screen.getByTestId("continue"));

  expect(history.push).toHaveBeenCalledWith(ROUTES.CHECKOUT_STEP_TWO, {
    state: { firstName: "Tam", lastName: "Tester", postalCode: "700000" },
  });
});

test("UT-F05-002 missing First Name reports the first required field", () => {
  jest.spyOn(Credentials, "isProblemUser").mockReturnValue(false);
  jest.spyOn(Credentials, "isErrorUser").mockReturnValue(false);
  const { history } = renderCheckout();
  fill(screen.getByPlaceholderText("Last Name"), "Tester");
  fill(screen.getByPlaceholderText("Zip/Postal Code"), "700000");
  fireEvent.click(screen.getByTestId("continue"));

  expect(screen.getByRole("alert")).toHaveTextContent("First Name is required");
  expect(history.push).not.toHaveBeenCalled();
});

test("UT-F05-003 missing Postal Code is rejected", () => {
  jest.spyOn(Credentials, "isProblemUser").mockReturnValue(false);
  jest.spyOn(Credentials, "isErrorUser").mockReturnValue(false);
  const { history } = renderCheckout();
  fill(screen.getByPlaceholderText("First Name"), "Tam");
  fill(screen.getByPlaceholderText("Last Name"), "Tester");
  fireEvent.click(screen.getByTestId("continue"));

  expect(screen.getByRole("alert")).toHaveTextContent("Postal Code is required");
  expect(history.push).not.toHaveBeenCalled();
});

test("UT-F05-004 problem_user defect characterization: Last Name overwrites First Name", () => {
  jest.spyOn(Credentials, "isProblemUser").mockReturnValue(true);
  jest.spyOn(Credentials, "isErrorUser").mockReturnValue(false);
  renderCheckout();
  const firstName = screen.getByPlaceholderText("First Name");
  const lastName = screen.getByPlaceholderText("Last Name");
  fill(firstName, "Tam");
  fill(lastName, "Tester");

  // Record the known upstream defect as observed behavior. A passing
  // characterization test does not mean the product requirement is met.
  expect(firstName).toHaveValue("Tester");
  expect(lastName).toHaveValue("");
});

test("UT-F05-005 error_user reproduces the Last Name TypeError", () => {
  jest.spyOn(Credentials, "isProblemUser").mockReturnValue(false);
  jest.spyOn(Credentials, "isErrorUser").mockReturnValue(true);
  renderCheckout();
  const lastName = screen.getByPlaceholderText("Last Name");
  const runtimeErrors = [];
  const captureRuntimeError = (event) => {
    runtimeErrors.push(event.error);
    event.preventDefault();
  };
  window.addEventListener("error", captureRuntimeError);

  try {
    fill(lastName, "Tester");
  } finally {
    window.removeEventListener("error", captureRuntimeError);
  }

  expect(lastName).not.toHaveValue("Tester");
  expect(runtimeErrors.some((error) =>
    error instanceof TypeError && /Cannot read properties of undefined/.test(error.message),
  )).toBe(true);
});
