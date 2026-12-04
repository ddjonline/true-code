import { test } from "node:test";
import assert from "node:assert/strict";
import { calc } from "./calc.mjs";

test("normal discount", () => {
  assert.equal(calc(1000, 10), 900);
});
