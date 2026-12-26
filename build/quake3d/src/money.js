// 투자·대출 움직이는 그림 (ECharts 가운데 막대·선만). money-btn.js 가 자리가 보일 때 불러온다
import { init, use } from 'echarts/core';
import { LineChart, BarChart } from 'echarts/charts';
import { GridComponent, LegendComponent, TooltipComponent } from 'echarts/components';
import { CanvasRenderer } from 'echarts/renderers';
import { grow, loan } from './money-math.js';
use([LineChart, BarChart, GridComponent, LegendComponent, TooltipComponent, CanvasRenderer]);
const OB = ['#7cc7f2', '#4fc9b4', '#9a8cf0', '#f08bb4', '#a8d86a', '#f2f2f5'], BB = ['#000000', '#ffffff'], okc = (x) => /^#[0-9a-f]{6}$/i.test(x || '');
const rgb = (h) => { const n = parseInt(h.slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255]; }, lum = (h) => { const [r, g, b] = rgb(h); return 0.299 * r + 0.587 * g + 0.114 * b; }, mix = (h, k) => 'rgb(' + rgb(h).map((x) => Math.round(x + ((k > 0 ? 255 : 0) - x) * Math.abs(k))).join(',') + ')';
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
let col = { o: '', b: '' }; try { const p = JSON.parse(localStorage.getItem('hl3dc') || '{}'); col = { o: okc(p.o) ? p.o : '', b: okc(p.b) ? p.b : '' }; } catch (e) {}

