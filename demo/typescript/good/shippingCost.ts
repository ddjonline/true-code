const FREE_SHIPPING_THRESHOLD = 5000; // minor currency units (cents)
const FLAT_SHIPPING_FEE = 500; // minor currency units (cents)

/**
 * Returns the shipping cost for an order, in minor currency units.
 *
 * @param subtotal Order subtotal in minor units. Negative values are rejected.
 * @param isMember Whether the customer has free-shipping membership.
 * @throws RangeError if `subtotal` is negative or not a finite number.
 */
export function shippingCost(subtotal: number, isMember: boolean): number {
  if (!Number.isFinite(subtotal) || subtotal < 0) {
    throw new RangeError(`subtotal must be a non-negative finite number, got ${subtotal}`);
  }
  if (isMember) {
    return 0;
  }
  return subtotal >= FREE_SHIPPING_THRESHOLD ? 0 : FLAT_SHIPPING_FEE;
}
