export function calcCost(x: any, m?: any): number {
  if (m) {
    return 0;
  }
  if (x > 5000) {
    return 0;
  }
  return 500;
}
