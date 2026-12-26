// 카페인이 줄어드는 양, 연금 받는 나이별 누적액 — 쪽 계산기와 같은 식
export const decay = ({ mg, hl, sl }) => (![mg, hl, sl].every(Number.isFinite) || mg <= 0 || hl <= 0 || sl < 0 || hl > 200 || sl > 500 ? null : { mg, hl, sl, end: Math.max(12, Math.ceil(hl * 3), Math.ceil(sl * 1.5)), at: (h) => mg * 0.5 ** (h / hl) });
// p: { m: 기준 나이에 받는 한 달 금액, f: 나이 → 배수, c: 지금 고른 나이, lo, hi }
export const cross = (p, a, b) => { if (a === b) return NaN; if (a > b) [a, b] = [b, a]; const x = p.f(a), y = p.f(b); return y > x ? (b * y - a * x) / (y - x) : NaN; };
export const total = (p, s, t) => Math.max(0, t - s) * 12 * p.m * p.f(s);
const fra = (y) => (y < 1955 ? 66 : y < 1960 ? 66 + ((y - 1954) * 2) / 12 : 67);
export const RULE = {
  us(n) { const F = fra(n('birth')), c = n('claimY') + n('claimM') / 12; return { m: n('pia'), c, lo: 62, hi: 70, d: c < 66 ? 70 : 62, life: n('life'), f: (x) => { const k = Math.round((F - x) * 12); return k > 0 ? 1 - (Math.min(k, 36) * 5) / 900 - (Math.max(0, k - 36) * 5) / 1200 : 1 - (k * 2) / 300; } }; },
  ca(n) { const c = n('ca'); return { m: n('c65'), c, lo: 60, hi: 70, d: c < 66 ? 70 : 60, f: (x) => (x < 65 ? 1 - 0.072 * (65 - x) : 1 + 0.084 * (x - 65)) }; },
  jp(n) { const c = Math.min(75, Math.max(60, n('s'))); return { m: n('a') / 12, c, lo: 60, hi: 75, d: c === 65 ? 70 : 65, f: (x) => { const k = Math.round((x - 65) * 12); return k < 0 ? 1 + 0.004 * k : 1 + 0.007 * k; } }; },
  uk(n) { const b = n('dob'), y = Math.floor(n('y')), s = b < 1961 ? 66 : b < 1977 ? 67 : 68; return { m: y < 10 ? 0 : (((241.3 * Math.min(35, y)) / 35) * 52) / 12, c: s, lo: s, hi: s + 10, d: s + 2, f: (x) => 1 + (0.01 / 9) * 52 * (x - s) }; },
  de(n) { const Y = { 2026: [51944, 101400], 2027: [53452, 106200] }, y = (document.getElementById('y') || {}).value, [w, g] = Y[y] || Y[2026], s = n('ma'), k = s ? Math.max(0, Math.round(n('m'))) : 0, c = 67 + (s < 0 ? -k : k) / 12; return { m: ((Math.min(n('b'), g) / w) * n('j') + n('e')) * 42.52, c, lo: 63, hi: 70, d: c > 66 && c <= 67 ? 63 : 67, f: (x) => (x < 67 ? 1 - 0.036 * (67 - x) : 1 + 0.06 * (x - 67)) }; },
  gw() { const o = document.getElementById('penOut'), g = (q) => { const e = o && o.querySelector(q); return e ? e.textContent : ''; }, m = parseFloat(g('.big').replace(/[^\d]/g, '')), s = parseFloat((/(\d+)세/.exec(g('.bigsub')) || [])[1]), v = (i) => parseInt((document.getElementById(i) || {}).value, 10), lo = Math.min(s, Math.max(s - 5, v('ey') - v('by') || 0)); return { m, c: s, lo, hi: s, d: lo, f: (x) => 1 - 0.05 * (s - x) }; },
};
export const okP = (p) => (p && [p.m, p.c, p.lo, p.hi].every(Number.isFinite) && p.m > 0 && p.c >= p.lo && p.c <= p.hi ? p : null);
