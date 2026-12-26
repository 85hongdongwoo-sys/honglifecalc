// 배경·사물색 고르기 (3D 와 같은 저장 자리 hl3dc)
const OB = ['#7cc7f2', '#4fc9b4', '#9a8cf0', '#f08bb4', '#a8d86a', '#f2f2f5'], BB = ['#000000', '#ffffff'], okc = (x) => /^#[0-9a-f]{6}$/i.test(x || '');
export const rgb = (h) => { const n = parseInt(h.slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255]; }, lum = (h) => { const [r, g, b] = rgb(h); return 0.299 * r + 0.587 * g + 0.114 * b; };
export const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
export const col = { o: '', b: '' }; try { const p = JSON.parse(localStorage.getItem('hl3dc') || '{}'); if (okc(p.o)) col.o = p.o; if (okc(p.b)) col.b = p.b; } catch (e) {}
export function palette(pn, kb, t, def, redraw) {
  const line = (k, name, list) => '<div role="group" aria-label="' + esc(name) + '"><b>' + esc(name) + '</b>' + list.map((x) => '<button type="button" data-c="' + k + x + '" style="background:' + x + '" aria-label="' + esc(name) + ' ' + x + '"></button>').join('') + '<label title="' + esc(t.pick) + '"><input type="color" data-i="' + k + '" aria-label="' + esc(name + ' ' + t.pick) + '"></label></div>';
  pn.innerHTML = line('o', t.shape, OB) + line('b', t.back, BB) + '<button type="button" class="mv-rst">' + esc(t.reset) + '</button>';
  const mark = () => { pn.querySelectorAll('[data-c]').forEach((e) => { const k = e.dataset.c[0]; e.setAttribute('aria-pressed', String((col[k] || (k === 'b' ? '#000000' : '')) === e.dataset.c.slice(1))); }); pn.querySelectorAll('[data-i]').forEach((e) => { e.value = col[e.dataset.i] || (e.dataset.i === 'b' ? '#000000' : def); }); };
  const set = (k, x) => { if (k) col[k] = x; else col.o = col.b = ''; try { localStorage.setItem('hl3dc', JSON.stringify(col)); } catch (e) {} redraw(); mark(); };
  kb.addEventListener('click', () => { pn.hidden = !pn.hidden; kb.setAttribute('aria-expanded', String(!pn.hidden)); mark(); });
  pn.addEventListener('click', (e) => { const b = e.target.closest('button'); if (b) b.dataset.c ? set(b.dataset.c[0], b.dataset.c.slice(1)) : set(); }); pn.addEventListener('input', (e) => { if (e.target.dataset.i) set(e.target.dataset.i, e.target.value); });
}
