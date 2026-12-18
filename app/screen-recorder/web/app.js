(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var T = window.__TAURI__ || null;
  var inv = T && T.core && T.core.invoke ? T.core.invoke : null;
  var md = navigator.mediaDevices;

  var I18N = {
    ko: {
      appName: '홍라이프 화면 녹화', ready: '녹화할 준비가 됐어요', start: '녹화 시작', pause: '일시정지', resume: '이어서 녹화', stop: '끝내기',
      hotkeys: '녹화 중 단축키: Ctrl+Alt+R 끝내기 · Ctrl+Alt+P 일시정지', options: '녹화 설정',
      sysAudio: '화면 소리 함께 녹음 (시스템·탭 소리)', micAudio: '마이크(내 목소리) 함께 녹음', res: '해상도', resOrig: '원래 크기', fps: '초당 프레임', fmt: '저장 형식',
      countdown: '시작 전 3초 세기', hideWin: '녹화가 시작되면 이 창 내리기', saved: '저장한 영상', openFolder: '폴더 열기', none: '아직 녹화한 영상이 없어요.',
      privacy: '녹화 영상은 인터넷으로 보내지 않고 이 컴퓨터에만 저장돼요.', recording: '● 녹화 중', paused: '일시정지', done: '저장했어요',
      open: '열기', show: '폴더에서 보기', download: '내려받기', defMic: '기본 마이크', mic: '마이크',
      cancelled: '화면 선택을 취소했어요.', noScreen: '화면을 가져오지 못했어요: ', noMic: '마이크를 쓸 수 없어 화면만 녹화해요.',
      noSys: '화면 소리는 ‘전체 화면’을 고르고 ‘시스템 오디오 공유’를 켰을 때만 녹음돼요.', writeErr: '파일 저장 중 문제가 생겨 녹화를 멈췄어요: ',
      savedTo: '저장 위치: ', notSupported: '이 컴퓨터에서는 화면 녹화를 쓸 수 없어요. 윈도우 10·11 또는 최신 맥OS에서 실행해 주세요.',
      browserMode: '브라우저에서 열었어요. 녹화가 끝나면 내려받기 버튼으로 저장하세요.', recommended: ' (추천)'
    },
    en: {
      appName: 'Hong Life Screen Recorder', ready: 'Ready to record', start: 'Start recording', pause: 'Pause', resume: 'Resume', stop: 'Stop',
      hotkeys: 'While recording: Ctrl+Alt+R to stop · Ctrl+Alt+P to pause', options: 'Recording options',
      sysAudio: 'Record screen sound (system or tab audio)', micAudio: 'Record microphone (your voice)', res: 'Resolution', resOrig: 'Original', fps: 'Frames per second', fmt: 'File format',
      countdown: '3-second countdown', hideWin: 'Minimize this window when recording starts', saved: 'Saved recordings', openFolder: 'Open folder', none: 'No recordings yet.',
      privacy: 'Recordings are never uploaded. They stay on this computer.', recording: '● Recording', paused: 'Paused', done: 'Saved',
      open: 'Open', show: 'Show in folder', download: 'Download', defMic: 'Default microphone', mic: 'Microphone',
      cancelled: 'Screen selection was cancelled.', noScreen: 'Could not capture the screen: ', noMic: 'Microphone unavailable. Recording the screen only.',
      noSys: 'Screen sound is recorded only when you pick “Entire screen” and turn on “Share system audio”.', writeErr: 'Recording stopped because the file could not be saved: ',
      savedTo: 'Saved to: ', notSupported: 'Screen recording is not available on this computer. Use Windows 10/11 or a recent macOS.',
      browserMode: 'Opened in a browser. Use the Download button after recording.', recommended: ' (recommended)'
    }
  };

  var sessionFiles = [];
  var SKEY = 'hlsr-v1';
  var S = { lang: '', sys: true, mic: false, micId: '', res: '0', fps: '30', fmt: '', cd: true, hide: true, files: [] };
  try { var raw = localStorage.getItem(SKEY); if (raw) { var o = JSON.parse(raw); for (var k in o) S[k] = o[k]; } } catch (e) {}
  function persist() { try { localStorage.setItem(SKEY, JSON.stringify(S)); } catch (e) {} }

  function lang() { return S.lang || (/^ko/i.test(navigator.language || '') ? 'ko' : 'en'); }
  function L(k) { return (I18N[lang()] || I18N.ko)[k] || I18N.ko[k] || k; }
  function i18n() {
    document.documentElement.lang = lang();
    document.querySelectorAll('[data-t]').forEach(function (el) { el.textContent = L(el.getAttribute('data-t')); });
    document.title = L('appName');
    if (!rec) $('st').textContent = L('ready');
    $('pause').textContent = rec && rec.state === 'paused' ? L('resume') : L('pause');
    fillFormats(); renderList();
  }

  var toastT = null;
  function toast(msg, ms) {
    var t = $('toast'); t.textContent = msg; t.hidden = false;
    clearTimeout(toastT); toastT = setTimeout(function () { t.hidden = true; }, ms || 3500);
  }
  function fmtTime(s) {
    s = Math.max(0, Math.floor(s || 0)); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60;
    var p = function (n) { return (n < 10 ? '0' : '') + n; };
    return (h ? h + ':' + p(m) : p(m)) + ':' + p(x);
  }
  function fmtBytes(b) {
    if (!b) return '0 B';
    var u = ['B', 'KB', 'MB', 'GB'], i = Math.min(3, Math.floor(Math.log(b) / Math.log(1024)));
    return (b / Math.pow(1024, i)).toFixed(i >= 2 ? 1 : 0) + ' ' + u[i];
  }
  function stamp() {
    var d = new Date(), p = function (n) { return (n < 10 ? '0' : '') + n; };
    return d.getFullYear() + '-' + p(d.getMonth() + 1) + '-' + p(d.getDate()) + '_' + p(d.getHours()) + p(d.getMinutes()) + p(d.getSeconds());
  }

  // ---------- formats ----------
  var FORMATS = [
    ['video/mp4;codecs=avc1.640028,mp4a.40.2', 'MP4 (H.264 · AAC)'],
    ['video/mp4;codecs=avc1,opus', 'MP4 (H.264 · Opus)'],
    ['video/mp4', 'MP4'],
    ['video/webm;codecs=vp9,opus', 'WEBM (VP9)'],
    ['video/webm;codecs=vp8,opus', 'WEBM (VP8)'],
    ['video/webm', 'WEBM']
  ];
  function supported() {
    if (!window.MediaRecorder) return [];
    var seenMp4 = false, seenWebm = false;
    return FORMATS.filter(function (f) {
      var ok = false; try { ok = MediaRecorder.isTypeSupported(f[0]); } catch (e) {}
      if (!ok) return false;
      var mp4 = /mp4/.test(f[0]);
      if (mp4 && seenMp4) return false; if (!mp4 && seenWebm) return false;
      if (mp4) seenMp4 = true; else seenWebm = true; return true;
    });
  }
  function fillFormats() {
    var sel = $('fmt'), list = supported(); sel.innerHTML = '';
    list.forEach(function (f, i) {
      var o = document.createElement('option'); o.value = f[0]; o.textContent = f[1] + (i === 0 ? L('recommended') : ''); sel.appendChild(o);
    });
    if (S.fmt && list.some(function (f) { return f[0] === S.fmt; })) sel.value = S.fmt;
  }

  // ---------- settings UI ----------
  function loadUI() {
    $('lang').value = S.lang; $('sys').checked = S.sys; $('mic').checked = S.mic; $('res').value = S.res; $('fps').value = S.fps;
    $('cd').checked = S.cd; $('hide').checked = S.hide; $('micf').hidden = !S.mic;
    if (!inv) $('hide').closest('label').hidden = true;
  }
  $('lang').addEventListener('change', function () { S.lang = this.value; persist(); i18n(); });
  ['sys', 'cd', 'hide'].forEach(function (id) { $(id).addEventListener('change', function () { S[id] = this.checked; persist(); }); });
  ['res', 'fps', 'fmt'].forEach(function (id) { $(id).addEventListener('change', function () { S[id] = this.value; persist(); }); });
  $('micsel').addEventListener('change', function () { S.micId = this.value; persist(); });
  $('mic').addEventListener('change', function () { S.mic = this.checked; persist(); $('micf').hidden = !this.checked; if (this.checked) listMics(); });
  async function listMics() {
    var sel = $('micsel'); sel.innerHTML = '';
    var o0 = document.createElement('option'); o0.value = ''; o0.textContent = L('defMic'); sel.appendChild(o0);
    if (!md || !md.enumerateDevices) return;
    try {
      var ds = await md.enumerateDevices();
      ds.filter(function (d) { return d.kind === 'audioinput' && d.deviceId && d.deviceId !== 'default'; }).forEach(function (d, i) {
        var o = document.createElement('option'); o.value = d.deviceId; o.textContent = d.label || (L('mic') + ' ' + (i + 1)); sel.appendChild(o);
      });
      if (S.micId) sel.value = S.micId;
    } catch (e) {}
  }

  // ---------- recording ----------
  var rec = null, streams = [], ac = null, an = null, t0 = 0, acc = 0, timer = null, raf = null, bytes = 0, mime = '';
  var recId = null, writeQ = Promise.resolve(), writeFailed = false, memChunks = [], fileName = '';

  function tick() {
    var s = acc + (rec && rec.state === 'recording' ? (performance.now() - t0) / 1000 : 0);
    $('clock').textContent = fmtTime(s);
    $('st').textContent = (rec && rec.state === 'paused' ? L('paused') : L('recording')) + ' · ' + fmtBytes(bytes);
  }
  function level() {
    var cv = $('lv'), c = cv.getContext('2d'); c.clearRect(0, 0, cv.width, cv.height);
    if (an) {
      var d = new Uint8Array(an.fftSize); an.getByteTimeDomainData(d); var m = 0;
      for (var i = 0; i < d.length; i++) m = Math.max(m, Math.abs(d[i] - 128));
      c.fillStyle = getComputedStyle(document.documentElement).getPropertyValue('--acc') || '#4F46E5';
      c.fillRect(0, 0, cv.width * Math.min(1, m / 90), cv.height);
    }
    raf = requestAnimationFrame(level);
  }
  function cleanup() {
    streams.forEach(function (s) { s.getTracks().forEach(function (t) { t.stop(); }); }); streams = [];
    if (ac) { try { ac.close(); } catch (e) {} ac = null; an = null; }
    cancelAnimationFrame(raf); clearInterval(timer);
    var cv = $('lv'); cv.getContext('2d').clearRect(0, 0, cv.width, cv.height);
    var lv = $('live'); lv.hidden = true; lv.srcObject = null;
  }
  function countdown(n) {
    return new Promise(function (res) {
      if (!n) { res(); return; }
      var d = $('cdov'), k = n; d.textContent = String(k); d.hidden = false;
      var iv = setInterval(function () { k--; if (k <= 0) { clearInterval(iv); d.hidden = true; res(); } else d.textContent = String(k); }, 1000);
    });
  }
  function write(blob) {
    if (!inv) { memChunks.push(blob); return; }
    writeQ = writeQ.then(function () {
      if (writeFailed) return;
      return blob.arrayBuffer().then(function (ab) {
        return inv('rec_chunk', new Uint8Array(ab), { headers: { 'x-rec-id': recId } });
      });
    }).catch(function (e) {
      if (writeFailed) return; writeFailed = true;
      toast(L('writeErr') + (e && e.message || e), 7000);
      if (rec && rec.state !== 'inactive') rec.stop();
    });
  }

  async function start() {
    if (rec) return;
    if (!md || !md.getDisplayMedia || !window.MediaRecorder) { toast(L('notSupported'), 6000); return; }
    var r = +$('res').value, fps = +$('fps').value;
    var vc = { frameRate: { ideal: fps, max: fps } };
    if (r) { vc.height = { max: r }; vc.width = { max: Math.round(r * 16 / 9) }; }
    var disp;
    try {
      disp = await md.getDisplayMedia({
        video: vc,
        audio: $('sys').checked ? { echoCancellation: false, noiseSuppression: false, autoGainControl: false } : false,
        selfBrowserSurface: 'exclude', surfaceSwitching: 'include', systemAudio: 'include'
      });
    } catch (e) {
      toast(e && e.name === 'NotAllowedError' ? L('cancelled') : L('noScreen') + (e && e.message || e), 5000); return;
    }
    streams.push(disp);
    var micS = null;
    if ($('mic').checked) {
      try { var id = $('micsel').value; micS = await md.getUserMedia({ audio: id ? { deviceId: { exact: id } } : true }); streams.push(micS); }
      catch (e) { toast(L('noMic'), 5000); }
    }
    var out = new MediaStream(disp.getVideoTracks()), aT = disp.getAudioTracks();
    if (aT.length || micS) {
      try {
        ac = new (window.AudioContext || window.webkitAudioContext)(); await ac.resume();
        var dest = ac.createMediaStreamDestination(); an = ac.createAnalyser(); an.fftSize = 1024;
        if (aT.length) { var s1 = ac.createMediaStreamSource(new MediaStream(aT)); s1.connect(dest); s1.connect(an); }
        if (micS) { var s2 = ac.createMediaStreamSource(micS); s2.connect(dest); s2.connect(an); }
        dest.stream.getAudioTracks().forEach(function (t) { out.addTrack(t); });
      } catch (e) { aT.forEach(function (t) { out.addTrack(t); }); }
    }
    if ($('sys').checked && !aT.length) toast(L('noSys'), 5000);
    disp.getVideoTracks()[0].addEventListener('ended', function () { if (rec && rec.state !== 'inactive') rec.stop(); });

    var lv = $('live'); lv.srcObject = disp; lv.hidden = false; lv.play().catch(function () {});
    await countdown($('cd').checked ? 3 : 0);

    mime = $('fmt').value || '';
    var px = r || 1080;
    var vbps = Math.round(Math.min(12e6, Math.max(1.2e6, px * px * 16 / 9 * fps * 0.08)));
    try { rec = new MediaRecorder(out, { mimeType: mime, videoBitsPerSecond: vbps, audioBitsPerSecond: 128000 }); }
    catch (e) { rec = new MediaRecorder(out); }
    mime = (rec.mimeType || mime || 'video/webm').split(';')[0];
    var ext = /mp4/.test(mime) ? 'mp4' : 'webm';
    fileName = (lang() === 'ko' ? '화면녹화_' : 'ScreenRecording_') + stamp() + '.' + ext;
    bytes = 0; acc = 0; memChunks = []; writeFailed = false; writeQ = Promise.resolve(); recId = null;
    if (inv) {
      try { recId = await inv('rec_begin', { name: fileName }); }
      catch (e) { toast(L('writeErr') + (e && e.message || e), 7000); rec = null; cleanup(); return; }
    }
    rec.ondataavailable = function (e) { if (e.data && e.data.size) { bytes += e.data.size; write(e.data); } };
    rec.onstop = finish;
    rec.onpause = function () { acc += (performance.now() - t0) / 1000; $('pause').textContent = L('resume'); tick(); };
    rec.onresume = function () { t0 = performance.now(); $('pause').textContent = L('pause'); };
    rec.start(1000); t0 = performance.now();
    timer = setInterval(tick, 250); level();
    $('rec').disabled = true; $('pause').disabled = false; $('stop').disabled = false;
    document.body.dataset.rec = '1';
    if (inv && $('hide').checked) setTimeout(function () { inv('win_hide').catch(function () {}); }, 250);
  }

  async function finish() {
    if (t0 && rec && $('pause').textContent !== L('resume')) acc += (performance.now() - t0) / 1000;
    t0 = 0; cleanup();
    $('rec').disabled = false; $('pause').disabled = true; $('stop').disabled = true; $('pause').textContent = L('pause');
    document.body.dataset.rec = 'done'; rec = null;
    $('clock').textContent = fmtTime(acc);
    var item = { name: fileName, dur: acc, size: bytes, at: Date.now() };
    if (inv) {
      inv('win_show').catch(function () {});
      try { await writeQ; item.path = await inv('rec_end', { id: recId }); item.name = item.path.split(/[\\/]/).pop(); }
      catch (e) { toast(L('writeErr') + (e && e.message || e), 7000); return; }
      S.files.unshift(item); S.files = S.files.slice(0, 30); persist();
      toast(L('savedTo') + item.path, 6000);
    } else {
      item.url = URL.createObjectURL(new Blob(memChunks, { type: mime })); memChunks = [];
      sessionFiles.unshift(item);
    }
    $('st').textContent = L('done') + ' · ' + fmtTime(acc) + ' · ' + fmtBytes(bytes);
    renderList();
  }

  function pauseToggle() { if (!rec) return; if (rec.state === 'recording') rec.pause(); else if (rec.state === 'paused') rec.resume(); }
  function stop() { if (rec && rec.state !== 'inactive') rec.stop(); }
  $('rec').addEventListener('click', start);
  $('pause').addEventListener('click', pauseToggle);
  $('stop').addEventListener('click', stop);
  if (T && T.event && T.event.listen) {
    T.event.listen('hotkey', function (e) { if (e.payload === 'stop') stop(); else if (e.payload === 'pause') pauseToggle(); });
  }

  // ---------- saved list ----------
  function renderList() {
    var ul = $('list'); ul.innerHTML = '';
    var items = inv ? S.files : sessionFiles;
    $('empty').hidden = items.length > 0;
    items.forEach(function (it) {
      var li = document.createElement('li');
      var nm = document.createElement('div'); nm.className = 'nm';
      var b = document.createElement('b'); b.textContent = it.name; nm.appendChild(b);
      var sm = document.createElement('small'); sm.textContent = new Date(it.at).toLocaleString(lang() === 'ko' ? 'ko-KR' : 'en-US') + ' · ' + fmtTime(it.dur) + ' · ' + fmtBytes(it.size); nm.appendChild(sm);
      li.appendChild(nm);
      if (inv && it.path) {
        var o = document.createElement('button'); o.type = 'button'; o.textContent = L('open');
        o.addEventListener('click', function () { inv('open_file', { path: it.path }).catch(function (e) { toast(String(e && e.message || e)); }); });
        var s = document.createElement('button'); s.type = 'button'; s.textContent = L('show');
        s.addEventListener('click', function () { inv('reveal', { path: it.path }).catch(function (e) { toast(String(e && e.message || e)); }); });
        li.appendChild(o); li.appendChild(s);
      } else if (it.url) {
        var a = document.createElement('a'); a.className = 'dl'; a.href = it.url; a.download = it.name; a.textContent = L('download'); li.appendChild(a);
      }
      ul.appendChild(li);
    });
  }
  $('folder').addEventListener('click', function () {
    if (!inv) { toast(L('browserMode'), 5000); return; }
    inv('reveal', { path: null }).catch(function (e) { toast(String(e && e.message || e)); });
  });

  // ---------- init ----------
  loadUI(); i18n();
  if (S.mic) listMics();
  if (inv) inv('rec_dir').then(function (d) { $('where').textContent = L('savedTo') + d; }).catch(function () {});
  else $('folder').hidden = true;
  if (!md || !md.getDisplayMedia || !window.MediaRecorder) { var n = $('nosup'); n.textContent = L('notSupported'); n.hidden = false; $('rec').disabled = true; }
})();
