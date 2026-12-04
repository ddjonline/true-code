import { shippingCost } from "./shippingCost";

describe("shippingCost", () => {
  it("waives shipping for members", () => {
    expect(shippingCost(1000, true)).toBe(0);
  });

  it("charges a flat fee below the free-shipping threshold", () => {
    expect(shippingCost(1000, false)).toBe(500);
  });

  it("waives shipping at or above the threshold", () => {
    expect(shippingCost(5000, false)).toBe(0);
  });

  it("rejects a negative subtotal", () => {
    expect(() => shippingCost(-1, false)).toThrow(RangeError);
  });
});
