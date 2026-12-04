/**
 * Applies a percentage discount to a price.
 *
 * Prices are passed in minor currency units (e.g. cents) so money is never
 * represented as a floating-point value.
 *
 * @param {number} price       Non-negative price in minor units.
 * @param {number} percentOff  Discount percentage, from 0 to 100 inclusive.
 * @returns {{ original: number, discounted: number, savings: number }}
 * @throws {RangeError} If price is negative or percentOff is out of range.
 */
export function applyDiscount(price, percentOff) {
  if (!Number.isFinite(price) || price < 0) {
    throw new RangeError(`price must be a non-negative finite number, got ${price}`);
  }
  if (!Number.isFinite(percentOff) || percentOff < 0 || percentOff > 100) {
    throw new RangeError(`percentOff must be between 0 and 100, got ${percentOff}`);
  }

  const savings = (price * percentOff) / 100;
  return { original: price, discounted: price - savings, savings };
}
