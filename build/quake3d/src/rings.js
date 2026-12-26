// 물결 고리에 쓸 지진 고르기·크기 (three-globe ripples·globe.gl random-rings 예시를 본뜸)
export const RING_N = 12, RING_T = 3.2; // 한 번 퍼지는 시간(초), 큰 지진일수록 더 멀리(= 더 빨리) 퍼짐
export const ringMax = (m) => 0.06 + Math.max(0, m - 4.5) * 0.045; // 지구 반지름 1 기준 (M4.5 ≈ 3.4°, M7 ≈ 9.7°)
export function ringPick(list, now) {
  const day = list.filter((q) => now - q[4] <= 86400000).sort((a, b) => b[3] - a[3]);
  const out = day.slice(0, RING_N);
  if (out.length < RING_N) {
    for (const q of list.slice().sort((a, b) => b[3] - a[3])) { if (out.length >= RING_N) break; if (out.indexOf(q) < 0) out.push(q); }
  }
  return out;
}
