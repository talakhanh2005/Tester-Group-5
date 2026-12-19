// F04 -- tests against pinned SauceDemo source (src/utils/shopping-cart.js).
import { ShoppingCart } from "../utils/shopping-cart";

beforeEach(() => {
  window.localStorage.clear();
  ShoppingCart.LISTENERS = [];
});
afterEach(() => {
  window.localStorage.clear();
  ShoppingCart.LISTENERS = [];
});

test("UT-F04-001 empty cart has no items", () => {
  expect(ShoppingCart.getCartContents()).toEqual([]);
  expect(ShoppingCart.isItemInCart(4)).toBe(false);
});
test("UT-F04-002 adding an item stores its id and notifies listener", () => {
  const listener = { forceUpdate: jest.fn() };
  ShoppingCart.registerCartListener(listener);
  ShoppingCart.addItem(4);
  expect(ShoppingCart.getCartContents()).toEqual([4]);
  expect(ShoppingCart.isItemInCart(4)).toBe(true);
  expect(JSON.parse(window.localStorage.getItem("cart-contents"))).toEqual([4]);
  expect(listener.forceUpdate).toHaveBeenCalledTimes(1);
});
test("UT-F04-003 duplicate add is idempotent", () => {
  ShoppingCart.addItem(4);
  ShoppingCart.addItem(4);
  expect(ShoppingCart.getCartContents()).toEqual([4]);
});
test("UT-F04-004 remove only requested id; absent removal does not change cart", () => {
  ShoppingCart.addItem(4);
  ShoppingCart.addItem(0);
  ShoppingCart.removeItem(4);
  expect(ShoppingCart.getCartContents()).toEqual([0]);
  ShoppingCart.removeItem(4);
  expect(ShoppingCart.getCartContents()).toEqual([0]);
  expect(ShoppingCart.isItemInCart(4)).toBe(false);
});
test("UT-F04-005 reset removes storage and notifies listener", () => {
  ShoppingCart.setCartContents([4, 0]);
  const listener = { forceUpdate: jest.fn() };
  ShoppingCart.registerCartListener(listener);
  ShoppingCart.resetCart();
  expect(window.localStorage.getItem("cart-contents")).toBeNull();
  expect(ShoppingCart.getCartContents()).toEqual([]);
  expect(listener.forceUpdate).toHaveBeenCalledTimes(1);
});
