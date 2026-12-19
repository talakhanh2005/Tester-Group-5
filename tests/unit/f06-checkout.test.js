// Run inside src/course-unit of saucelabs/sample-app-web at ffc18c02.
import { calculateOrderTotals } from "../utils/orderCalculations";
import { ShoppingCart } from "../utils/shopping-cart";
import * as Credentials from "../utils/Credentials";
import CheckOutStepTwo from "../pages/CheckOutStepTwo";
import React from "react";
import { fireEvent, render } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";

jest.mock("../utils/shopping-cart");

afterEach(() => jest.restoreAllMocks());

test("UT-F06-001 empty cart has zero subtotal, tax and total", () => {
  expect(calculateOrderTotals([])).toEqual({
    orderTotal: 0, orderTax: "0.00", orderGrandTotal: "0.00",
  });
});

test("UT-F06-002 one backpack has 8% tax rounded to cents", () => {
  expect(calculateOrderTotals([4])).toEqual({
    orderTotal: 29.99, orderTax: "2.40", orderGrandTotal: "32.39",
  });
});

test("UT-F06-003 two different items add prices before tax", () => {
  expect(calculateOrderTotals([4, 0])).toEqual({
    orderTotal: 39.98, orderTax: "3.20", orderGrandTotal: "43.18",
  });
});

test("UT-F06-004 overview shows the listed price for problem_user", () => {
  jest.spyOn(Credentials, "isProblemUser").mockReturnValue(true);
  ShoppingCart.getCartContents.mockReturnValue([4]);
  const view = render(
    <MemoryRouter>
      <CheckOutStepTwo.WrappedComponent history={{ push: jest.fn() }} location={{ state: {} }} />
    </MemoryRouter>,
  );
  expect(view.getByTestId("subtotal-label")).toHaveTextContent("Item total: $29.99");
});

test("UT-F06-005 finishing a problem_user order clears the cart", () => {
  jest.spyOn(Credentials, "isProblemUser").mockReturnValue(true);
  jest.spyOn(Credentials, "isErrorUser").mockReturnValue(false);
  ShoppingCart.getCartContents.mockReturnValue([4]);
  ShoppingCart.resetCart.mockClear();
  const history = { push: jest.fn() };
  const view = render(
    <MemoryRouter>
      <CheckOutStepTwo.WrappedComponent history={history} location={{ state: {} }} />
    </MemoryRouter>,
  );
  fireEvent.click(view.getByTestId("finish"));
  expect(history.push).toHaveBeenCalledWith("/checkout-complete.html", expect.any(Object));
  expect(ShoppingCart.resetCart).toHaveBeenCalledTimes(1);
});