export function mount(kind, box, o) {
  const t = o.t, still = matchMedia('(prefers-reduced-motion: reduce)').matches, big = kind === 'grow', nf = new Intl.NumberFormat(o.loc, { maximumFractionDigits: 0 }), cf = new Intl.NumberFormat(o.loc, { notation: 'compact', maximumFractionDigits: 1 }), pf = new Intl.NumberFormat(o.loc, { maximumFractionDigits: 1 });
  const mon = (x) => o.cur[0] + nf.format(Math.round(x)) + o.cur[1], sm = (x) => (/^\s/.test(o.cur[1]) || !o.cur[1] ? o.cur[0].trim() : '') + cf.format(x), yr = (k, n) => (n === 1 && t[k + '1'] ? t[k + '1'] : t[k].replace('{n}', pf.format(n)));
  box.innerHTML = '<div class="mv-top"><p class="mv-big"></p><span class="mv-ctl"><button type="button" data-k aria-expanded="false">' + esc(t.color) + '</button><button type="button" data-p>' + esc(t.again) + '</button></span></div><div class="mv-ch" role="img"></div><div class="mv-bar"><div class="mv-pal" hidden></div><label class="mv-sl"><span>' + esc(t.year) + '</span><input type="range" min="0" step="1"><output></output></label><div class="mv-rd"></div></div>';
  const q = (s) => box.querySelector(s), hd = q('.mv-big'), rg = q('input[type=range]'), ot = q('output'), rd = q('.mv-rd'), el = q('.mv-ch'), ch = init(el); let d = null, at = 0, raf = 0;
  const look = () => { const bg = col.b || '#000000', lt = lum(bg) > 140, main = col.o || (big ? '#7cc7f2' : '#9a8cf0'); box.style.background = bg; box.style.color = lt ? '#17161c' : '#fff'; const near = Math.abs(lum(bg) - lum(main)) < 60; return { bg, edge: near ? { borderColor: lt ? '#17161c' : '#fff', borderWidth: 1 } : {}, ink: lt ? '#17161c' : '#fff', grid: lt ? '#dddbe4' : '#2e2d35', a: main, b: lum(main) > 225 ? (lt ? '#8f8ca3' : '#8f8ca3') : lt ? mix(main, -0.45) : mix(main, 0.55) }; };
  function draw(x) {
    at = x; const c = look(); hd.style.setProperty('color', c.ink, 'important'); if (!d) { ch.clear(); hd.textContent = t.bad; rd.textContent = ''; ot.textContent = ''; return; }
    const i = Math.floor(x + 1e-9), k = x - i, n = d.n, X = d.at, S2 = big ? [[t.in, d.put], [t.grow, d.up]] : [[t.prin, d.prin], [t.int, d.int]], nar = el.clientWidth < 480;
    const cut = (a) => a.map((v, j) => (j <= i ? v : j === i + 1 && k > 0 ? (big ? a[i] + (v - a[i]) * k : v * k) : null)), top = Math.max(...S2[0][1].map((v, j) => v + S2[1][1][j]));
    const series = S2.map(([name, a], w) => big ? { name, type: 'line', stack: 's', data: cut(a), symbol: 'none', lineStyle: { width: 2, color: !w && c.edge.borderColor ? c.edge.borderColor : w ? c.b : c.a }, areaStyle: { opacity: 0.92, color: w ? c.b : c.a }, itemStyle: { color: w ? c.b : c.a, ...(w ? {} : c.edge) } } : { name, type: 'bar', stack: 's', data: cut(a), itemStyle: { color: w ? c.b : c.a, ...(w ? {} : c.edge) }, barCategoryGap: '22%' });
    const ax = { type: 'value', axisLabel: { color: c.ink, fontSize: 12, formatter: sm }, splitLine: { lineStyle: { color: c.grid } }, axisLine: { show: false }, axisTick: { show: false } };
    if (!big) series.push({ name: ' ', type: 'line', yAxisIndex: 1, data: d.left.map((v, j) => (j <= i ? v : null)), symbol: 'none', silent: true, tooltip: { show: false }, lineStyle: { width: 8, color: c.bg } }, { name: t.left, type: 'line', yAxisIndex: 1, data: d.left.map((v, j) => (j <= i ? v : null)), symbol: 'none', lineStyle: { width: 3, color: c.ink }, itemStyle: { color: c.ink } });
    ch.setOption({ animation: false, textStyle: { color: c.ink, fontFamily: 'inherit' }, grid: { left: 8, right: 14, top: big ? 44 : nar ? 88 : 70, bottom: 8, containLabel: true }, legend: { top: 8, left: 10, right: 10, itemWidth: 14, itemHeight: 10, itemGap: 12, selectedMode: false, textStyle: { color: c.ink, fontSize: 12 }, data: series.filter((s) => s.name !== ' ').map((s) => s.name) },
      tooltip: { trigger: 'axis', confine: true, valueFormatter: (v) => (v == null ? '-' : mon(v)) },
      xAxis: { type: 'category', data: X, boundaryGap: !big, axisLabel: { color: c.ink, fontSize: 12, hideOverlap: true, formatter: (v) => yr('tick', v) }, axisLine: { lineStyle: { color: c.ink } }, axisTick: { show: false } },
      yAxis: big ? { ...ax, max: (v) => top * 1.04 || 1, axisLabel: { ...ax.axisLabel, showMaxLabel: false } } : [{ ...ax, position: 'right', max: top * 1.35, name: t.yearly, nameGap: 12, nameTextStyle: { color: c.ink, fontSize: 12, align: 'right' }, axisLabel: { ...ax.axisLabel, showMaxLabel: false }, splitLine: { show: false } }, { ...ax, position: 'left', max: d.left[0], name: t.left, nameGap: 12, nameTextStyle: { color: c.ink, fontSize: 12, align: 'left' } }], series }, true);
    const s = Math.min(n, Math.round(x)); rg.value = s; ot.textContent = yr('tick', d.at[s]); rg.setAttribute('aria-valuetext', ot.textContent);
    hd.innerHTML = big ? '<small style="color:inherit">' + esc(yr('after', d.at[s])) + '</small>' + esc(mon(d.put[s] + d.up[s])) : '<small style="color:inherit">' + esc(d.last ? t.first : t.pay) + '</small>' + esc(mon(d.pay));
    const R = big ? [[t.in, mon(d.put[s])], [t.grow, mon(d.up[s])], [t.rate, d.put[s] ? pf.format((d.up[s] / d.put[s]) * 100) + '%' : '-']] : [[yr('leftAt', d.at[s]), mon(d.left[s])], ...(d.last ? [[t.last, mon(d.last)]] : []), [t.paid, mon(d.sum[s])], [t.prin, mon(d.prin[s])], [t.int, mon(d.int[s])]];
    rd.innerHTML = R.map(([a, b]) => '<span>' + esc(a) + ' <b>' + esc(b) + '</b></span>').join(''); el.setAttribute('aria-label', hd.textContent + ', ' + R.map((r) => r.join(' ')).join(', '));
  }
  const stop = () => cancelAnimationFrame(raf), play = () => { stop(); if (!d || still) { draw(d ? d.n : 0); return; } const t0 = performance.now(), T = Math.min(7000, 2500 + d.n * 150), f = (now) => { const u = Math.max(0, Math.min(1, (now - t0) / T)); draw(u * d.n); if (u < 1) raf = requestAnimationFrame(f); }; raf = requestAnimationFrame(f); };
  const load = () => { d = (big ? grow : loan)(o.read()); if (d) rg.max = d.n; rg.disabled = !d; };
  rg.addEventListener('input', () => { stop(); draw(+rg.value); }); q('[data-p]').addEventListener('click', play);
  const pn = q('.mv-pal'), kb = q('[data-k]'), line = (k, name, list) => '<div role="group" aria-label="' + esc(name) + '"><b>' + esc(name) + '</b>' + list.map((x) => '<button type="button" data-c="' + k + x + '" style="background:' + x + '" aria-label="' + esc(name) + ' ' + x + '"></button>').join('') + '<label title="' + esc(t.pick) + '"><input type="color" data-i="' + k + '" aria-label="' + esc(name + ' ' + t.pick) + '"></label></div>';
  pn.innerHTML = line('o', t.shape, OB) + line('b', t.back, BB) + '<button type="button" class="mv-rst">' + esc(t.reset) + '</button>';
  const mark = () => { pn.querySelectorAll('[data-c]').forEach((e) => { const k = e.dataset.c[0]; e.setAttribute('aria-pressed', String((col[k] || (k === 'b' ? '#000000' : '')) === e.dataset.c.slice(1))); }); pn.querySelectorAll('[data-i]').forEach((e) => { e.value = col[e.dataset.i] || (e.dataset.i === 'b' ? '#000000' : big ? '#7cc7f2' : '#9a8cf0'); }); };
  const set = (k, x) => { col = k ? { ...col, [k]: x } : { o: '', b: '' }; try { localStorage.setItem('hl3dc', JSON.stringify(col)); } catch (e) {} draw(at); mark(); };
  kb.addEventListener('click', () => { pn.hidden = !pn.hidden; kb.setAttribute('aria-expanded', String(!pn.hidden)); mark(); });
  pn.addEventListener('click', (e) => { const b = e.target.closest('button'); if (b) b.dataset.c ? set(b.dataset.c[0], b.dataset.c.slice(1)) : set(); }); pn.addEventListener('input', (e) => { if (e.target.dataset.i) set(e.target.dataset.i, e.target.value); });
  const ro = new ResizeObserver(() => { ch.resize(); if (!raf || at) draw(at); }); ro.observe(el); load(); draw(0); play(); let tm = 0;
  return { refresh() { clearTimeout(tm); tm = setTimeout(() => { const was = JSON.stringify(d); load(); if (JSON.stringify(d) !== was) { stop(); draw(d ? d.n : 0); } }, 120); }, unmount() { stop(); clearTimeout(tm); ro.disconnect(); ch.dispose(); box.innerHTML = ''; }, seek(x) { stop(); draw(x); } };
}
window.HLMONEY = { mount };
