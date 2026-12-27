/* Hong Life Calculators — new design behaviour (2026-12-23). No deps. Saved items stay in this browser (localStorage). */
(function () {
  'use strict';
  var d = document, w = window, B = d.body;
  if (!B || !B.classList.contains('rd')) return;
  var CC = B.getAttribute('data-rd-cc') || '';
  var LANG = d.documentElement.lang || 'pt-BR';
  /* 아랍어 쪽(사우디 /ar/)은 기존 쪽처럼 서양 숫자(0-9) — 'ar' 그대로면 ٠١٢ 숫자가 나옴 (ar 2026-12-23) */
  /* 오스트리아(de-AT): 브라우저 기본은 천 단위 띄어쓰기(3 500) — 기존 오스트리아 쪽처럼 마침표(3.500) (at 2026-12-24) */
  var NUML = /^ar/i.test(LANG) ? LANG + '-u-nu-latn' : /^de-AT$/i.test(LANG) ? 'de-DE' : LANG;
  var RTL = d.documentElement.dir === 'rtl';
  function $(s, r) { return (r || d).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
  function ls(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function jget(k) { try { return JSON.parse(ls(k) || '[]') || []; } catch (e) { return []; } }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function nz(s) { s = String(s || '').toLowerCase(); try { s = s.normalize('NFD').replace(/[\u0300-\u036f]/g, ''); } catch (e) {} return s; }
  function toast(t) { var x = d.createElement('div'); x.className = 'rd-toast'; x.textContent = t; B.appendChild(x); setTimeout(function () { x.remove(); }, 2600); }
  var path = location.pathname.replace(/index\.html$/, '');

  /* ---------- header: drawer, Mais, arrows */
  var dw = $('#rd-drawer'), allb = $('.rd-allb');
  if (allb && dw) {
    allb.onclick = function () { dw.hidden = false; allb.setAttribute('aria-expanded', 'true'); };
    dw.addEventListener('click', function (e) { if (e.target === dw || e.target.closest('.rd-dwx')) { dw.hidden = true; allb.setAttribute('aria-expanded', 'false'); } });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape') dw.hidden = true; });
  }
  var more = $('.rd-more'), mp = $('.rd-morep');
  if (more && mp) {
    more.onclick = function (e) { e.stopPropagation(); mp.hidden = !mp.hidden; more.setAttribute('aria-expanded', String(!mp.hidden)); };
    d.addEventListener('click', function (e) { if (!e.target.closest('.rd-morep')) mp.hidden = true; });
  }
  var cin = $('.rd-cin'), arr = $('.rd-arr'), arl = $('.rd-arl');
  /* 오른쪽에서 왼쪽 쪽(RTL)은 scrollLeft 가 0 → 음수로 감: 앞으로 가는 쪽을 뒤집어 계산 (ar 2026-12-23) */
  var SG = RTL ? -1 : 1;
  function arrows() { if (!cin) return; var m = cin.scrollWidth - cin.clientWidth, x = cin.scrollLeft * SG; if (arr) arr.hidden = x >= m - 4; if (arl) arl.hidden = x < 4; }
  if (cin) {
    var on = $('a.on', cin); if (on) { if (RTL) { var cr = cin.getBoundingClientRect(), orc = on.getBoundingClientRect(); if (orc.left < cr.left + 40) cin.scrollLeft -= (cr.left + 40 - orc.left); } else cin.scrollLeft = Math.max(0, on.offsetLeft - 40); }
    cin.addEventListener('scroll', arrows, { passive: true }); w.addEventListener('resize', arrows); arrows();
    if (arr) arr.onclick = function () { cin.scrollLeft += SG * cin.clientWidth * 0.7; };
    if (arl) arl.onclick = function () { cin.scrollLeft -= SG * cin.clientWidth * 0.7; };
  }

  var sbx = $('.rd-sb[data-ph]'), sbn = 0;
  (function ph() { var i = sbx && sbx.querySelector('input'); if (i) { var t = sbx.getAttribute('data-ph'); i.placeholder = w.innerWidth < 600 ? t.split(' ')[0] : t; return; } if (sbx && sbn++ < 40) setTimeout(ph, 150); })();

  /* ---------- generic tabs: [data-tabs] buttons[data-t] ↔ [data-p] */
  $$('[data-tabs]').forEach(function (box) {
    var bs = $$('button[data-t]', box);
    bs.forEach(function (b) {
      b.addEventListener('click', function () {
        bs.forEach(function (x) { x.classList.toggle('on', x === b); });
        $$('[data-p]', box).forEach(function (p) { p.hidden = p.getAttribute('data-p') !== b.getAttribute('data-t'); });
      });
    });
  });

  /* ---------- favourites (shared with the old header star: localStorage hl-favs) */
  function favs() { return jget('hl-favs'); }
  function isFav(u) { return favs().some(function (x) { return x.u === u; }); }
  function toggleFav(u, t) { var a = favs(), i = -1; a.forEach(function (x, k) { if (x.u === u) i = k; }); if (i >= 0) a.splice(i, 1); else a.unshift({ u: u, t: t }); ls('hl-favs', JSON.stringify(a.slice(0, 60))); return i < 0; }
  function drawSaved() {
    $$('.rd-saved').forEach(function (box) {
      var a = favs().filter(function (x) { return x.u.indexOf('/' + CC + '/') === 0; });
      box.innerHTML = a.length ? a.map(function (x) { return '<a href="' + esc(x.u) + '">☆ ' + esc(x.t) + '</a>'; }).join('') : '<p class="rd-mut">' + esc(box.getAttribute('data-empty')) + '</p>';
    });
    $$('.rd-xsaved').forEach(function (box) {
      var a = jget('rd-xfavs').filter(function (x) { return x.u.indexOf('/' + CC + '/') === 0; });
      box.innerHTML = a.length ? a.map(function (x) { return '<a href="' + esc(x.u) + '">★ ' + esc(x.t) + '</a>'; }).join('') : '<p class="rd-mut">' + esc(box.getAttribute('data-empty')) + '</p>';
    });
  }
  drawSaved();

  /* ---------- share */
  function shareTo(k, btn) {
    var u = location.href.split('#')[0], t = d.title.split(' | ')[0];
    var box = btn && btn.closest('[data-text]'), pre = box ? box.getAttribute('data-text') : '';
    var enc = encodeURIComponent, txt = (pre ? pre + ' ' : '') + t;
    var map = {
      whatsapp: 'https://wa.me/?text=' + enc(txt + ' ' + u),
      facebook: 'https://www.facebook.com/sharer/sharer.php?u=' + enc(u),
      x: 'https://twitter.com/intent/tweet?url=' + enc(u) + '&text=' + enc(t),
      threads: 'https://www.threads.net/intent/post?text=' + enc(txt + ' ' + u),  /* 스레드 (ko 2026-12-27) */
      linkedin: 'https://www.linkedin.com/sharing/share-offsite/?url=' + enc(u),  /* 네덜란드 (nl 2026-12-23) */
      telegram: 'https://t.me/share/url?url=' + enc(u) + '&text=' + enc(t),
      line: 'https://social-plugins.line.me/lineit/share?url=' + enc(u),  /* 일본 (jp 2026-12-23) */
      hatena: 'https://b.hatena.ne.jp/entry/panel/?url=' + enc(u),
      weibo: 'https://service.weibo.com/share/share.php?url=' + enc(u) + '&title=' + enc(txt),  /* 중국 (zh 2026-12-23) */
      qq: 'https://connect.qq.com/widget/shareqq/index.html?url=' + enc(u) + '&title=' + enc(t) + '&summary=' + enc(pre),
      vk: 'https://vk.com/share.php?url=' + enc(u) + '&title=' + enc(t),  /* 러시아 (ru 2026-12-23) */
      ok: 'https://connect.ok.ru/offer?url=' + enc(u) + '&title=' + enc(t)
    };
    if (map[k]) { w.open(map[k], '_blank', 'noopener'); return; }
    /* 문자(SMS)·이메일 — 미국 등 (2026-12-23) */
    if (k === 'sms') { location.href = 'sms:?&body=' + enc(txt + ' ' + u); return; }
    if (k === 'email') { location.href = 'mailto:?subject=' + enc(t) + '&body=' + enc(txt + ' ' + u); return; }
    if (k === 'wechat') { wxQR(u, btn); return; }
    /* 바이버(필리핀, ph 2026-12-24): 웹 공유 주소가 없어 앱 주소 viber://forward — 컴퓨터는 링크 복사 알림도 같이 (앱이 없어도 링크는 복사됨) */
    if (k === 'viber') { var vb = btn && btn.closest('.rd-share'), vc = vb && vb.querySelector('[data-sh=copy]'); if (!matchMedia('(pointer:coarse)').matches && navigator.clipboard) navigator.clipboard.writeText(u).then(function () { toast((vc && vc.getAttribute('data-msg')) || '✓'); }).catch(function () {}); location.href = 'viber://forward?text=' + enc(txt + ' ' + u); return; }
    /* 베트남 (vn 2026-12-23): 잘로·메신저는 웹 공유 주소가 공식 계정 번호를 요구해서 — 휴대폰은 기기 공유 창(잘로·메신저 앱이 뜸)·메신저 앱 주소, 컴퓨터는 링크 복사 + 웹 잘로·웹 메신저 열기 */
    if (k === 'zalo' || k === 'messenger') {
      var cpb = btn && btn.closest('.rd-share'), cpm = cpb && cpb.querySelector('[data-sh=copy]'), mm = (cpm && cpm.getAttribute('data-msg')) || '✓';
      var touch = matchMedia('(pointer:coarse)').matches;
      if (touch && k === 'messenger') { location.href = 'fb-messenger://share/?link=' + enc(u); return; }
      if (touch && navigator.share) { navigator.share({ title: t, text: txt, url: u }).catch(function () {}); return; }
      (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(function () { toast(mm); }).catch(function () {});
      w.open(k === 'zalo' ? 'https://chat.zalo.me/' : 'https://www.messenger.com/', '_blank', 'noopener'); return;
    }  /* 위챗은 공유 주소가 없어 이 페이지 QR 을 띄움 (zh 2026-12-23) */
    if (k === 'fav') { var h1 = $('h1'); var now = toggleFav(path, ((h1 && h1.textContent) || t).replace(/\s+/g, ' ').trim().slice(0, 70)); syncFav(); drawSaved(); toast(now ? '★' : '☆'); return; }
    var copy = function (msg) { (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(function () { toast(msg); }).catch(function () { w.prompt('', u); }); };
    var L = w.RD_T || {};
    if (k === 'instagram') { if (navigator.share && matchMedia('(pointer:coarse)').matches) { navigator.share({ title: t, url: u }).catch(function () {}); } else copy(btn.getAttribute('data-msg') || '✓'); return; }
    if (k === 'copy') copy(btn.getAttribute('data-msg') || '✓');
  }
  /* 위챗 QR 창: /assets/tools/qr/qrcode.js(MIT, 이미 사이트에 있음)를 누를 때만 불러옴 */
  function wxQR(u, btn) {
    var old = $('.rd-wx'); if (old) old.remove();
    var box = btn && btn.closest('.rd-share'), cp = box && box.querySelector('[data-sh=copy]');
    var m = d.createElement('div'); m.className = 'rd-wx'; m.setAttribute('role', 'dialog');
    m.innerHTML = '<div class="rd-wxb"><button type="button" class="rd-wxx" aria-label="✕">✕</button><div class="rd-wxq"></div><p>' + esc(btn.getAttribute('data-msg') || '') + '</p>' +
      (cp ? '<button type="button" class="rd-wxc">' + esc(cp.textContent) + '</button>' : '') + '</div>';
    B.appendChild(m);
    m.addEventListener('click', function (e) {
      if (e.target === m || e.target.closest('.rd-wxx')) { m.remove(); return; }
      if (e.target.closest('.rd-wxc') && cp) cp.click();
    });
    function draw() { try { var q = w.qrcode(0, 'M'); q.addData(u); q.make(); $('.rd-wxq', m).innerHTML = q.createSvgTag({ cellSize: 5, margin: 2, scalable: true }); } catch (x) { $('.rd-wxq', m).textContent = u; } }
    if (w.qrcode) draw(); else { var sc = d.createElement('script'); sc.src = '/assets/tools/qr/qrcode.js'; sc.onload = draw; sc.onerror = function () { $('.rd-wxq', m).textContent = u; }; d.head.appendChild(sc); }
  }
  d.addEventListener('click', function (e) {
    var b = e.target.closest('.rd-share button[data-sh]');
    if (b) shareTo(b.getAttribute('data-sh'), b);
  });

  /* ---------- calculator tool card */
  var tc = $('.rd-tcard');
  var deferred = null;
  w.addEventListener('beforeinstallprompt', function (e) { deferred = e; });
  function syncFav() {
    $$('.rd-acts [data-act=fav]').forEach(function (b) { var f = isFav(path); b.classList.toggle('on', f); b.textContent = b.getAttribute(f ? 'data-on' : 'data-off'); });
    var st = $('.hl-tb-star'); if (st) st.setAttribute('aria-pressed', String(isFav(path)));
  }
  if (tc) {
    syncFav();
    tc.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-act]'); if (!b) return;
      var a = b.getAttribute('data-act'), pop = $('.rd-pop', tc);
      if (a === 'use') { var c = $('#rd-calc'); if (c) c.scrollIntoView({ behavior: 'smooth', block: 'start' }); var f = c && c.querySelector('input,select,textarea'); if (f) setTimeout(function () { try { f.focus({ preventScroll: true }); } catch (x) {} }, 400); }
      if (a === 'fav') { var h1 = $('h1', tc); toggleFav(path, ((h1 && h1.textContent) || d.title).replace(/\s+/g, ' ').trim().slice(0, 70)); syncFav(); drawSaved(); }
      if (a === 'app') {
        if (deferred) { deferred.prompt(); deferred = null; return; }
        var ins = $('#rd-inst'); if (ins) ins.scrollIntoView({ behavior: 'smooth' });
        var ios = /iPhone|iPad|iPod/.test(navigator.userAgent); var tb = ins && $$('button[data-t]', ins)[ios ? 1 : (matchMedia('(pointer:coarse)').matches ? 0 : 2)]; if (tb) tb.click();
      }
      if (a === 'share') {
        if (navigator.share && matchMedia('(pointer:coarse)').matches) { navigator.share({ title: d.title, url: location.href }).catch(function () {}); return; }
        var sh = $('.rd-share'); if (sh && pop) { pop.innerHTML = '<div class="rd-share" data-text="' + esc(sh.getAttribute('data-text') || '') + '">' + sh.innerHTML + '</div>'; pop.hidden = !pop.hidden; }
      }
    });
  }

  /* ---------- count-up + 3-step motion */
  var reduce = w.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches;
  function countUp(el) {
    var to = +el.getAttribute('data-to') || +el.getAttribute('data-ty'); if (!to || reduce) return;
    var t0 = null, dur = 1100, fmt = el.hasAttribute('data-ty');
    function step(t) { if (!t0) t0 = t; var k = Math.min(1, (t - t0) / dur), v = Math.round(to * (1 - Math.pow(1 - k, 3))); el.textContent = fmt ? v.toLocaleString(NUML) : String(v); if (k < 1) requestAnimationFrame(step); }
    el.textContent = '0'; requestAnimationFrame(step);
  }
  var cnt = $$('[data-to],[data-ty]');
  if ('IntersectionObserver' in w) { var io = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { io.unobserve(en.target); countUp(en.target); } }); }); cnt.forEach(function (c) { io.observe(c); }); }
  var mo = $('.rd-mo');
  if (mo && !reduce) {
    var ps = $$('.mop', mo), hs = $$('.moh span', mo), i = 0;
    setInterval(function () { i = (i + 1) % ps.length; ps.forEach(function (p, k) { p.classList.toggle('on', k === i); }); hs.forEach(function (h, k) { h.classList.toggle('on', k === i); }); if (i === 0) { var ty = $('[data-ty]', mo); if (ty) countUp(ty); } }, 3200);
  }

  /* ---------- quick search (main page) using the site search index */
  var mq = $('.rd-mq');
  if (mq) {
    var idx = null, res = $('.rd-mres');
    var load = function () { if (idx) return Promise.resolve(idx); return fetch('/assets/search/' + CC + '.json').then(function (r) { return r.json(); }).then(function (j) { idx = j; (j.i || []).forEach(function (r) { r.k = nz(r[0] + ' ' + r[1].replace(/[-_/.]+/g, ' ')); }); return j; }).catch(function () { return { i: [] }; }); };
    mq.addEventListener('focus', load, { once: true });
    mq.addEventListener('input', function () {
      var v = nz(mq.value).trim(); if (!v) { res.hidden = true; return; }
      load().then(function (j) {
        var toks = v.split(/\s+/), out = (j.i || []).filter(function (r) { return toks.every(function (t) { return r.k.indexOf(t) >= 0; }); }).slice(0, 8);
        res.innerHTML = out.map(function (r) { return '<li><a href="' + esc(r[1]) + '">' + esc(r[0]) + (j.c && j.c[r[2]] ? '<small>' + esc(j.c[r[2]]) + '</small>' : '') + '</a></li>'; }).join('') || '<li><a>—</a></li>';
        res.hidden = false;
      });
    });
    mq.addEventListener('keydown', function (e) { if (e.key === 'Enter') { var a = $('a[href]', res); if (a) location.href = a.href; } });
    d.addEventListener('click', function (e) { if (!e.target.closest('.rd-msrch')) res.hidden = true; });
  }

  /* ---------- category list: search · subcategory · A–Z · tabs · sort · 8 per page */
  var list = $('#rd-list');
  if (list) {
    var cards = $$('.rd-kc', list), per = +list.getAttribute('data-per') || 8, page = 1;
    var st = { q: '', rx: null, l: '', f: 'all' };
    var pgb = $('.rd-pg'), empty = $('.rd-empty'); var pgw = list.hasAttribute('data-pgw');  /* 쪽 번호가 많으면 앞뒤만 (ko 2026-12-27) */
    var qp = new URLSearchParams(location.search).get('q');
    var cq = $('.rd-cq'); if (qp && cq) { cq.value = qp; st.q = nz(qp); }
    var apply = function () {
      var vis = cards.filter(function (c) {
        if (st.q && nz(c.getAttribute('data-n') + ' ' + c.textContent).indexOf(st.q) < 0) return false;
        if (st.rx && !st.rx.test(nz(c.getAttribute('href') + ' ' + c.getAttribute('data-n')))) return false;
        if (st.l && c.getAttribute('data-l') !== st.l) return false;
        if (st.f === 'calc' && c.getAttribute('data-ex') === '1') return false;
        if (st.f === 'ex' && c.getAttribute('data-ex') !== '1') return false;
        return true;
      });
      var n = Math.max(1, Math.ceil(vis.length / per)); if (page > n) page = n;
      cards.forEach(function (c) { c.hidden = true; });
      vis.forEach(function (c, k) { c.hidden = !(k >= (page - 1) * per && k < page * per); });
      if (empty) empty.hidden = vis.length > 0;
      if (pgb) { var h = ''; if (n > 1) for (var k = 1; k <= n; k++) if (pgw && n > 9 && k > 1 && k < n && Math.abs(k - page) > 2) { if (k === 2 || k === n - 1) h += '<span class="gap">…</span>'; } else h += '<button type="button" class="' + (k === page ? 'on' : '') + '" data-pg="' + k + '">' + k + '</button>'; pgb.innerHTML = h; }
    };
    var sortBy = function (m) {
      var s = cards.slice().sort(function (a, b) {
        if (m === 'a') return a.getAttribute('data-n').localeCompare(b.getAttribute('data-n'), LANG);
        if (m === 'd') return (b.getAttribute('data-d') || '').localeCompare(a.getAttribute('data-d') || '');
        return (+a.getAttribute('data-ex') - +b.getAttribute('data-ex')) || (+a.getAttribute('data-r') - +b.getAttribute('data-r'));
      });
      s.forEach(function (c) { list.appendChild(c); }); cards = s; apply();
    };
    if (cq) cq.addEventListener('input', function () { st.q = nz(cq.value).trim(); page = 1; apply(); });
    $$('.rd-subt a[data-rx]').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); var was = a.classList.contains('on'); $$('.rd-subt a').forEach(function (x) { x.classList.remove('on'); }); st.rx = was ? null : new RegExp(a.getAttribute('data-rx'), 'i'); if (!was) a.classList.add('on'); page = 1; apply(); }); });
    $$('.rd-az button').forEach(function (b) { b.addEventListener('click', function () { var was = b.classList.contains('on'); $$('.rd-az button').forEach(function (x) { x.classList.remove('on'); }); st.l = was ? '' : b.getAttribute('data-l'); if (!was) b.classList.add('on'); page = 1; apply(); }); });
    $$('.rd-ltab button').forEach(function (b) { b.addEventListener('click', function () { $$('.rd-ltab button').forEach(function (x) { x.classList.toggle('on', x === b); }); st.f = b.getAttribute('data-f'); page = 1; apply(); }); });
    var so = $('.rd-sort'); if (so) so.addEventListener('change', function () { sortBy(so.value); });
    if (pgb) pgb.addEventListener('click', function (e) { var b = e.target.closest('button[data-pg]'); if (!b) return; page = +b.getAttribute('data-pg'); apply(); list.scrollIntoView({ behavior: 'smooth', block: 'start' }); });
    apply();
  }

  /* ---------- exam: save buttons, home filters, list tabs, question map, vote */
  function syncX() { var a = jget('rd-xfavs'); $$('.rd-xsave').forEach(function (b) { var on = a.some(function (x) { return x.u === b.getAttribute('data-u'); }); b.classList.toggle('on', on); b.textContent = b.getAttribute(on ? 'data-on' : 'data-off'); }); }
  $$('.rd-xsave').forEach(function (b) { b.addEventListener('click', function () { var a = jget('rd-xfavs'), u = b.getAttribute('data-u'), i = -1; a.forEach(function (x, k) { if (x.u === u) i = k; }); if (i >= 0) a.splice(i, 1); else a.unshift({ u: u, t: b.getAttribute('data-t') }); ls('rd-xfavs', JSON.stringify(a.slice(0, 40))); syncX(); drawSaved(); }); });
  syncX();
  var xh = $('.rd-xhome');
  if (xh) {
    var items = $$('.xli', xh), xs = { g: ($('.xtabs button.on', xh) || {}).getAttribute ? $('.xtabs button.on', xh).getAttribute('data-g') : '', y: '', sub: '', q: '' };
    var xe = $('.rd-empty', xh);
    var xapply = function () {
      var n = 0;
      items.forEach(function (it) {
        var ok = true;
        if (xs.q) ok = nz(it.getAttribute('data-n')).indexOf(xs.q) >= 0;
        else {
          if (xs.y) ok = it.getAttribute('data-y') === xs.y;
          else if (xs.sub) ok = new RegExp(xs.sub, 'i').test(it.getAttribute('data-sub') || '');
          else if (xs.g && xs.g !== '*') ok = it.getAttribute('data-g') === xs.g;
        }
        it.hidden = !ok; if (ok) n++;
      });
      if (xe) xe.hidden = n > 0;
    };
    $$('.xtabs button', xh).forEach(function (b) { b.addEventListener('click', function () { $$('.xtabs button', xh).forEach(function (x) { x.classList.toggle('on', x === b); }); xs = { g: b.getAttribute('data-g'), y: '', sub: '', q: '' }; xapply(); }); });
    $$('.xrow a[data-y],.xrow a[data-sub]').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); $$('.xrow a').forEach(function (x) { x.classList.remove('on'); }); a.classList.add('on'); $$('.xtabs button', xh).forEach(function (x) { x.classList.remove('on'); }); xs = { g: '', y: a.getAttribute('data-y') || '', sub: a.getAttribute('data-sub') || '', q: '' }; xapply(); xh.scrollIntoView({ behavior: 'smooth' }); }); });
    var xq = $('.rd-xq'); if (xq) { var go = function () { xs = { g: '', y: '', sub: '', q: nz(xq.value).trim() }; if (!xs.q) xs.g = ($('.xtabs button', xh) || { getAttribute: function () { return ''; } }).getAttribute('data-g'); xapply(); }; xq.addEventListener('input', go); xq.form && xq.form.addEventListener('submit', function (e) { e.preventDefault(); go(); xh.scrollIntoView({ behavior: 'smooth' }); }); }
    xapply();
  }
  var yl = $('.rd-ylist');
  if (yl) $$('.xtabs button', yl).forEach(function (b) { b.addEventListener('click', function () { $$('.xtabs button', yl).forEach(function (x) { x.classList.toggle('on', x === b); }); var t = b.getAttribute('data-t'); $$('.gomr', yl).forEach(function (g) { g.hidden = !(t === 'all' || g.getAttribute('data-t') === t); }); }); });
  /* 문항별 해설: 번호를 누르거나 #hs-회차-번호 로 들어오면 그 해설을 펼침 (2026-12-25) */
  var hsOpen = function (d) { d = d.closest('.hs-q') || d; d.open = true; $$('.hs-hit').forEach(function (x) { x.classList.remove('hs-hit'); }); d.classList.add('hs-hit'); setTimeout(function () { d.scrollIntoView({ behavior: 'smooth', block: 'start' }); }, 120); };
  var hsHash = function () { var d = /^#hs-\d+-\d+$/.test(location.hash) && document.getElementById(location.hash.slice(1)); if (d) hsOpen(d); };
  hsHash(); window.addEventListener('hashchange', hsHash);
  $$('.gmap').forEach(function (m) {
    var info = $('.ginfo', m), base = info ? info.innerHTML : '';
    $$('.st', m).forEach(function (b) { b.addEventListener('click', function () { $$('.st', m).forEach(function (x) { x.classList.toggle('on', x === b); }); $$('.gc2', m).forEach(function (c) { c.hidden = c.getAttribute('data-s') !== b.getAttribute('data-s'); }); }); });
    m.addEventListener('click', function (e) {
      var c = e.target.closest('.gc2'); if (!c || !info) return;
      $$('.gc2', m).forEach(function (x) { x.classList.toggle('sel', x === c); });
      var q = c.getAttribute('data-q'), g = c.querySelector('span').textContent;
      var vq = m.getAttribute('data-vq'), yt = 'https://www.youtube.com/results?search_query=' + encodeURIComponent(vq ? vq.replace('{exam}', m.getAttribute('data-ex')).replace('{year}', m.getAttribute('data-y')).replace('{q}', q) : m.getAttribute('data-ex') + ' ' + m.getAttribute('data-y') + ' questão ' + q + ' correção');
      info.innerHTML = '<b>' + esc(q) + '</b> · ' + esc(g) + ' · <a href="' + yt + '" target="_blank" rel="noopener">▶ YouTube</a>';
      var hd = document.getElementById('hs-' + m.getAttribute('data-ri') + '-' + q);
      if (hd) hsOpen(hd);
    });
  });
  $$('[data-vote]').forEach(function (v) {
    var k = 'rd-vote:' + v.getAttribute('data-vote'), cur = ls(k);
    var draw = function () { $$('.vv', v).forEach(function (b) { b.classList.toggle('on', b.getAttribute('data-v') === cur); }); };
    v.addEventListener('click', function (e) { var b = e.target.closest('.vv'); if (!b) return; cur = b.getAttribute('data-v'); ls(k, cur); draw(); });
    draw();
  });

  /* ---------- visitors (only when the country data names an API that answers) */
  var vis = $('.rd-vis[data-api]');
  if (vis) {
    fetch(vis.getAttribute('data-api'), { credentials: 'omit' }).then(function (r) { return r.json(); }).then(function (x) {
      if (!x || typeof x.today !== 'number') return;
      ['now', 'today', 'yday'].forEach(function (k) { var b = vis.querySelector('[data-v="' + k + '"]'); if (b) b.textContent = (+x[k] || 0).toLocaleString(NUML); });
      vis.hidden = false;
    }).catch(function () {});
  }
})();
/* 시험 '바로 풀기': PC에서는 도구 사이트(honglife.co.kr)처럼 큰 새 창으로 열기, 휴대폰은 그대로 새 탭 (2026-12-25) */
(function () {
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a.gomr,a.gfull'); if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return;
    if (!window.matchMedia || !window.matchMedia('(min-width:901px)').matches) return;
    var W = Math.min(1400, screen.availWidth || 1280), H = screen.availHeight || 800;
    var x = window.open(a.href, 'rdxsolve', 'left=0,top=0,width=' + W + ',height=' + H);
    if (x) { e.preventDefault(); try { x.focus(); } catch (_) {} }
  });
})();

/* 나라 안내 띠: 카드를 가리지 않게 머리글 바로 아래 한 줄로 옮김 (2026-12-27) */
(function () {
  var n = 0, t = setInterval(function () {
    var b = document.querySelector('body.rd>.hl-lgbar'), p = document.querySelector('.rd-page');
    if (b && p) { p.parentNode.insertBefore(b, p); b.classList.add('rd-lg'); clearInterval(t); var c = function () { b.querySelectorAll('a,button').forEach(function (x) { x.style.setProperty('color', '#3730a3', 'important'); }); }; c(); setTimeout(c, 1200); setTimeout(c, 3500); } else if (++n > 40) clearInterval(t);
  }, 150);
})();
