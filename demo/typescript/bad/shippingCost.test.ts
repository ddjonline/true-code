import { calcCost } from "./shippingCost";

describe("calcCost", () => {
  it("returns a number", () => {
    expect(calcCost(1000, false)).toBe(500);
  });
});
