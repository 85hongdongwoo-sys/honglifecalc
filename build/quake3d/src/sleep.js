// 잠 주기 물결 그림 — 쪽의 입력(md 방향, tt 시각, fa 잠드는 분, cl 주기 분)과 같은 식
import { lum, esc, col, palette } from './pal.js';
const K = ['awake', 'light', 'deep', 'cyc', 'n', 'bed', 'wake', 'dur', 'note'];
const X = {
  en: ['Awake', 'Light', 'Deep', 'Cycles', '{n} cycles', 'Go to bed at', 'Wake up at', '{h} h {m} min asleep', 'Simplified picture. A real cycle lasts roughly 70 to 120 minutes and differs from night to night.'],
  ko: ['깸', '얕은 잠', '깊은 잠', '주기 수', '{n}주기', '누울 시각', '일어날 시각', '잠 {h}시간 {m}분', '단순하게 그린 그림입니다. 실제 한 주기는 70~120분쯤이고 밤마다 다릅니다.'],
  ja: ['覚醒', '浅い', '深い', '周期の数', '{n}周期', '布団に入る時刻', '起きる時刻', '睡眠 {h}時間{m}分', '簡略化した図です。実際の1周期はおよそ70〜120分で、夜ごとに変わります。'],
  zh: ['清醒', '浅睡', '深睡', '周期数', '{n}个周期', '上床时间', '起床时间', '睡眠{h}小时{m}分', '这是简化图。实际一个周期约70至120分钟，每晚都不同。'],
  'zh-hant': ['清醒', '淺眠', '深眠', '週期數', '{n}個週期', '上床時間', '起床時間', '睡眠{h}小時{m}分', '這是簡化圖。實際一個週期約70至120分鐘，每晚都不同。'],
  ru: ['Бодрств.', 'Лёгкий', 'Глубокий', 'Сколько циклов', 'циклов: {n}', 'Ложиться в', 'Просыпаться в', 'сон {h} ч {m} мин', 'Упрощённая схема. Настоящий цикл длится примерно 70–120 минут и меняется от ночи к ночи.'],
  hi: ['जागे', 'हल्की', 'गहरी', 'कितने चक्र', '{n} चक्र', 'सोने का समय', 'जागने का समय', 'नींद {h} घंटे {m} मिनट', 'यह सरल चित्र है। असली चक्र लगभग 70 से 120 मिनट का होता है और हर रात बदलता है।'],
  ar: ['يقظة', 'خفيف', 'عميق', 'عدد الدورات', 'الدورات: {n}', 'وقت النوم', 'وقت الاستيقاظ', 'مدة النوم {h} س {m} د', 'رسم مبسّط. الدورة الحقيقية تستمر نحو 70 إلى 120 دقيقة وتختلف من ليلة إلى أخرى.'],
  de: ['Wach', 'Leicht', 'Tief', 'Schlafzyklen', '{n} Zyklen', 'Ins Bett um', 'Aufstehen um', '{h} Std. {m} Min. Schlaf', 'Vereinfachte Darstellung. Ein echter Zyklus dauert etwa 70 bis 120 Minuten und ist jede Nacht anders.'],
};
const A = [1, 0.95, 0.78, 0.6, 0.52, 0.48, 0.45, 0.45], LT = 0.3;
export const parse = (v) => { const m = /^\s*(\d{1,2})\s*[:.時]\s*(\d{1,2})\s*$/.exec(v.tt || ''), t = m ? +m[1] * 60 + +m[2] : NaN; return m && +m[1] < 24 && +m[2] < 60 && v.fa >= 0 && v.fa <= 120 && v.cl >= 60 && v.cl <= 120 ? { t, fa: v.fa, cl: v.cl, back: v.md === '0' } : null; };
export const plan = (d, n) => { const s = n * d.cl, bed = d.back ? d.t - s - d.fa : d.t; return { s, bed, wake: bed + d.fa + s }; };
export const depth = (d, x) => { if (x <= d.fa) return d.fa ? (LT * x) / d.fa : LT; const c = (x - d.fa) / d.cl, i = Math.floor(c), p = c - i; return LT + (A[Math.min(i, 7)] - LT) * Math.sin(Math.PI * p) ** 1.2; };
export function sleep(init, box, o) {
  const l = String(document.documentElement.lang || 'en').toLowerCase(), t = { ...o.t }; (X[/^zh-(hant|tw|hk)/.test(l) ? 'zh-hant' : l.slice(0, 2)] || X.en).forEach((s, i) => { t[K[i]] = s; });
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches, clock = (m) => { m = ((Math.round(m) % 1440) + 1440) % 1440; return String(Math.floor(m / 60)).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0'); }, dur = (m) => t.dur.replace('{h}', Math.floor(m / 60)).replace('{m}', Math.round(m % 60)), cy = (n) => t.n.replace('{n}', n);
  box.innerHTML = '<div class="mv-top"><p class="mv-big"></p><span class="mv-ctl"><button type="button" data-k aria-expanded="false">' + esc(t.color) + '</button><button type="button" data-p>' + esc(t.again) + '</button></span></div><div class="mv-ch" role="img"></div><div class="mv-bar"><div class="mv-pal" hidden></div><label class="mv-sl"><span>' + esc(t.cyc) + '</span><input type="range" min="3" max="7" value="5"><output></output></label><div class="mv-rd"></div><div>' + esc(t.note) + '</div></div>';
  const q = (s) => box.querySelector(s), hd = q('.mv-big'), rg = q('input[type=range]'), rd = q('.mv-rd'), el = q('.mv-ch'), ch = init(el); let d = null, u = 1, raf = 0;
  function draw(k) {
    u = k; const bg = col.b || '#000000', lt = lum(bg) > 140, mc = col.o || '#9a8cf0', ink = lt ? '#17161c' : '#ffffff', a = Math.abs(lum(bg) - lum(mc)) < 60 ? ink : mc; box.style.background = bg; box.style.color = ink; hd.style.setProperty('color', ink, 'important'); rg.disabled = !d;
    if (!d) { ch.clear(); hd.textContent = t.bad; rd.textContent = ''; return; }
    const n = +rg.value, P = plan(d, n), T = d.fa + P.s, now = T * k, D = []; rg.nextElementSibling.textContent = cy(n); rg.setAttribute('aria-valuetext', cy(n)); for (let x = 0; x < now; x += 3) D.push([x, -depth(d, x)]); D.push([now, -depth(d, now)]);
    const lab = { color: ink, fontSize: 12 }, w = el.clientWidth, step = w < 460 ? 120 : 60, st = []; for (let m = Math.ceil(P.bed / step) * step; m <= P.wake; m += step) st.push(m - P.bed); const pt = []; for (let c = 1; c <= n; c++) { const x = d.fa + c * d.cl; if (x <= now + 0.01) pt.push({ coord: [x, -LT], label: { show: c === n || (w > 620 && c > 2), formatter: clock(P.bed + x), position: c === n ? [-38, -24] : 'top', distance: 8, fontSize: c === n ? 15 : 12, color: ink } }); }
    ch.setOption({ animation: false, textStyle: { color: ink, fontFamily: 'inherit' }, grid: { left: 10, right: 26, top: 44, bottom: 10, containLabel: true }, xAxis: { type: 'value', min: 0, max: T, axisLine: { show: true, lineStyle: { color: ink } }, axisTick: { show: false, customValues: st }, splitLine: { show: false }, axisLabel: { ...lab, customValues: st, formatter: (v) => clock(P.bed + v), hideOverlap: true } }, yAxis: { type: 'value', min: -1.05, max: 0.02, axisLine: { show: false }, axisTick: { show: false }, splitLine: { show: false }, axisLabel: { ...lab, customValues: [-0.95, -LT, 0], formatter: (v) => (v > -0.05 ? t.awake : v > -0.5 ? t.light : t.deep) } },
      series: [{ type: 'line', data: D, symbol: 'none', smooth: 0.2, lineStyle: { width: 3, color: a }, areaStyle: { color: a, opacity: 0.3, origin: 'start' }, markPoint: { symbol: 'circle', symbolSize: 10, silent: true, itemStyle: { color: ink }, data: pt }, markLine: { symbol: 'none', silent: true, label: { show: false }, lineStyle: { color: lt ? '#c9c6d4' : '#45434f', type: 'solid', width: 1 }, data: [{ yAxis: -LT }, { yAxis: -0.95 }, { yAxis: 0 }] } }] }, true);
    hd.innerHTML = '<small style="color:inherit">' + esc((d.back ? t.bed : t.wake)) + '</small><bdi dir="ltr">' + clock(d.back ? P.bed : P.wake) + '</bdi>'; rd.innerHTML = '<span><b>' + esc(dur(P.s)) + '</b></span>' + [4, 5, 6].filter((x) => x !== n).map((x) => { const p = plan(d, x); return '<span>' + esc(cy(x)) + ' <b dir="ltr" style="unicode-bidi:isolate">' + clock(d.back ? p.bed : p.wake) + '</b></span>'; }).join(''); el.setAttribute('aria-label', hd.textContent + ', ' + rd.textContent);
  }
  const stop = () => cancelAnimationFrame(raf), play = () => { stop(); if (!d || still) { draw(1); return; } const t0 = performance.now(), f = (n) => { const k = Math.max(0, Math.min(1, (n - t0) / 4200)); draw(k); if (k < 1) raf = requestAnimationFrame(f); }; raf = requestAnimationFrame(f); };
  rg.addEventListener('input', () => { stop(); draw(1); }); q('[data-p]').addEventListener('click', play); palette(q('.mv-pal'), q('[data-k]'), t, '#9a8cf0', () => draw(u));
  const ro = new ResizeObserver(() => { ch.resize(); draw(u); }); ro.observe(el); d = parse(o.read()); draw(0); play(); let tm = 0;
  return { refresh() { clearTimeout(tm); tm = setTimeout(() => { const w = JSON.stringify(d); d = parse(o.read()); if (JSON.stringify(d) !== w) { stop(); draw(1); } }, 120); }, unmount() { stop(); clearTimeout(tm); ro.disconnect(); ch.dispose(); box.innerHTML = ''; } };
}
