import { test } from "node:test";
import assert from "node:assert/strict";
import { applyDiscount } from "./applyDiscount.mjs";

test("applies a ten percent discount", () => {
  assert.deepEqual(applyDiscount(1000, 10), {
    original: 1000,
    discounted: 900,
    savings: 100,
  });
});

test("zero percent leaves the price unchanged", () => {
  assert.deepEqual(applyDiscount(250, 0), {
    original: 250,
    discounted: 250,
    savings: 0,
  });
});

test("rejects invalid input", () => {
  assert.throws(() => applyDiscount(-1, 10), RangeError);
  assert.throws(() => applyDiscount(1000, 150), RangeError);
});
