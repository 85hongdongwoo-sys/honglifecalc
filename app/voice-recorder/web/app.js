(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var TA = window.__TAURI__ || null;
  var inv = TA && TA.core ? TA.core.invoke : null;

  var W = {
    ko: {
      appName: '홍라이프 녹음기', ready: '준비됐어요', recording: '녹음 중', paused: '일시정지', saving: '저장 중', waveHint: '녹음을 시작하면 여기에 소리 모양이 보여요',
      tooLoud: '소리가 너무 커요. 마이크에서 조금 떨어져 주세요.', mark: '마커', stop: '끝내기',
      keys: 'Ctrl+Alt+R 녹음·끝내기 · Ctrl+Alt+P 일시정지 · Ctrl+Alt+M 마커 (창을 내려도 돼요)',
      library: '녹음 목록', openFolder: '폴더 열기', none: '아직 녹음한 파일이 없어요', settings: '녹음 설정', mic: '마이크', format: '저장 형식', quality: '음질',
      channels: '채널', mono: '모노', stereo: '스테레오', nr: '잡음 줄이기', nrSub: '에어컨·컴퓨터 소음을 줄여요', ec: '메아리 줄이기', ecSub: '스피커 소리가 다시 들어갈 때',
      agc: '자동 음량', agcSub: '작은 목소리를 키워요 (음악 녹음엔 끄기)', language: '언어 · Language', defMic: '기본 마이크', micN: '마이크 ',
      m4aHint: '휴대폰·컴퓨터 어디서나 재생되는 작은 파일이에요. 1분에 약 {s}.', wavHint: '압축하지 않은 원음이에요. 1분에 약 {s}로 커요.',
      savedTo: '저장 위치: ', saved: '저장했어요', noMic: '마이크를 쓸 수 없어요: ', denied: '마이크 사용을 허락해 주세요.', writeErr: '파일 저장 중 문제가 생겨 녹음을 멈췄어요: ',
      play: '재생', open: '열기', show: '폴더에서 보기', markers: '마커 {n}개', markAdded: '마커 추가', browserMode: '브라우저에서 열었어요. 녹음이 끝나면 내려받기로 저장하세요.', download: '내려받기'
    },
    en: {
      appName: 'Hong Life Voice Recorder', ready: 'Ready', recording: 'Recording', paused: 'Paused', saving: 'Saving', waveHint: 'Your sound wave shows up here when you record',
      tooLoud: 'Too loud. Move a little away from the mic.', mark: 'Marker', stop: 'Stop',
      keys: 'Ctrl+Alt+R record/stop · Ctrl+Alt+P pause · Ctrl+Alt+M marker (works with the window minimized)',
      library: 'Recordings', openFolder: 'Open folder', none: 'No recordings yet', settings: 'Recording settings', mic: 'Microphone', format: 'File format', quality: 'Quality',
      channels: 'Channels', mono: 'Mono', stereo: 'Stereo', nr: 'Noise reduction', nrSub: 'Cuts fan and computer hum', ec: 'Echo reduction', ecSub: 'When speaker sound leaks back in',
      agc: 'Auto volume', agcSub: 'Boosts quiet voices (turn off for music)', language: 'Language · 언어', defMic: 'Default microphone', micN: 'Microphone ',
      m4aHint: 'Small files that play on any phone or computer. About {s} per minute.', wavHint: 'Uncompressed original sound. About {s} per minute.',
      savedTo: 'Saved to: ', saved: 'Saved', noMic: "Can't use the microphone: ", denied: 'Please allow microphone access.', writeErr: 'Recording stopped because the file could not be saved: ',
      play: 'Play', open: 'Open', show: 'Show in folder', markers: '{n} markers', markAdded: 'Marker added', browserMode: 'Opened in a browser. Use Download after recording.', download: 'Download'
    }
  };
  var S = { lang: '', mic: '', fmt: 'm4a', kbps: 128, ch: 1, nr: true, ec: false, agc: false };
  try { var sv = JSON.parse(localStorage.getItem('hlvr-v1') || '{}'); for (var k in sv) S[k] = sv[k]; } catch (e) {}
  if (S.fmt !== 'wav') S.fmt = 'm4a'; if ([96, 128, 192].indexOf(+S.kbps) < 0) S.kbps = 128;
  function persist() { try { localStorage.setItem('hlvr-v1', JSON.stringify(S)); } catch (e) {} }
  function lang() { return S.lang || (/^ko/i.test(navigator.language || '') ? 'ko' : 'en'); }
  function L(k) { var d = W[lang()] || W.ko; return d[k] != null ? d[k] : W.ko[k]; }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  var tt; function toast(m, ms) { var t = $('toast'); t.textContent = m; t.hidden = false; clearTimeout(tt); tt = setTimeout(function () { t.hidden = true; }, ms || 3200); }
  function mmss(s) { s = Math.max(0, s || 0); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = Math.floor(s % 60), p = function (n) { return (n < 10 ? '0' : '') + n; }; return (h ? h + ':' + p(m) : p(m)) + ':' + p(x); }
  function mb(b) { return b >= 1e9 ? (b / 1e9).toFixed(2) + ' GB' : b >= 1e6 ? (b / 1e6).toFixed(1) + ' MB' : Math.max(1, Math.round(b / 1e3)) + ' KB'; }
  function stamp() { var d = new Date(), p = function (n) { return (n < 10 ? '0' : '') + n; }; return d.getFullYear() + '-' + p(d.getMonth() + 1) + '-' + p(d.getDate()) + '_' + p(d.getHours()) + p(d.getMinutes()) + p(d.getSeconds()); }

  /* ---------- settings sheet ---------- */
  function openSheet(on) { $('sheet').hidden = !on; $('sheetBg').hidden = !on; $('setBtn').setAttribute('aria-expanded', String(on)); if (on) listMics(); }
  $('setBtn').addEventListener('click', function () { openSheet(true); });
  $('sheetClose').addEventListener('click', function () { openSheet(false); });
  $('sheetBg').addEventListener('click', function () { openSheet(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') openSheet(false); });
  function segBind(id, key, num) {
    var el = $(id);
    el.addEventListener('click', function (e) { var b = e.target.closest('button[data-v]'); if (!b || rec.on) return; S[key] = num ? +b.dataset.v : b.dataset.v; persist(); syncSettings(); });
  }
  segBind('fmtSeg', 'fmt'); segBind('kbpsSeg', 'kbps', true); segBind('chSeg', 'ch', true);
  ['nr', 'ec', 'agc'].forEach(function (k) { $(k).addEventListener('change', function () { S[k] = this.checked; persist(); }); });
  $('micSel').addEventListener('change', function () { S.mic = this.value; persist(); });
  $('lang').addEventListener('change', function () { S.lang = this.value; persist(); i18n(); });
  function syncSettings() {
    [['fmtSeg', 'fmt'], ['kbpsSeg', 'kbps'], ['chSeg', 'ch']].forEach(function (x) {
      $(x[0]).querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', String(String(S[x[1]]) === b.dataset.v)); });
    });
    $('kbpsGrp').hidden = S.fmt !== 'm4a';
    var perMin = S.fmt === 'm4a' ? S.kbps * 1000 / 8 * 60 : 48000 * 2 * S.ch * 60;
    $('fmtHint').textContent = L(S.fmt === 'm4a' ? 'm4aHint' : 'wavHint').replace('{s}', mb(perMin));
    $('fmtLabel').textContent = S.fmt === 'm4a' ? 'M4A · ' + S.kbps + 'kbps · ' + (S.ch > 1 ? 'Stereo' : 'Mono') : 'WAV · ' + (S.ch > 1 ? 'Stereo' : 'Mono');
    $('nr').checked = S.nr; $('ec').checked = S.ec; $('agc').checked = S.agc; $('lang').value = S.lang;
  }
  async function listMics() {
    var sel = $('micSel'); sel.innerHTML = '<option value="">' + esc(L('defMic')) + '</option>';
    try {
      var ds = await navigator.mediaDevices.enumerateDevices();
      ds.filter(function (d) { return d.kind === 'audioinput' && d.deviceId && d.deviceId !== 'default'; }).forEach(function (d, i) {
        var o = document.createElement('option'); o.value = d.deviceId; o.textContent = d.label || (L('micN') + (i + 1)); sel.appendChild(o);
      });
    } catch (e) {}
    sel.value = S.mic; if (sel.value !== S.mic) sel.value = '';
  }

  /* ---------- waveform & meter ---------- */
  var cv = $('wave'), cx = cv.getContext('2d'), cols = [], COLW = 3, GAP = 2;
  function sizeCanvas() { var r = cv.getBoundingClientRect(), d = window.devicePixelRatio || 1; cv.width = Math.round(r.width * d); cv.height = Math.round(r.height * d); draw(); }
  window.addEventListener('resize', sizeCanvas);
  function css(v) { return getComputedStyle(document.documentElement).getPropertyValue(v).trim(); }
  function draw() {
    var d = window.devicePixelRatio || 1, w = cv.width, h = cv.height, step = (COLW + GAP) * d, n = Math.floor(w / step);
    cx.clearRect(0, 0, w, h);
    var mid = h / 2, c1 = css('--wave'), c2 = css('--wave2');
    cx.fillStyle = c2; cx.fillRect(0, mid - d * 0.5, w, d);
    var start = Math.max(0, cols.length - n);
    for (var i = start; i < cols.length; i++) {
      var x = w - (cols.length - i) * step, v = cols[i], bh = Math.max(2 * d, v.p * (h * 0.86));
      cx.fillStyle = v.m ? css('--rec') : (v.pause ? c2 : c1);
      var r = Math.min(COLW * d / 2, bh / 2);
      roundRect(x, mid - bh / 2, COLW * d, bh, r);
    }
  }
  function roundRect(x, y, w, h, r) { cx.beginPath(); cx.moveTo(x + r, y); cx.arcTo(x + w, y, x + w, y + h, r); cx.arcTo(x + w, y + h, x, y + h, r); cx.arcTo(x, y + h, x, y, r); cx.arcTo(x, y, x + w, y, r); cx.closePath(); cx.fill(); }

  /* ---------- recording ---------- */
  var rec = { on: false, paused: false, ctx: null, stream: null, node: null, an: null, mr: null, mime: '', id: null, samples: 0, rate: 48000, ch: 1, bytes: 0,
    q: Promise.resolve(), failed: false, marks: [], mem: [], name: '', raf: 0, peakHold: 0, peakT: 0, colAcc: 0, colPeak: 0, markFlag: false, endResolve: null, seq: 0 };

  function setState(s) { document.body.dataset.st = s; $('state').querySelector('span').textContent = L(s === 'rec' ? 'recording' : s === 'pause' ? 'paused' : s === 'saving' ? 'saving' : 'ready'); }
  function elapsed() { return rec.samples / rec.rate; }
  function tick() {
    var s = elapsed(); $('clock').innerHTML = mmss(s) + '<small>.' + Math.floor((s % 1) * 10) + '</small>';
  }
  function meterLoop() {
    if (!rec.an) return;
    var a = rec.an, buf = new Float32Array(a.fftSize); a.getFloatTimeDomainData(buf);
    var pk = 0, sum = 0; for (var i = 0; i < buf.length; i++) { var v = Math.abs(buf[i]); if (v > pk) pk = v; sum += buf[i] * buf[i]; }
    var rms = Math.sqrt(sum / buf.length), db = 20 * Math.log10(Math.max(rms, 1e-6)), pdb = 20 * Math.log10(Math.max(pk, 1e-6));
    var pos = function (x) { return Math.max(0, Math.min(1, (x + 60) / 60)); };
    var bar = $('mfill'); bar.style.width = (pos(db + 6) * 100) + '%'; bar.parentNode.style.setProperty('--mw', bar.parentNode.clientWidth + 'px');
    var now = performance.now(); if (pdb > rec.peakHold || now - rec.peakT > 1200) { rec.peakHold = pdb; rec.peakT = now; }
    $('mpeak').style.left = 'calc(' + (pos(rec.peakHold) * 100) + '% - 1px)';
    if (pk > 0.985) { $('clipwarn').hidden = false; clearTimeout(rec.clipT); rec.clipT = setTimeout(function () { $('clipwarn').hidden = true; }, 2500); }
    if (rec.on) tick();
    rec.raf = requestAnimationFrame(meterLoop);
  }
  function addCols(pcm) {
    var ch0 = pcm[0], per = Math.round(rec.rate * 0.05);
    for (var i = 0; i < ch0.length; i++) {
      var v = Math.abs(ch0[i]); if (v > rec.colPeak) rec.colPeak = v;
      if (++rec.colAcc >= per) { cols.push({ p: Math.min(1, Math.pow(rec.colPeak, 0.6)), m: rec.markFlag }); rec.markFlag = false; rec.colAcc = 0; rec.colPeak = 0; }
    }
    if (cols.length > 4000) cols.splice(0, cols.length - 3000);
    draw();
  }

  function write(bytes) {
    rec.bytes += bytes.size != null ? bytes.size : bytes.length;
    if (!inv) { rec.mem.push(bytes); return; }
    rec.q = rec.q.then(function () {
      if (rec.failed) return;
      return (bytes instanceof Blob ? bytes.arrayBuffer().then(function (ab) { return new Uint8Array(ab); }) : Promise.resolve(bytes))
        .then(function (u8) { return inv('rec_chunk', u8, { headers: { 'x-rec-id': rec.id } }); });
    }).catch(function (e) {
      if (rec.failed) return; rec.failed = true; toast(L('writeErr') + (e && e.message || e), 7000); stop();
    });
  }
  function toWav16(pcm) {
    var n = pcm[0].length, ch = pcm.length, out = new Uint8Array(n * ch * 2), dv = new DataView(out.buffer), o = 0;
    for (var i = 0; i < n; i++) for (var c = 0; c < ch; c++) { var s = pcm[c][i]; s = s < -1 ? -1 : s > 1 ? 1 : s; dv.setInt16(o, s < 0 ? s * 32768 : s * 32767, true); o += 2; }
    return out;
  }
  function onPcm(d) {
    if (d.pcm) {
      if (!rec.paused) {
        rec.samples += d.pcm[0].length; addCols(d.pcm);
        if (S.fmt === 'wav') write(toWav16(d.pcm));
      }
    }
    if (d.end) {
      if (S.fmt === 'wav') { if (rec.endResolve) rec.endResolve(); }
      else if (rec.mr && rec.mr.state !== 'inactive') rec.mr.stop(); else if (rec.endResolve) rec.endResolve();
    }
  }
  function wavHeader(rate, ch) {
    var b = new ArrayBuffer(44), v = new DataView(b), w = function (o, s) { for (var i = 0; i < s.length; i++) v.setUint8(o + i, s.charCodeAt(i)); };
    w(0, 'RIFF'); v.setUint32(4, 36, true); w(8, 'WAVE'); w(12, 'fmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, ch, true);
    v.setUint32(24, rate, true); v.setUint32(28, rate * ch * 2, true); v.setUint16(32, ch * 2, true); v.setUint16(34, 16, true); w(36, 'data'); v.setUint32(40, 0, true);
    return new Uint8Array(b);
  }

  async function start() {
    if (rec.on) return;
    var c = { channelCount: S.ch, noiseSuppression: S.nr, echoCancellation: S.ec, autoGainControl: S.agc };
    if (S.mic) c.deviceId = { exact: S.mic };
    try { rec.stream = await navigator.mediaDevices.getUserMedia({ audio: c }); }
    catch (e) {
      if (S.mic) { try { delete c.deviceId; rec.stream = await navigator.mediaDevices.getUserMedia({ audio: c }); } catch (e2) { e = e2; } }
      if (!rec.stream) { toast(e && e.name === 'NotAllowedError' ? L('denied') : L('noMic') + (e && e.message || e), 6000); return; }
    }
    try {
      rec.ctx = new (window.AudioContext || window.webkitAudioContext)();
      await rec.ctx.audioWorklet.addModule('worklet.js');
      rec.rate = rec.ctx.sampleRate; rec.ch = S.ch;
      var src = rec.ctx.createMediaStreamSource(rec.stream);
      rec.an = rec.ctx.createAnalyser(); rec.an.fftSize = 2048; src.connect(rec.an);
      rec.node = new AudioWorkletNode(rec.ctx, 'rec-proc', { channelCount: S.ch, channelCountMode: 'explicit', processorOptions: { channels: S.ch } });
      src.connect(rec.node);
      var mute = rec.ctx.createGain(); mute.gain.value = 0; rec.node.connect(mute); mute.connect(rec.ctx.destination);
      rec.node.port.onmessage = function (e) { onPcm(e.data); };
    } catch (e) { toast(L('noMic') + (e && e.message || e), 6000); cleanup(); return; }

    rec.samples = 0; rec.bytes = 0; rec.failed = false; rec.marks = []; rec.mem = []; rec.seq = 0; rec.q = Promise.resolve(); cols = [];
    var ext = S.fmt;
    rec.mr = null;
    if (S.fmt === 'm4a') {
      var types = ['audio/mp4;codecs=mp4a.40.2', 'audio/mp4', 'audio/webm;codecs=opus', 'audio/webm'], mt = '';
      for (var ti = 0; ti < types.length; ti++) { try { if (MediaRecorder.isTypeSupported(types[ti])) { mt = types[ti]; break; } } catch (e) {} }
      try { rec.mr = new MediaRecorder(rec.stream, { mimeType: mt, audioBitsPerSecond: S.kbps * 1000 }); }
      catch (e) { toast(L('noMic') + (e && e.message || e), 6000); cleanup(); return; }
      rec.mime = (rec.mr.mimeType || mt || 'audio/webm').split(';')[0];
      ext = /mp4/.test(rec.mime) ? 'm4a' : 'webm';
      rec.mr.ondataavailable = function (e) { if (e.data && e.data.size && !rec.failed) write(e.data); };
      rec.mr.onstop = function () { if (rec.endResolve) rec.endResolve(); };
    }
    rec.name = (lang() === 'ko' ? '녹음_' : 'Recording_') + stamp() + '.' + ext;
    if (inv) {
      try { rec.id = await inv('rec_begin', { name: rec.name }); }
      catch (e) { toast(L('writeErr') + (e && e.message || e), 7000); cleanup(); return; }
    }
    if (S.fmt === 'wav') write(wavHeader(rec.rate, rec.ch));
    rec.on = true; rec.paused = false;
    rec.node.port.postMessage('on');
    if (rec.mr) rec.mr.start(1000);
    $('waveHint').hidden = true; $('markBtn').disabled = false; $('stopBtn').disabled = false; $('marks').hidden = true; $('marks').innerHTML = '';
    setState('rec'); cancelAnimationFrame(rec.raf); meterLoop();
  }
  function pauseToggle() {
    if (!rec.on) return;
    rec.paused = !rec.paused;
    rec.node.port.postMessage(rec.paused ? 'off' : 'on');
    if (rec.mr) { try { if (rec.paused) rec.mr.pause(); else rec.mr.resume(); } catch (e) {} }
    if (rec.paused) cols.push({ p: 0, pause: true });
    setState(rec.paused ? 'pause' : 'rec');
  }
  function addMark() {
    if (!rec.on) return;
    var t = elapsed(); rec.marks.push(t); rec.markFlag = true;
    var m = $('marks'); m.hidden = false;
    var s = document.createElement('span'); s.innerHTML = '<svg viewBox="0 0 24 24" style="width:12px;height:12px"><path d="M6 3.5h12v17l-6-4-6 4z" class="fill"/></svg>' + mmss(t); m.appendChild(s);
    toast(L('markAdded') + ' · ' + mmss(t), 1400);
  }
  function cleanup() {
    try { rec.stream && rec.stream.getTracks().forEach(function (t) { t.stop(); }); } catch (e) {}
    try { rec.ctx && rec.ctx.close(); } catch (e) {}
    rec.stream = null; rec.ctx = null; rec.node = null; rec.an = null; cancelAnimationFrame(rec.raf);
    $('mfill').style.width = '0'; $('mpeak').style.left = '0'; $('clipwarn').hidden = true; clearTimeout(rec.clipT);
  }
  var stopping = false;
  async function stop() {
    if (!rec.on || stopping) return;
    stopping = true; setState('saving');
    var ended = new Promise(function (res) { rec.endResolve = res; setTimeout(res, 4000); });
    if (rec.mr && rec.mr.state === 'paused') { try { rec.mr.resume(); } catch (e) {} }
    rec.paused = false;
    rec.node.port.postMessage('off'); rec.node.port.postMessage('flush');
    await ended; rec.endResolve = null;
    rec.on = false; cleanup();
    var dur = elapsed(), item = { name: rec.name, dur: dur, size: rec.bytes, marks: rec.marks.slice(), at: Date.now() };
    try {
      if (inv) {
        await rec.q;
        item.path = await inv('rec_end', { id: rec.id, wav: S.fmt === 'wav' });
        item.name = item.path.split(/[\\/]/).pop();
        if (item.marks.length) {
          var txt = item.marks.map(function (t, i) { return (i + 1) + '\t' + mmss(t) + '.' + Math.floor((t % 1) * 10); }).join('\n') + '\n';
          await inv('write_markers', { path: item.path, text: txt }).catch(function () {});
        }
        toast(L('saved') + ' · ' + item.name, 3500);
        await loadList();
      } else {
        if (S.fmt === 'wav') { var all = rec.mem, h = all[0], dv = new DataView(h.buffer); dv.setUint32(4, 36 + rec.bytes - 44, true); dv.setUint32(40, rec.bytes - 44, true); }
        item.url = URL.createObjectURL(new Blob(rec.mem, { type: S.fmt === 'wav' ? 'audio/wav' : rec.mime })); rec.mem = [];
        session.unshift(item); renderList(session);
      }
    } catch (e) { toast(L('writeErr') + (e && e.message || e), 7000); }
    setState('ready'); $('markBtn').disabled = true; $('stopBtn').disabled = true; stopping = false;
  }
  $('recBtn').addEventListener('click', function () { if (!rec.on) start(); else pauseToggle(); });
  $('stopBtn').addEventListener('click', stop);
  $('markBtn').addEventListener('click', addMark);
  document.addEventListener('keydown', function (e) {
    if (/INPUT|SELECT|TEXTAREA/.test(e.target.tagName) || !$('sheet').hidden) return;
    if (e.code === 'Space') { e.preventDefault(); $('recBtn').click(); }
    else if (e.key.toLowerCase() === 'm' && rec.on) addMark();
    else if (e.key === 'Enter' && rec.on) stop();
  });
  if (TA && TA.event) TA.event.listen('hotkey', function (e) {
    var k = e.payload; if (k === 'toggle') { if (rec.on) stop(); else start(); } else if (k === 'pause') pauseToggle(); else if (k === 'mark') addMark();
  });

  /* ---------- library ---------- */
  var session = [], player = $('player'), playing = null;
  function renderList(items) {
    var ul = $('list'); ul.innerHTML = ''; $('empty').hidden = items.length > 0;
    items.forEach(function (it) {
      var li = document.createElement('li'); li.dataset.key = it.path || it.url;
      var ext = (it.name.split('.').pop() || '').toUpperCase();
      var marks = it.marks && it.marks.length ? ' · ' + L('markers').replace('{n}', it.marks.length) : '';
      li.innerHTML = '<button class="pl" type="button" aria-label="' + esc(L('play')) + '"><svg viewBox="0 0 24 24" class="pp"><path d="M8 5.5v13l10.5-6.5z"/></svg><svg viewBox="0 0 24 24" class="ps"><path d="M7.5 5.5h3v13h-3zM13.5 5.5h3v13h-3z"/></svg></button>'
        + '<div class="it"><b>' + esc(it.name) + '</b><small><span class="badge">' + esc(ext) + '</span><span class="d">' + (it.dur ? mmss(it.dur) : '') + '</span><span>' + mb(it.size || 0) + '</span><span>' + esc(new Date(it.at).toLocaleString(lang() === 'ko' ? 'ko-KR' : 'en-US', { month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit' })) + marks + '</span></small><div class="prog"><i></i></div></div>'
        + '<div class="acts">' + (inv ? '<button type="button" data-a="open" title="' + esc(L('open')) + '"><svg viewBox="0 0 24 24"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg></button><button type="button" data-a="show" title="' + esc(L('show')) + '"><svg viewBox="0 0 24 24"><path d="M3.5 7.5a2 2 0 0 1 2-2h4l2 2h7a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2z"/></svg></button>'
          : '<a href="' + it.url + '" download="' + esc(it.name) + '" title="' + esc(L('download')) + '" style="display:grid;place-items:center;width:34px;height:34px;color:var(--acc)"><svg viewBox="0 0 24 24"><path d="M12 4v11M7 10.5l5 5 5-5M5 19.5h14"/></svg></a>') + '</div>';
      ul.appendChild(li);
      var src = it.url || (TA ? TA.core.convertFileSrc(it.path) : '');
      li.querySelector('.pl').addEventListener('click', function () { togglePlay(li, src); });
      li.querySelector('.prog').addEventListener('click', function (e) { if (playing !== li || !player.duration) return; var r = this.getBoundingClientRect(); player.currentTime = (e.clientX - r.left) / r.width * player.duration; });
      li.querySelectorAll('[data-a]').forEach(function (b) { b.addEventListener('click', function () { inv(b.dataset.a === 'open' ? 'open_file' : 'reveal', { path: it.path }).catch(function (e) { toast(String(e)); }); }); });
      if (!it.dur && src) { var a = new Audio(); a.preload = 'metadata'; a.src = src; a.onloadedmetadata = function () { if (isFinite(a.duration)) li.querySelector('.d').textContent = mmss(a.duration); }; }
    });
  }
  function togglePlay(li, src) {
    if (playing === li) { if (player.paused) player.play(); else player.pause(); return; }
    if (playing) { playing.classList.remove('on'); playing.querySelector('.prog i').style.width = '0'; }
    playing = li; player.src = src; player.play().catch(function () {}); li.classList.add('on');
  }
  player.addEventListener('timeupdate', function () { if (playing && player.duration) playing.querySelector('.prog i').style.width = (player.currentTime / player.duration * 100) + '%'; });
  player.addEventListener('pause', function () { if (playing) playing.classList.remove('on'); });
  player.addEventListener('play', function () { if (playing) playing.classList.add('on'); });
  player.addEventListener('ended', function () { if (playing) { playing.classList.remove('on'); playing.querySelector('.prog i').style.width = '0'; } });
  async function loadList() {
    if (!inv) { renderList(session); return; }
    try {
      var rows = await inv('list_recs'), meta = {};
      try { meta = JSON.parse(localStorage.getItem('hlvr-marks') || '{}'); } catch (e) {}
      renderList(rows.map(function (r) { return { path: r.path, name: r.name, size: r.size, at: r.mtime * 1000, marks: r.marks ? new Array(r.marks) : [] }; }));
    } catch (e) { renderList([]); }
  }
  $('folderBtn').addEventListener('click', function () { if (!inv) { toast(L('browserMode'), 4500); return; } inv('reveal', { path: null }).catch(function (e) { toast(String(e)); }); });

  /* ---------- init ---------- */
  function i18n() {
    document.documentElement.lang = lang(); document.title = L('appName');
    document.querySelectorAll('[data-t]').forEach(function (el) { el.textContent = L(el.getAttribute('data-t')); });
    setState(rec.on ? (rec.paused ? 'pause' : 'rec') : 'ready'); syncSettings();
    if (inv) inv('rec_dir').then(function (d) { $('where').textContent = L('savedTo') + d; }).catch(function () {}); else $('folderBtn').hidden = true;
    loadList();
  }
  setState('ready'); i18n(); sizeCanvas(); tick();
})();
