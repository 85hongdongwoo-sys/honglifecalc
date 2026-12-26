// 쪽 계산기와 같은 식. 해마다 값 목록을 돌려준다. at = 칸마다 몇 년인지(2.5년이면 0,1,2,2.5)
const ok = (...a) => a.every(Number.isFinite), end = (N, yrs) => [...Array(Math.ceil(N / 12)).keys(), yrs];
export function grow({ p, m, rate, yrs, tax = 0 }) {
  const N = Math.floor(yrs * 12 + 1e-9); if (!ok(p, m, rate, yrs, tax) || p < 0 || m < 0 || p + m <= 0 || rate <= -100 || rate > 1000 || N < 1 || N > 2400) return null;
  const r = rate / 1200, put = [p], up = [0]; let b = p;
  for (let i = 1; i <= N; i++) { b = b * (1 + r) + m; if (i % 12 === 0 || i === N) { const k = p + m * (i === N ? yrs * 12 : i); put.push(k); up.push((b - k) * (1 - tax / 100)); } }
  return { n: put.length - 1, at: end(N, yrs), put, up };
}
export function loan({ amt, rate, yrs, type }) {
  const M = yrs * 12, N = Math.ceil(M - 1e-9); if (!ok(amt, rate, yrs) || amt <= 0 || rate < 0 || rate > 1000 || N < 1 || N > 1200) return null;
  const r = rate / 1200, eq = type === 'prin', flat = type === 'flat', pay = flat ? amt / M + amt * r : r ? (amt * r) / (1 - (1 + r) ** -M) : amt / M, tot = eq ? (amt * r * (M + 1)) / 2 : pay * M - amt, prin = [0], int = [0], left = [amt], sum = [0]; let b = amt, a = 0, c = 0, s = 0;
  for (let i = 1; i <= N; i++) { const z = i === N, t = z ? Math.max(0, tot - s - c) : flat ? amt * r : b * r, k = z ? b : Math.min(b, eq ? amt / M : pay - t); a += k; c += t; b = z ? 0 : b - k; if (i % 12 === 0 || z) { s += c; prin.push(a); int.push(c); left.push(b); sum.push(s); a = c = 0; } }
  return { n: prin.length - 1, at: end(N, yrs), pay: eq ? amt / M + amt * r : pay, last: eq ? (amt / M) * (1 + r) : 0, prin, int, left, sum };
}
