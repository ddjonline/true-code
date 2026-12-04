export function calc(p, d) {
  if (p <= 0) {
    return 0;
  }
  return p - (p * d) / 100;
}
