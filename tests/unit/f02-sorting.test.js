// Place this file under src/course-unit/ in the pinned SauceDemo checkout.
import assert from "node:assert/strict";
import { sortAsc, sortDesc, sortLoHi, sortHiLo } from "../utils/Sorting.js";

function sampleProducts() {
  return [
    { id: 7, name: "Zebra", price: "10.00" },
    { id: 4, name: "Apple", price: "2.00" },
    { id: 9, name: "Lemon", price: "2.00" },
  ];
}

test("UT-F02-001 sorts names from A to Z", () => {
  const result = sortAsc(sampleProducts(), "name");
  assert.deepEqual(result.map((product) => product.name), ["Apple", "Lemon", "Zebra"]);
});

test("UT-F02-002 sorts names from Z to A", () => {
  const result = sortDesc(sampleProducts(), "name");
  assert.deepEqual(result.map((product) => product.name), ["Zebra", "Lemon", "Apple"]);
});

test("UT-F02-003 sorts numeric price strings from low to high", () => {
  const result = sortLoHi(sampleProducts(), "price");
  assert.deepEqual(result.map((product) => Number(product.price)), [2, 2, 10]);
  assert.deepEqual(result.map((product) => product.id).sort((a, b) => a - b), [4, 7, 9]);
});

test("UT-F02-004 sorts numeric price strings from high to low", () => {
  const result = sortHiLo(sampleProducts(), "price");
  assert.deepEqual(result.map((product) => Number(product.price)), [10, 2, 2]);
  assert.deepEqual(result.map((product) => product.id).sort((a, b) => a - b), [4, 7, 9]);
});

test("UT-F02-005 returns a new array and preserves the original order", () => {
  const original = sampleProducts();
  const before = original.map((product) => ({ ...product }));
  const result = sortAsc(original, "name");
  assert.notStrictEqual(result, original);
  assert.deepEqual(original, before);
  assert.deepEqual(result.map((product) => product.id), [4, 9, 7]);
});
