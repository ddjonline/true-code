/**
 * Applies a percentage discount to a price.
 *
 * Prices are passed and returned in whole minor currency units (e.g. cents)
 * so money is never represented as a fractional value. Savings that land on
 * a fraction of a unit are rounded to the nearest whole unit, halves up.
 *
 * @param {number} price       Non-negative whole price in minor units.
 * @param {number} percentOff  Discount percentage, from 0 to 100 inclusive.
 * @returns {{ original: number, discounted: number, savings: number }}
 * @throws {RangeError} If price is not a non-negative integer or percentOff is out of range.
 */
export function applyDiscount(price, percentOff) {
  if (!Number.isInteger(price) || price < 0) {
    throw new RangeError(`price must be a non-negative integer in minor units, got ${price}`);
  }
  if (!Number.isFinite(percentOff) || percentOff < 0 || percentOff > 100) {
    throw new RangeError(`percentOff must be between 0 and 100, got ${percentOff}`);
  }

  const savings = Math.round((price * percentOff) / 100);
  return { original: price, discounted: price - savings, savings };
}
