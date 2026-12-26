/* Hong Life ID-photo engine (shared by /id/pas-foto.html, /jp/shomei-shashin.html …).
   Crop / zoom / rotate with a face guide, size presets, optional background colour change
   (MediaPipe Selfie Segmentation, Apache-2.0, lazy-loaded on request), single photo JPG with DPI
   metadata and optional KB limit, print sheets (JPG with DPI) and A4 real-size PDF.
   Nothing is uploaded: every step runs in this browser.
   Page supplies window.IDP_CONF = {presets, colors, sheets, T, fname, key} and the #idp-* markup. */
(function () {
  'use strict';
  var C = window.IDP_CONF; if (!C) return;
  var T = C.T;
  var cur = document.currentScript && document.currentScript.src;
  var BASE = cur ? cur.replace(/[^\/]*$/, '') : '/assets/tools/idphoto/';
  var MP = BASE + 'mediapipe-selfie-0.1.1675465747/';
  var $ = function (s) { return document.getElementById('idp-' + s); };
  var fmt = function (s, o) { return String(s).replace(/\{(\w+)\}/g, function (_, k) { return o[k] != null ? o[k] : ''; }); };
  var nf = function (x) { return (Math.round(x * 10) / 10).toString().replace('.', T.dec || '.'); };
  var store = {
    get: function (k) { try { return localStorage.getItem(C.key + ':' + k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(C.key + ':' + k, v); } catch (e) {} }
  };

  /* ---------- state ---------- */
  var it = null;            // {img: canvas|img, w, h}
  var orig = null;          // original (downscaled) canvas before background change
  var S = { cx: 0, cy: 0, sc: 1, rot: 0 };
  var spec = null;
  var bgHex = null;         // chosen background colour (null = keep original)
  var seg = null, segLoading = null, alpha = null, od = null, bgOld = [255, 255, 255];

  function presetById(id) { for (var i = 0; i < C.presets.length; i++) if (C.presets[i].id === id) return C.presets[i]; return null; }
  function getSpec() {
    var v = $('spec').value, cu = $('cust');
    if (cu) cu.hidden = v !== 'custom';
    if (v === 'custom') {
      var unit = $('cu').value, a = +String($('cw').value).replace(',', '.') || 0, b = +String($('ch').value).replace(',', '.') || 0;
      if (unit === 'px') { a = Math.max(50, Math.min(4000, Math.round(a || 600))); b = Math.max(50, Math.min(4000, Math.round(b || 800)));
        return { id: 'custom', w: a * 25.4 / 300, h: b * 25.4 / 300, px: [a, b], head: null, bg: null }; }
      a = Math.max(10, Math.min(200, a || 30)); b = Math.max(10, Math.min(250, b || 40));
      return { id: 'custom', w: a, h: b, head: null, bg: null };
    }
    var p = presetById(v) || C.presets[0];
    return { id: p.id, w: p.w, h: p.h, head: p.head || null, top: p.top || null, bg: p.bg || null, soft: !!p.soft, ok: p.ok || null, tag: p.tag || p.id };
  }
  function dpi() { return spec && spec.px ? 300 : (+$('dpi').value || 300); }
  function base() { return Math.max(1, spec.h * it.w / (spec.w * it.h)); }
  function reset() {
    spec = getSpec(); S.cx = spec.w / 2; S.cy = spec.h / 2; S.sc = base();
    if (spec.head) { // start with a frame where a typical head roughly fits the band
      S.sc = base() * 1.0;
    }
    $('zoom').value = 100; $('rot').value = 0; S.rot = 0; $('rv').textContent = '0°'; draw();
  }

  /* ---------- painting ---------- */
  function paint(c, k, guides) {
    var W = spec.w * k, H = spec.h * k;
    c.save(); c.fillStyle = bgHex || '#ffffff'; c.fillRect(0, 0, W, H);
    var br = +$('br').value / 100; if (br !== 1 && 'filter' in c) c.filter = 'brightness(' + br + ')';
    c.translate(S.cx * k, S.cy * k); c.rotate(S.rot * Math.PI / 180);
    var iw = S.sc * spec.w * k, ih = iw * it.h / it.w; c.imageSmoothingEnabled = true; c.imageSmoothingQuality = 'high';
    c.drawImage(it.img, -iw / 2, -ih / 2, iw, ih); c.restore();
    if (!guides) return;
    c.save(); c.strokeStyle = 'rgba(232,131,74,.95)'; c.lineWidth = 1.5; c.setLineDash([6, 4]);
    c.beginPath(); c.moveTo(W / 2, 0); c.lineTo(W / 2, H); c.stroke();
    var fs = Math.max(10, Math.round(11 * k / 8));
    if (spec.head) {
      var top = spec.top != null ? spec.top : (spec.h - spec.head[1]) / 2.6, lo = top + spec.head[0], hi = top + spec.head[1];
      c.fillStyle = 'rgba(232,131,74,.16)'; c.fillRect(0, top * k - 2, W, 4); c.fillRect(0, lo * k, W, (hi - lo) * k);
      c.setLineDash([]); c.font = fs + 'px sans-serif'; c.fillStyle = 'rgba(160,70,10,.95)';
      c.fillText(T.gTop, 4, Math.max(fs, top * k - 4)); c.fillText(fmt(T.gChin, { a: nf(spec.head[0]), b: nf(spec.head[1]) }), 4, Math.min(H - 3, hi * k + fs + 2));
    } else {
      c.beginPath(); c.ellipse(W / 2, H * 0.43, W * 0.27, H * 0.3, 0, 0, 7); c.stroke();
      c.setLineDash([]); c.font = fs + 'px sans-serif'; c.fillStyle = 'rgba(160,70,10,.95)'; c.fillText(T.gFace, 4, fs + 2);
    }
    c.restore();
  }
  function draw() {
    if (!it) return;
    var cv = $('cv'), box = Math.min(360, (cv.parentNode.clientWidth || 360) - 4), k = Math.min(10, box / spec.w, 460 / spec.h);
    var r = window.devicePixelRatio || 1;
    cv.width = Math.round(spec.w * k * r); cv.height = Math.round(spec.h * k * r);
    cv.style.width = Math.round(spec.w * k) + 'px'; cv.style.height = Math.round(spec.h * k) + 'px';
    var c = cv.getContext('2d'); c.setTransform(r, 0, 0, r, 0, 0); paint(c, k, true);
    var d = dpi(), pw = spec.px ? spec.px[0] : Math.round(spec.w / 25.4 * d), ph = spec.px ? spec.px[1] : Math.round(spec.h / 25.4 * d);
    var srcPx = it.w / S.sc;
    $('info').textContent = (spec.px ? fmt(T.infoPx, { pw: pw, ph: ph }) : fmt(T.info, { w: nf(spec.w), h: nf(spec.h), dpi: d, pw: pw, ph: ph }))
      + (srcPx < pw * 0.8 ? ' · ' + T.lowres : '');
    check(); lay();
  }
  function lay() {
    var sh = sheetById($('sheet').value), L = layout(sh);
    $('lay').textContent = spec.px ? T.layPx : fmt(T.lay, { sheet: sh.name, n: L.n, c: L.cols, r: L.rows });
  }
  /* warnings: frame not covered; background colour differs from what the chosen document usually asks */
  function classify(rgb) {
    var r = rgb[0], g = rgb[1], b = rgb[2], mn = Math.min(r, g, b), mx = Math.max(r, g, b);
    if (mn >= 212 && mx - mn <= 30) return 'white';
    if (r > 120 && r > g + 60 && r > b + 50) return 'red';
    if (b > 110 && b > r + 40 && b >= g - 10) return mn >= 150 ? 'lblue' : 'blue';
    if (mx - mn <= 25) return 'gray';
    return 'other';
  }
  function check() {
    var w = [], a = S.rot * Math.PI / 180, iw = S.sc * spec.w, ih = iw * it.h / it.w;
    var gap = [[0, 0], [spec.w, 0], [0, spec.h], [spec.w, spec.h]].some(function (p) {
      var dx = p[0] - S.cx, dy = p[1] - S.cy, qx = dx * Math.cos(-a) - dy * Math.sin(-a), qy = dx * Math.sin(-a) + dy * Math.cos(-a);
      return Math.abs(qx) > iw / 2 + 0.05 || Math.abs(qy) > ih / 2 + 0.05;
    });
    if (gap) w.push(T.gap);
    var k = 2, c = document.createElement('canvas'); c.width = Math.round(spec.w * k); c.height = Math.round(spec.h * k);
    var x = c.getContext('2d', { willReadFrequently: true }); paint(x, k, false);
    var d = x.getImageData(0, 0, c.width, c.height).data, s = [0, 0, 0], n = 0;
    for (var y = 0; y < c.height * 0.55; y++) for (var q = 0; q < c.width; q++) {
      if (y > c.height * 0.08 && q > c.width * 0.12 && q < c.width * 0.88) continue;
      var i = (y * c.width + q) * 4; s[0] += d[i]; s[1] += d[i + 1]; s[2] += d[i + 2]; n++;
    }
    c.width = 0;
    var got = n ? classify([s[0] / n, s[1] / n, s[2] / n]) : 'other';
    $('bgnow').textContent = fmt(T.bgNow, { c: T.bgNames[got] });
    if (spec.bg && got !== spec.bg && !(spec.ok && spec.ok.indexOf(got) >= 0)) w.push(fmt(spec.soft ? T.bgSoft : T.bgWarn, { got: T.bgNames[got], want: T.bgNames[spec.bg] }));
    $('warn').hidden = !w.length; $('warn').textContent = w.join(' ');
  }

  /* ---------- rendering & files ---------- */
  function render(d) {
    var cv = document.createElement('canvas');
    if (spec.px) { cv.width = spec.px[0]; cv.height = spec.px[1]; paint(cv.getContext('2d'), spec.px[0] / spec.w, false); return cv; }
    var k = d / 25.4; cv.width = Math.round(spec.w * k); cv.height = Math.round(spec.h * k);
    paint(cv.getContext('2d'), cv.width / spec.w, false); return cv;
  }
  function toBlob(cv, type, q) { return new Promise(function (res, rej) { cv.toBlob(function (b) { b ? res(b) : rej(new Error('toBlob')); }, type, q); }); }
  /* write DPI into the JPEG's JFIF APP0 segment (insert one if the encoder left it out) */
  async function jpegDpi(blob, d) {
    var u = new Uint8Array(await blob.arrayBuffer());
    if (u[0] !== 0xFF || u[1] !== 0xD8) return blob;
    var hi = (d >> 8) & 255, lo = d & 255;
    if (u[2] === 0xFF && u[3] === 0xE0 && u[6] === 0x4A && u[7] === 0x46 && u[8] === 0x49 && u[9] === 0x46 && u[10] === 0) {
      u[13] = 1; u[14] = hi; u[15] = lo; u[16] = hi; u[17] = lo; return new Blob([u], { type: 'image/jpeg' });
    }
    var app0 = new Uint8Array([0xFF, 0xE0, 0, 16, 0x4A, 0x46, 0x49, 0x46, 0, 1, 1, 1, hi, lo, hi, lo, 0, 0]);
    return new Blob([u.subarray(0, 2), app0, u.subarray(2)], { type: 'image/jpeg' });
  }
  function download(blob, name) {
    var a = document.createElement('a'), u = URL.createObjectURL(blob); a.href = u; a.download = name;
    document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(u); }, 4000);
  }
  function tag() {
    if (spec.px) return spec.px[0] + 'x' + spec.px[1] + 'px';
    if (C.tagMm) return Math.round(spec.w) + 'x' + Math.round(spec.h) + 'mm';
    return nf(spec.w / 10).replace(/[.,]/, '_') + 'x' + nf(spec.h / 10).replace(/[.,]/, '_') + 'cm';
  }
  function busy(btn, fn) {
    return async function () {
      if (!it || btn.disabled) return; var t = btn.textContent; btn.disabled = true; btn.textContent = T.working;
      try { await fn(); } catch (e) { console.error(e); say(T.fail); } finally { btn.disabled = false; btn.textContent = t; }
    };
  }
  function say(t) { var s = $('stat'); s.textContent = t; }

  function sheetById(id) { for (var i = 0; i < C.sheets.length; i++) if (C.sheets[i].id === id) return C.sheets[i]; return C.sheets[0]; }
  /* fill the sheet with as many photos as fit; try both orientations of the paper and keep the better one */
  function layout(sh) {
    var g = 2, m = sh.m != null ? sh.m : 4, best = null;
    [[sh.w, sh.h], [sh.h, sh.w]].forEach(function (P) {
      var cols = Math.max(0, Math.floor((P[0] - 2 * m + g) / (spec.w + g))), rows = Math.max(0, Math.floor((P[1] - 2 * m + g) / (spec.h + g)));
      var n = cols * rows; if (!best || n > best.n) best = { PW: P[0], PH: P[1], cols: cols, rows: rows, n: n };
    });
    best.ox = (best.PW - (best.cols * spec.w + (best.cols - 1) * g)) / 2; best.oy = (best.PH - (best.rows * spec.h + (best.rows - 1) * g)) / 2; best.g = g;
    if (sh.w < sh.h && best.PW > best.PH) best.land = true;
    return best;
  }
  function sheet(sh, d) {
    var L = layout(sh), k = d / 25.4, cv = document.createElement('canvas');
    cv.width = Math.round(L.PW * k); cv.height = Math.round(L.PH * k);
    var c = cv.getContext('2d'); c.fillStyle = '#fff'; c.fillRect(0, 0, cv.width, cv.height);
    var one = render(d), pw = Math.round(spec.w * k), ph = Math.round(spec.h * k);
    for (var r = 0; r < L.rows; r++) for (var q = 0; q < L.cols; q++) {
      var x = Math.round((L.ox + q * (spec.w + L.g)) * k), y = Math.round((L.oy + r * (spec.h + L.g)) * k);
      c.drawImage(one, x, y, pw, ph);
      c.strokeStyle = '#BDBDBD'; c.lineWidth = Math.max(1, k * 0.08); c.strokeRect(x - 0.5, y - 0.5, pw + 1, ph + 1);
    }
    one.width = 0;
    var foot = L.PH - (L.oy + L.rows * spec.h + (L.rows - 1) * L.g); // free space under the grid (mm)
    if (foot >= 3.2) {
      var by = (L.PH - Math.min(foot / 2 + 0.6, 2.4)) * k, fs = Math.max(8, Math.round(Math.min(2, foot * 0.4) * k));
      c.fillStyle = '#8A8A8A'; c.font = fs + 'px sans-serif'; c.textBaseline = 'alphabetic';
      var rx = L.ox * k, rl = 10 * k; // 10 mm check ruler
      c.fillRect(rx, by - fs * 0.45, rl, Math.max(1, k * 0.15)); c.fillRect(rx, by - fs * 0.9, Math.max(1, k * 0.15), fs * 0.9); c.fillRect(rx + rl - Math.max(1, k * 0.15), by - fs * 0.9, Math.max(1, k * 0.15), fs * 0.9);
      c.fillText(fmt(T.sheetFoot, { w: nf(spec.w), h: nf(spec.h), n: L.n }), rx + rl + 2 * k, by);
    }
    return { cv: cv, L: L };
  }
  /* minimal one-page PDF with the sheet JPEG placed at real size (A4 = 595.28 × 841.89 pt) */
  async function pdfFromJpeg(jpg, pxW, pxH, ptW, ptH) {
    var enc = new TextEncoder(), parts = [], off = 0, xref = [];
    function add(x) { var b = typeof x === 'string' ? enc.encode(x) : x; parts.push(b); off += b.length; }
    function obj(n, body, stream) {
      xref[n] = off; add(n + ' 0 obj\n' + body);
      if (stream) { add('\nstream\n'); add(stream); add('\nendstream'); }
      add('\nendobj\n');
    }
    add('%PDF-1.4\n%\xE2\xE3\xCF\xD3\n');
    var content = enc.encode('q ' + ptW + ' 0 0 ' + ptH + ' 0 0 cm /Im0 Do Q');
    obj(1, '<< /Type /Catalog /Pages 2 0 R /ViewerPreferences << /PrintScaling /None >> >>');
    obj(2, '<< /Type /Pages /Kids [3 0 R] /Count 1 >>');
    obj(3, '<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ' + ptW + ' ' + ptH + '] /Resources << /XObject << /Im0 4 0 R >> >> /Contents 5 0 R >>');
    obj(4, '<< /Type /XObject /Subtype /Image /Width ' + pxW + ' /Height ' + pxH + ' /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ' + jpg.length + ' >>', jpg);
    obj(5, '<< /Length ' + content.length + ' >>', content);
    obj(6, '<< /Producer (Hong Life ID photo) /Title (' + C.fname + ') >>');
    var xo = off, s = 'xref\n0 7\n0000000000 65535 f \n';
    for (var i = 1; i <= 6; i++) s += ('0000000000' + xref[i]).slice(-10) + ' 00000 n \n';
    add(s + 'trailer\n<< /Size 7 /Root 1 0 R /Info 6 0 R >>\nstartxref\n' + xo + '\n%%EOF\n');
    return new Blob(parts, { type: 'application/pdf' });
  }

  /* ---------- background change (MediaPipe Selfie Segmentation, lazy) ---------- */
  function loadScript(src) { return new Promise(function (res, rej) { var s = document.createElement('script'); s.src = src; s.onload = res; s.onerror = function () { rej(new Error('script')); }; document.head.appendChild(s); }); }
  async function model() {
    if (seg) return seg; if (segLoading) return segLoading;
    segLoading = (async function () {
      say(T.mLoad); $('prog').hidden = false;
      if (!window.SelfieSegmentation) await loadScript(MP + 'selfie_segmentation.js');
      var s = new window.SelfieSegmentation({ locateFile: function (f) { return MP + f; } });
      s.setOptions({ modelSelection: 0, selfieMode: false }); await s.initialize(); seg = s; return s;
    })();
    try { return await segLoading; } catch (e) { segLoading = null; throw e; } finally { $('prog').hidden = true; }
  }
  function segment(s, cv) {
    return new Promise(function (res, rej) {
      var done = false, W = cv.width, H = cv.height;
      var to = setTimeout(function () { if (!done) { done = true; rej(new Error('timeout')); } }, 60000);
      s.onResults(function (r) {
        if (done) return; done = true; clearTimeout(to);
        try {
          var c = document.createElement('canvas'); c.width = W; c.height = H; var x = c.getContext('2d', { willReadFrequently: true });
          x.imageSmoothingEnabled = true; x.imageSmoothingQuality = 'high'; x.drawImage(r.segmentationMask, 0, 0, W, H);
          var d = x.getImageData(0, 0, W, H).data, p = new Float32Array(W * H), useA = false;
          for (var i = 3; i < d.length; i += 4 * 97) if (d[i] !== 255) { useA = true; break; }
          for (var k = 0; k < W * H; k++) p[k] = (useA ? d[k * 4 + 3] : d[k * 4]) / 255;
          c.width = 0; res(p);
        } catch (e) { rej(e); }
      });
      s.send({ image: cv }).catch(function (e) { if (!done) { done = true; clearTimeout(to); rej(e); } });
    });
  }
  function boxf(a, w, h, r) {
    var t = new Float32Array(w * h), o = new Float32Array(w * h), x, y, s, n = 2 * r + 1;
    for (y = 0; y < h; y++) { var row = y * w; s = 0; for (x = -r; x <= r; x++) s += a[row + Math.min(w - 1, Math.max(0, x))];
      for (x = 0; x < w; x++) { t[row + x] = s / n; s += a[row + Math.min(w - 1, x + r + 1)] - a[row + Math.max(0, x - r)]; } }
    for (x = 0; x < w; x++) { s = 0; for (y = -r; y <= r; y++) s += t[Math.min(h - 1, Math.max(0, y)) * w + x];
      for (y = 0; y < h; y++) { o[y * w + x] = s / n; s += t[Math.min(h - 1, y + r + 1) * w + x] - t[Math.max(0, y - r) * w + x]; } }
    return o;
  }
  /* guided filter (He et al., ECCV 2010): snaps the 256 px mask to edges of the photo */
  function guided(I, p, w, h, r, eps) {
    var N = w * h, Ip = new Float32Array(N), II = new Float32Array(N), i;
    for (i = 0; i < N; i++) { Ip[i] = I[i] * p[i]; II[i] = I[i] * I[i]; }
    var mI = boxf(I, w, h, r), mp = boxf(p, w, h, r), mIp = boxf(Ip, w, h, r), mII = boxf(II, w, h, r), A = new Float32Array(N), B = new Float32Array(N);
    for (i = 0; i < N; i++) { var v = mII[i] - mI[i] * mI[i], c = mIp[i] - mI[i] * mp[i]; A[i] = c / (v + eps); B[i] = mp[i] - A[i] * mI[i]; }
    var mA = boxf(A, w, h, r), mB = boxf(B, w, h, r), q = new Float32Array(N);
    for (i = 0; i < N; i++) q[i] = mA[i] * I[i] + mB[i]; return q;
  }
  var prob = null, noPerson = false;
  /* ID photos: the background touches the top and the sides. Low-confidence pixels that cannot be
     reached from there (spots on the face or clothes) belong to the person. */
  function fillHoles(p, W, H) {
    var N = W * H, bg = new Uint8Array(N), q = new Int32Array(N), h = 0, t = 0, i, x, y;
    function push(j) { if (!bg[j] && p[j] < 0.5) { bg[j] = 1; q[t++] = j; } }
    for (x = 0; x < W; x++) push(x);
    for (y = 0; y < H; y++) { push(y * W); push(y * W + W - 1); }
    while (h < t) { i = q[h++]; x = i % W; if (x > 0) push(i - 1); if (x < W - 1) push(i + 1); if (i >= W) push(i - W); if (i < N - W) push(i + W); }
    for (i = 0; i < N; i++) if (!bg[i] && p[i] < 0.5) p[i] = 1;
  }
  function refine() {
    var W = orig.width, H = orig.height, N = W * H, g = +$('edge').value, I = new Float32Array(N), i;
    for (i = 0; i < N; i++) I[i] = (od[i * 4] * .299 + od[i * 4 + 1] * .587 + od[i * 4 + 2] * .114) / 255;
    var sc = Math.max(1, Math.max(W, H) / 1000), q = guided(I, prob, W, H, Math.max(2, Math.round(6 * sc)), 2e-3);
    var mid = 0.5 - g * 0.035, wd = 0.05 + 4 * 0.045; alpha = new Float32Array(N);
    for (i = 0; i < N; i++) { var v = (q[i] - mid) / wd + 0.5; alpha[i] = v < 0 ? 0 : v > 1 ? 1 : v; }
    /* fill small holes inside the person (low-confidence spots on faces/clothes) */
    var pb = boxf(prob, W, H, Math.max(4, Math.round(Math.max(W, H) * 0.03)));
    for (i = 0; i < N; i++) if (pb[i] > 0.8) alpha[i] = Math.max(alpha[i], Math.min(1, (pb[i] - 0.8) / 0.12));
    alpha = boxf(alpha, W, H, Math.max(1, Math.round(1.6 * sc)));
    var s = [0, 0, 0], n = 0; for (i = 0; i < N; i += 3) if (alpha[i] < 0.03) { s[0] += od[i * 4]; s[1] += od[i * 4 + 1]; s[2] += od[i * 4 + 2]; n++; }
    bgOld = n ? [s[0] / n, s[1] / n, s[2] / n] : [255, 255, 255];
  }
  function hex(c) { return [parseInt(c.substr(1, 2), 16), parseInt(c.substr(3, 2), 16), parseInt(c.substr(5, 2), 16)]; }
  function compose() {
    var W = orig.width, H = orig.height, B = hex(bgHex), out = document.createElement('canvas'); out.width = W; out.height = H;
    var o = out.getContext('2d'), id = o.createImageData(W, H), d = id.data, Bo = bgOld;
    for (var i = 0, N = W * H; i < N; i++) {
      var a = alpha[i], p = i * 4;
      for (var c = 0; c < 3; c++) { var v = od[p + c]; if (a < 0.98 && a > 0.02) { var f = (v - (1 - a) * Bo[c]) / Math.max(a, 0.35); v = f < 0 ? 0 : f > 255 ? 255 : f; } d[p + c] = a * v + (1 - a) * B[c]; }
      d[p + 3] = 255;
    }
    o.putImageData(id, 0, 0); it = { img: out, w: W, h: H }; draw();
  }
  async function setBg(hx) {
    if (!it) return;
    HLsw(hx);
    if (!hx) { bgHex = null; it = { img: orig, w: orig.width, h: orig.height }; $('bgtools').hidden = true; draw(); return; }
    if (noPerson) { bgHex = null; HLsw(null); say(T.noPerson); return; }
    bgHex = hx;
    if (!alpha) {
      try {
        var t0 = performance.now(), s = await model(); say(T.mSeg); await new Promise(function (r) { setTimeout(r, 20); });
        prob = await segment(s, orig);
        var on = 0; for (var i = 0; i < prob.length; i += 7) if (prob[i] > 0.5) on++;
        if (on / (prob.length / 7) < 0.03) {   /* almost no person: keep the original photo, don't paint over it */
          noPerson = true; prob = null; bgHex = null; HLsw(null); it = { img: orig, w: orig.width, h: orig.height }; $('bgtools').hidden = true; draw(); say(T.noPerson); return;
        }
        fillHoles(prob, orig.width, orig.height);
        refine(); say(fmt(T.mDone, { s: ((performance.now() - t0) / 1000).toFixed(1).replace('.', T.dec || '.') }));
      } catch (e) { console.warn(e); bgHex = null; HLsw(null); say(T.mFail); return; }
    }
    $('bgtools').hidden = false; compose();
  }
  function HLsw(hx) {
    var bs = document.querySelectorAll('#idp-sw button');
    for (var i = 0; i < bs.length; i++) bs[i].setAttribute('aria-pressed', (bs[i].getAttribute('data-c') || '') === (hx || '') ? 'true' : 'false');
  }

  /* ---------- input ---------- */
  function loadImg(file) {
    return new Promise(function (res, rej) {
      var u = URL.createObjectURL(file), im = new Image();
      im.onload = function () { res(im); }; im.onerror = function () { URL.revokeObjectURL(u); rej(new Error('img')); }; im.src = u;
    });
  }
  async function open(file) {
    if (!file) return;
    if (/heic|heif/i.test(file.type) || /\.hei[cf]$/i.test(file.name || '')) { /* most browsers cannot decode HEIC */ }
    var im; try { im = await loadImg(file); } catch (e) { say(T.loadErr); return; }
    var MAX = 1600, s = Math.min(1, MAX / Math.max(im.naturalWidth, im.naturalHeight)), W = Math.round(im.naturalWidth * s), H = Math.round(im.naturalHeight * s);
    var cv = document.createElement('canvas'); cv.width = W; cv.height = H; var x = cv.getContext('2d', { willReadFrequently: true });
    x.imageSmoothingQuality = 'high'; x.drawImage(im, 0, 0, W, H); URL.revokeObjectURL(im.src);
    orig = cv; od = x.getImageData(0, 0, W, H).data; alpha = null; prob = null; noPerson = false; bgHex = null; HLsw(null); $('bgtools').hidden = true;
    it = { img: cv, w: W, h: H }; $('work').hidden = false; say(''); reset();
    document.body.setAttribute('data-idp', 'ready');
    try { $('cv').focus({ preventScroll: true }); } catch (e) {}
  }
  var drop = $('drop'), fi = $('file');
  drop.addEventListener('click', function () { fi.click(); });
  drop.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); fi.click(); } });
  fi.addEventListener('change', function () { open(fi.files[0]); fi.value = ''; });
  ['dragover', 'dragenter'].forEach(function (ev) { drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.add('on'); }); });
  ['dragleave', 'drop'].forEach(function (ev) { drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.remove('on'); }); });
  drop.addEventListener('drop', function (e) { var f = e.dataTransfer && e.dataTransfer.files[0]; if (f) open(f); });
  document.addEventListener('paste', function (e) { var its = e.clipboardData && e.clipboardData.files; if (its && its[0] && /^image\//.test(its[0].type)) open(its[0]); });

  /* drag / pinch / wheel / keys */
  var cv = $('cv'), drag = null, pts = {}, pinch = null;
  function zoomTo(z) { z = Math.max(100, Math.min(400, Math.round(z))); $('zoom').value = z; S.sc = base() * z / 100; draw(); }
  cv.addEventListener('pointerdown', function (e) {
    if (!it) return; cv.setPointerCapture(e.pointerId); pts[e.pointerId] = { x: e.clientX, y: e.clientY }; var ks = Object.keys(pts);
    if (ks.length === 2) { var a = pts[ks[0]], b = pts[ks[1]]; pinch = { d: Math.hypot(a.x - b.x, a.y - b.y) || 1, z: +$('zoom').value }; drag = null; return; }
    drag = { x: e.clientX, y: e.clientY, cx: S.cx, cy: S.cy }; cv.style.cursor = 'grabbing';
  });
  cv.addEventListener('pointermove', function (e) {
    if (pts[e.pointerId]) pts[e.pointerId] = { x: e.clientX, y: e.clientY };
    if (pinch) { var ks = Object.keys(pts); if (ks.length >= 2) { var a = pts[ks[0]], b = pts[ks[1]]; zoomTo(pinch.z * Math.hypot(a.x - b.x, a.y - b.y) / pinch.d); } return; }
    if (!drag) return; var r = cv.getBoundingClientRect(), mm = spec.w / r.width;
    S.cx = drag.cx + (e.clientX - drag.x) * mm; S.cy = drag.cy + (e.clientY - drag.y) * mm; draw();
  });
  ['pointerup', 'pointercancel'].forEach(function (ev) { cv.addEventListener(ev, function (e) { delete pts[e.pointerId]; if (Object.keys(pts).length < 2) pinch = null; drag = null; cv.style.cursor = 'grab'; }); });
  cv.addEventListener('keydown', function (e) {
    if (!it) return; var st = e.shiftKey ? 2 : 0.5, dx = { ArrowLeft: -st, ArrowRight: st }[e.key] || 0, dy = { ArrowUp: -st, ArrowDown: st }[e.key] || 0;
    if (dx || dy) { e.preventDefault(); S.cx += dx; S.cy += dy; draw(); return; }
    if (e.key === '+' || e.key === '=') { e.preventDefault(); zoomTo(+$('zoom').value + 5); } else if (e.key === '-' || e.key === '_') { e.preventDefault(); zoomTo(+$('zoom').value - 5); }
  });
  cv.addEventListener('wheel', function (e) { if (!it) return; e.preventDefault(); zoomTo(+$('zoom').value - Math.sign(e.deltaY) * 6); }, { passive: false });
  $('zoom').addEventListener('input', function () { S.sc = base() * this.value / 100; draw(); });
  $('rot').addEventListener('input', function () { S.rot = +this.value; $('rv').textContent = this.value + '°'; draw(); });
  $('br').addEventListener('input', draw);
  $('dpi').addEventListener('change', function () { store.set('dpi', this.value); draw(); });
  $('sheet').addEventListener('change', function () { store.set('sheet', this.value); if (it) lay(); });
  $('kb').addEventListener('change', function () { store.set('kb', this.value); });
  $('spec').addEventListener('change', function () { store.set('spec', this.value); if (it) reset(); else getSpec(); });
  ['cw', 'ch', 'cu'].forEach(function (s) { $(s).addEventListener('input', function () { if (it) reset(); }); $(s).addEventListener('change', function () { if (it) reset(); }); });
  $('edge').addEventListener('input', function () { $('ev').textContent = this.value; if (alpha && bgHex) { refine(); compose(); } });
  var sws = document.querySelectorAll('#idp-sw button');
  for (var i = 0; i < sws.length; i++) sws[i].addEventListener('click', function () { setBg(this.getAttribute('data-c') || null); });
  $('pick').addEventListener('input', function () { setBg(this.value.toUpperCase()); });
  window.addEventListener('resize', function () { if (it) draw(); });

  ['spec', 'dpi', 'sheet', 'kb'].forEach(function (k) { var v = store.get(k); if (v != null) { var s = $(k); for (var j = 0; j < s.options.length; j++) if (s.options[j].value === v) { s.value = v; break; } } });
  spec = getSpec();

  /* ---------- outputs ---------- */
  $('one').addEventListener('click', busy($('one'), async function () {
    var d = dpi(), c = render(d), lim = (+$('kb').value || 0) * 1024, q = 0.95, b = await toBlob(c, 'image/jpeg', q);
    if (lim && b.size > lim) { while (b.size > lim && q > 0.42) { q -= 0.07; b = await toBlob(c, 'image/jpeg', q); } say(b.size <= lim ? fmt(T.kbOk, { kb: Math.round(b.size / 1024) }) : fmt(T.kbFail, { kb: Math.round(b.size / 1024) })); }
    else say(fmt(T.saved, { pw: c.width, ph: c.height, kb: Math.round(b.size / 1024) }));
    b = await jpegDpi(b, d); var name = C.fname + '_' + tag() + (spec.px ? '' : '_' + d + 'dpi') + '.jpg'; c.width = 0; download(b, name);
  }));
  $('print').addEventListener('click', busy($('print'), async function () {
    var sh = sheetById($('sheet').value), d = 300;
    if (sh.pdf) {
      var s = sheet(sh, d), jb = new Uint8Array(await (await toBlob(s.cv, 'image/jpeg', 0.93)).arrayBuffer());
      var pt = function (mm) { return Math.round(mm / 25.4 * 72 * 100) / 100; };
      var pdf = await pdfFromJpeg(jb, s.cv.width, s.cv.height, pt(s.L.PW), pt(s.L.PH)); s.cv.width = 0;
      download(pdf, C.fname + '_' + tag() + '_' + sh.id + '_' + s.L.n + '.pdf'); say(fmt(T.savedSheet, { n: s.L.n, sheet: sh.name }));
    } else {
      var s2 = sheet(sh, d), b = await jpegDpi(await toBlob(s2.cv, 'image/jpeg', 0.95), d);
      download(b, C.fname + '_' + tag() + '_' + sh.id + '_' + s2.L.n + '.jpg'); say(fmt(T.savedSheet, { n: s2.L.n, sheet: sh.name })); s2.cv.width = 0;
    }
  }));
  /* test hook (used by the site's own checks) */
  window.IDPhoto = { open: open, setBg: setBg, state: function () { return { spec: spec, S: S, hasMask: !!alpha, bg: bgHex }; } };
})();
