(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var TA = window.__TAURI__ || null;
  var inv = TA && TA.core ? TA.core.invoke : null;
  var isMac = /Mac/i.test(navigator.platform || navigator.userAgent);

  /* ---------- words ---------- */
  var W = {
    ko: {
      appName: '홍라이프 동영상 편집', open: '파일 열기', dropTitle: '동영상을 여기로 끌어다 놓으세요', dropSub: 'MP4 · MOV · MKV · WEBM · AVI 등 대부분의 동영상을 열 수 있어요',
      noPreview: '이 형식은 미리보기를 못 해요. 편집과 저장은 그대로 할 수 있어요.', save: '저장하기', cancel: '취소', dropHere: '놓으면 열려요', tools: '도구',
      t_trim: ['자르기', '필요한 구간만 남기기'], t_merge: ['합치기', '여러 영상 이어 붙이기'], t_compress: ['용량 줄이기', '카톡·메일로 보내기 좋게'],
      t_rotate: ['회전·뒤집기', '누운 영상 바로 세우기'], t_ratio: ['화면 비율', '쇼츠·릴스 9:16 맞추기'], t_audio: ['소리', 'MP3 추출·소리 없애기'], t_convert: ['형식 바꾸기', 'MP4 · MOV · GIF · MP3'],
      d_trim: '아래 막대의 파란 손잡이를 끌거나 시간을 입력해 남길 구간을 정해요.', d_merge: '순서대로 이어 붙여요. 크기·형식이 같으면 화질 그대로 빠르게 합쳐요.',
      d_compress: '해상도와 화질을 낮춰 파일 크기를 줄여요. 목표 용량을 정할 수도 있어요.', d_rotate: '옆으로 누운 영상이나 거울처럼 뒤집힌 영상을 바로잡아요.',
      d_ratio: '세로 쇼츠·릴스(9:16), 인스타 정사각형(1:1) 등으로 화면 비율을 바꿔요.', d_audio: '영상에서 소리만 뽑아 MP3로 저장하거나 소리를 없애요.', d_convert: '다른 형식으로 바꿔요. GIF는 짧은 구간 움짤로 만들어요.',
      start: '시작', end: '끝', setStart: '지금 위치를 시작으로', setEnd: '지금 위치를 끝으로', keep: '남는 길이', mode: '방식',
      fast: '빠르게', fastSub: '화질 그대로', exact: '정확하게', exactSub: '프레임 단위', fastHint: '빠르게는 다시 인코딩하지 않아 몇 초 만에 끝나요. 시작점이 가까운 키프레임으로 조금 앞당겨질 수 있어요.',
      res: '해상도', orig: '원래대로', quality: '화질', qHigh: '좋게', qMid: '보통', qLow: '작게', target: '목표 용량 (MB, 선택)', targetPh: '예: 25', estimate: '예상 크기',
      r90: '오른쪽 90°', r270: '왼쪽 90°', r180: '180°', fh: '좌우 뒤집기', fv: '상하 뒤집기',
      ratio: '비율', fit: '남는 부분', fitBlur: '흐린 배경', fitBlack: '검은 여백', fitCrop: '꽉 채우기', fitCropSub: '가장자리 잘림',
      shorts: '쇼츠·릴스', square: '정사각형', wide: '가로 영상', insta: '인스타 세로',
      mp3: 'MP3 추출', m4a: 'M4A 추출', mute: '소리 없애기', mp3Sub: '음악·녹음', m4aSub: '아이폰 호환', muteSub: '화질 그대로',
      to: '바꿀 형식', gifW: 'GIF 가로 크기', gifFps: '초당 프레임', gifHint: 'GIF는 용량이 커서 10초 안팎 구간을 추천해요. 아래 막대에서 구간을 고르세요.',
      clips: '영상 목록', addClip: '영상 추가', reencode: '크기가 달라도 맞춰서 합치기', reencodeSub: '첫 영상 크기에 맞추고 남는 곳은 검은 여백', mergeNeed: '영상을 2개 이상 넣어 주세요.',
      outTo: '저장: ', sameFolder: '원본과 같은 폴더', working: '만드는 중', doneT: '저장했어요', openFile: '열기', showFile: '폴더에서 보기',
      fail: '만들지 못했어요: ', cancelled: '취소했어요.', noEngine: '설치한 프로그램에서만 저장할 수 있어요.', needFile: '먼저 동영상을 열어 주세요.',
      badRange: '끝이 시작보다 뒤여야 해요.', opened: '열었어요', loading: '여는 중…', notVideo: '동영상 정보를 읽지 못했어요: ', ffmpegNote: 'FFmpeg(LGPL) 사용'
    },
    en: {
      appName: 'Hong Life Video Editor', open: 'Open file', dropTitle: 'Drop a video here', dropSub: 'Opens MP4, MOV, MKV, WEBM, AVI and most other videos',
      noPreview: "This format can't be previewed, but you can still edit and save it.", save: 'Save', cancel: 'Cancel', dropHere: 'Drop to open', tools: 'Tools',
      t_trim: ['Trim', 'Keep only the part you need'], t_merge: ['Merge', 'Join several videos'], t_compress: ['Compress', 'Make it small enough to send'],
      t_rotate: ['Rotate & flip', 'Fix sideways videos'], t_ratio: ['Aspect ratio', '9:16 for Shorts & Reels'], t_audio: ['Audio', 'Extract MP3 or mute'], t_convert: ['Convert', 'MP4 · MOV · GIF · MP3'],
      d_trim: 'Drag the blue handles under the video, or type times, to choose the part to keep.', d_merge: 'Joins clips in order. Same size and format? It joins them instantly with no quality loss.',
      d_compress: 'Lower the resolution and quality to shrink the file. You can also set a target size.', d_rotate: 'Fix videos that are sideways or mirrored.',
      d_ratio: 'Change the frame to vertical 9:16 for Shorts and Reels, square 1:1 and more.', d_audio: 'Save just the sound as MP3, or remove the sound.', d_convert: 'Change the format. GIF turns a short clip into an animation.',
      start: 'Start', end: 'End', setStart: 'Set start here', setEnd: 'Set end here', keep: 'Length kept', mode: 'Method',
      fast: 'Fast', fastSub: 'No quality loss', exact: 'Exact', exactSub: 'Frame-accurate', fastHint: "Fast mode doesn't re-encode, so it finishes in seconds. The start may move slightly earlier to the nearest keyframe.",
      res: 'Resolution', orig: 'Original', quality: 'Quality', qHigh: 'Better', qMid: 'Normal', qLow: 'Smaller', target: 'Target size (MB, optional)', targetPh: 'e.g. 25', estimate: 'Estimated size',
      r90: 'Right 90°', r270: 'Left 90°', r180: '180°', fh: 'Flip horizontal', fv: 'Flip vertical',
      ratio: 'Ratio', fit: 'Fill the extra space with', fitBlur: 'Blurred video', fitBlack: 'Black bars', fitCrop: 'Fill frame', fitCropSub: 'Edges cropped',
      shorts: 'Shorts · Reels', square: 'Square', wide: 'Widescreen', insta: 'Instagram portrait',
      mp3: 'Extract MP3', m4a: 'Extract M4A', mute: 'Remove sound', mp3Sub: 'Music · voice', m4aSub: 'Apple friendly', muteSub: 'No quality loss',
      to: 'Convert to', gifW: 'GIF width', gifFps: 'Frames per second', gifHint: 'GIFs get big quickly, so about 10 seconds works best. Pick the part on the bar below.',
      clips: 'Clips', addClip: 'Add video', reencode: 'Match different sizes', reencodeSub: 'Fits every clip to the first one with black bars', mergeNeed: 'Add at least 2 videos.',
      outTo: 'Saves to: ', sameFolder: 'same folder as the original', working: 'Working', doneT: 'Saved', openFile: 'Open', showFile: 'Show in folder',
      fail: "Couldn't save: ", cancelled: 'Cancelled.', noEngine: 'Saving works in the installed program.', needFile: 'Open a video first.',
      badRange: 'The end must be after the start.', opened: 'Opened', loading: 'Opening…', notVideo: "Couldn't read this video: ", ffmpegNote: 'Uses FFmpeg (LGPL)'
    }
  };
  var S = { lang: '' };
  try { var sv = JSON.parse(localStorage.getItem('hlve-v1') || '{}'); for (var k in sv) S[k] = sv[k]; } catch (e) {}
  function persist() { try { localStorage.setItem('hlve-v1', JSON.stringify(S)); } catch (e) {} }
  function lang() { return S.lang || (/^ko/i.test(navigator.language || '') ? 'ko' : 'en'); }
  function L(k) { var d = W[lang()] || W.ko; return d[k] != null ? d[k] : W.ko[k]; }

  var ICONS = {
    trim: '<path d="M6 7a2.5 2.5 0 1 0 0-.01M6 17a2.5 2.5 0 1 0 0 .01M8.2 8.3 19 17M8.2 15.7 19 7"/>',
    merge: '<rect x="3" y="6" width="7" height="12" rx="1.5"/><rect x="14" y="6" width="7" height="12" rx="1.5"/><path d="M10 12h4"/>',
    compress: '<path d="M4 14h6v6M20 10h-6V4M14 10l6-6M4 20l6-6"/>',
    rotate: '<path d="M20 11a8 8 0 1 0-2.3 5.7M20 5v6h-6"/>',
    ratio: '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M3 9v6M21 9v6"/>',
    audio: '<path d="M9 18V6l11-2v12"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="17.5" cy="16" r="2.5"/>',
    convert: '<path d="M4 8h13l-3-3M20 16H7l3 3"/>'
  };
  function ic(name) { return '<svg viewBox="0 0 24 24">' + ICONS[name] + '</svg>'; }
  var TOOLS = ['trim', 'merge', 'compress', 'rotate', 'ratio', 'audio', 'convert'];

  /* ---------- state ---------- */
  var st = {
    tool: S.tool && TOOLS.indexOf(S.tool) >= 0 ? S.tool : 'trim',
    file: null, info: null, url: '', size: 0,
    clips: [], // {path, name, info, size}
    o: { trim: { start: 0, end: 0, fast: true }, compress: { height: 720, quality: 'mid', targetMB: '' }, rotate: { op: 'r90' },
         ratio: { ratio: '9:16', fit: 'blur' }, audio: { op: 'mp3' }, convert: { to: 'mp4', gifWidth: 480, gifFps: 12, start: 0, end: 0 }, merge: { force: false } },
    enc: 'libx264', engine: false, child: null, busy: false
  };

  var toastT;
  function toast(m, ms) { var t = $('toast'); t.textContent = m; t.hidden = false; clearTimeout(toastT); toastT = setTimeout(function () { t.hidden = true; }, ms || 3200); }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function tc(s) { s = Math.max(0, s || 0); var m = Math.floor(s / 60), x = s - m * 60, h = Math.floor(m / 60); m = m % 60; var p = function (n) { return (n < 10 ? '0' : '') + n; };
    return (h ? h + ':' + p(m) : p(m)) + ':' + (x < 10 ? '0' : '') + x.toFixed(1); }
  function parseTc(v) { v = String(v).trim(); if (!v) return NaN; var p = v.split(':').map(parseFloat); if (p.some(isNaN)) return NaN; var s = 0; p.forEach(function (x) { s = s * 60 + x; }); return s; }
  function mb(b) { return b >= 1e9 ? (b / 1e9).toFixed(2) + ' GB' : (b / 1e6).toFixed(b >= 1e8 ? 0 : 1) + ' MB'; }
  function base(p) { return String(p).split(/[\\/]/).pop(); }
  function dir(p) { var i = Math.max(p.lastIndexOf('/'), p.lastIndexOf('\\')); return i >= 0 ? p.slice(0, i) : ''; }
  function stem(p) { var b = base(p), i = b.lastIndexOf('.'); return i > 0 ? b.slice(0, i) : b; }

  /* ---------- engine (ffmpeg sidecar) ---------- */
  function ff(args, onLine) {
    var C = TA.shell.Command.sidecar('binaries/ffmpeg', args);
    var err = '';
    return new Promise(function (res, rej) {
      C.on('close', function (d) { st.child = null; if (d.code === 0) res(err); else { var e = new Error(err.split(/\r?\n/).filter(Boolean).slice(-3).join(' ') || ('exit ' + d.code)); e.code = d.code; rej(e); } });
      C.on('error', function (e) { st.child = null; rej(new Error(String(e))); });
      C.stdout.on('data', function (l) { if (onLine) onLine(String(l)); });
      C.stderr.on('data', function (l) { err += l + '\n'; if (err.length > 200000) err = err.slice(-100000); });
      C.spawn().then(function (ch) { st.child = ch; }, rej);
    });
  }
  function probeOnly(path) {
    return TA.shell.Command.sidecar('binaries/ffmpeg', ['-hide_banner', '-i', path]).execute().then(function (o) { return FF.parseInfo(o.stderr || ''); });
  }

  /* ---------- UI: rail & panel ---------- */
  function renderRail() {
    var h = '<div class="cap">' + esc(L('tools')) + '</div>';
    TOOLS.forEach(function (t) {
      var w = L('t_' + t);
      h += '<button class="tool" type="button" data-tool="' + t + '" aria-current="' + (t === st.tool) + '" title="' + esc(w[0]) + '"><i class="ti">' + ic(t) + '</i><span><b>' + esc(w[0]) + '</b><small>' + esc(w[1]) + '</small></span></button>';
    });
    $('rail').innerHTML = h;
  }
  $('rail').addEventListener('click', function (e) {
    var b = e.target.closest('[data-tool]'); if (!b) return;
    st.tool = b.getAttribute('data-tool'); S.tool = st.tool; persist(); clearDone(); renderRail(); renderPanel(); syncSel();
  });

  function seg(key, sub, items) {
    var v = st.o[key][sub];
    return '<div class="seg">' + items.map(function (it) { return '<button type="button" data-k="' + key + '" data-s="' + sub + '" data-v="' + it[0] + '" aria-pressed="' + (String(v) === String(it[0])) + '">' + esc(it[1]) + '</button>'; }).join('') + '</div>';
  }
  function tiles(key, sub, items, cls) {
    var v = st.o[key][sub];
    return '<div class="tiles ' + (cls || '') + '">' + items.map(function (it) {
      return '<button type="button" class="tile" data-k="' + key + '" data-s="' + sub + '" data-v="' + it[0] + '" aria-pressed="' + (String(v) === String(it[0])) + '">' + it[2] + '<span>' + esc(it[1]) + (it[3] ? '<small>' + esc(it[3]) + '</small>' : '') + '</span></button>';
    }).join('') + '</div>';
  }
  function shape(w, h) { return '<i class="shape" style="width:' + w + 'px;height:' + h + 'px"></i>'; }
  function svgI(p) { return '<svg viewBox="0 0 24 24">' + p + '</svg>'; }

  function renderPanel() {
    var t = st.tool, o = st.o[t], w = L('t_' + t), h = '<h1>' + esc(w[0]) + '</h1><p class="lead">' + esc(L('d_' + t)) + '</p>';
    var dur = st.info ? st.info.dur : 0;
    if (!st.info && t !== 'merge') {
      if (t === 'convert') h += '<div class="grp"><span class="lbl">' + esc(L('to')) + '</span>' + convTiles() + '</div>';
      h += '<div class="est" style="justify-content:center">' + esc(L('needFile')) + '</div>';
    } else if (t === 'trim' || (t === 'convert' && o.to === 'gif')) {
      var s = o.start, e = o.end || dur;
      if (t === 'convert') h += '<div class="grp"><span class="lbl">' + esc(L('to')) + '</span>' + convTiles() + '</div>';
      h += '<div class="grp"><div class="row2"><label class="field"><span>' + esc(L('start')) + '</span><input class="inp" id="inS" value="' + tc(s) + '" inputmode="decimal"></label>'
        + '<label class="field"><span>' + esc(L('end')) + '</span><input class="inp" id="inE" value="' + tc(e) + '" inputmode="decimal"></label></div>'
        + '<div class="mini"><button class="btn" type="button" id="setS">' + esc(L('setStart')) + '</button><button class="btn" type="button" id="setE">' + esc(L('setEnd')) + '</button></div></div>'
        + '<div class="grp"><div class="est"><span>' + esc(L('keep')) + '</span><b id="keepLen">' + tc(Math.max(0, e - s)) + '</b></div></div>';
      if (t === 'trim') h += '<div class="grp"><span class="lbl">' + esc(L('mode')) + '</span>' + tiles('trim', 'fast', [[true, L('fast'), svgI('<path d="M13 3 5 14h6l-1 7 8-11h-6z"/>'), L('fastSub')], [false, L('exact'), svgI('<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/>'), L('exactSub')]]) + (o.fast ? '<p class="hint">' + esc(L('fastHint')) + '</p>' : '') + '</div>';
      else h += '<div class="grp"><div class="row2"><label class="field"><span>' + esc(L('gifW')) + '</span><select class="inp" id="gifW">' + [320, 480, 640, 800].map(function (x) { return '<option' + (x == o.gifWidth ? ' selected' : '') + '>' + x + '</option>'; }).join('') + '</select></label>'
        + '<label class="field"><span>' + esc(L('gifFps')) + '</span><select class="inp" id="gifF">' + [10, 12, 15, 20].map(function (x) { return '<option' + (x == o.gifFps ? ' selected' : '') + '>' + x + '</option>'; }).join('') + '</select></label></div><p class="hint">' + esc(L('gifHint')) + '</p></div>';
    } else if (t === 'compress') {
      h += '<div class="grp"><span class="lbl">' + esc(L('res')) + '</span>' + seg('compress', 'height', [[0, L('orig')], [1080, '1080p'], [720, '720p'], [480, '480p']]) + '</div>'
        + '<div class="grp"><span class="lbl">' + esc(L('quality')) + '</span>' + seg('compress', 'quality', [['high', L('qHigh')], ['mid', L('qMid')], ['low', L('qLow')]]) + '</div>'
        + '<div class="grp"><label class="field"><span>' + esc(L('target')) + '</span><input class="inp" id="tgt" inputmode="decimal" placeholder="' + esc(L('targetPh')) + '" value="' + esc(o.targetMB) + '"></label></div>'
        + '<div class="grp"><div class="est"><span>' + esc(L('estimate')) + '</span><b id="estSize">—</b></div></div>';
    } else if (t === 'rotate') {
      h += '<div class="grp">' + tiles('rotate', 'op', [
        ['r90', L('r90'), svgI('<path d="M20 11a8 8 0 1 0-2.3 5.7M20 5v6h-6"/>')], ['r270', L('r270'), svgI('<path d="M4 11a8 8 0 1 1 2.3 5.7M4 5v6h6"/>')],
        ['r180', L('r180'), svgI('<path d="M4 12a8 8 0 0 1 14.5-4.6M20 4v4h-4M20 12a8 8 0 0 1-14.5 4.6M4 20v-4h4"/>')], ['fh', L('fh'), svgI('<path d="M12 3v18M8 7 3 12l5 5M16 7l5 5-5 5"/>')],
        ['fv', L('fv'), svgI('<path d="M3 12h18M7 8l5-5 5 5M7 16l5 5 5-5"/>')]], 't3') + '</div>';
    } else if (t === 'ratio') {
      h += '<div class="grp"><span class="lbl">' + esc(L('ratio')) + '</span>' + tiles('ratio', 'ratio', [['9:16', '9:16', shape(14, 25), L('shorts')], ['1:1', '1:1', shape(22, 22), L('square')], ['4:5', '4:5', shape(18, 23), L('insta')], ['16:9', '16:9', shape(30, 17), L('wide')]]) + '</div>'
        + '<div class="grp"><span class="lbl">' + esc(L('fit')) + '</span>' + tiles('ratio', 'fit', [['blur', L('fitBlur'), svgI('<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M9 9h6v6H9z" class="fill"/>')], ['black', L('fitBlack'), svgI('<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M7 9h10M7 15h10"/>')], ['crop', L('fitCrop'), svgI('<path d="M6 2v14a2 2 0 0 0 2 2h14M2 6h14a2 2 0 0 1 2 2v14"/>'), L('fitCropSub')]], 't3') + '</div>';
    } else if (t === 'audio') {
      h += '<div class="grp">' + tiles('audio', 'op', [['mp3', L('mp3'), svgI(ICONS.audio), L('mp3Sub')], ['m4a', L('m4a'), svgI(ICONS.audio), L('m4aSub')], ['mute', L('mute'), svgI('<path d="M4 9h4l5-4v14l-5-4H4zM17 9l5 6M22 9l-5 6"/>'), L('muteSub')]], 't3') + '</div>';
    } else if (t === 'convert') {
      h += '<div class="grp"><span class="lbl">' + esc(L('to')) + '</span>' + convTiles() + '</div>';
    } else if (t === 'merge') {
      h += '<div class="grp"><span class="lbl">' + esc(L('clips')) + '</span><ul class="clips">' + st.clips.map(function (c, i) {
        return '<li class="' + (st.file === c.path ? 'on' : '') + '" data-i="' + i + '"><span class="n">' + (i + 1) + '</span><span class="c"><b>' + esc(c.name) + '</b><small>' + (c.info ? tc(c.info.dur) + ' · ' + c.info.w + '×' + c.info.h : '…') + '</small></span>'
          + '<button class="ib" type="button" data-a="up" aria-label="Up">' + svgI('<path d="M6 15l6-6 6 6"/>') + '</button><button class="ib" type="button" data-a="dn" aria-label="Down">' + svgI('<path d="M6 9l6 6 6-6"/>') + '</button><button class="ib" type="button" data-a="rm" aria-label="Remove">' + svgI('<path d="M6 6l12 12M18 6 6 18"/>') + '</button></li>';
      }).join('') + '</ul><button class="btn" type="button" id="addClip" style="width:100%">' + svgI('<path d="M12 5v14M5 12h14"/>') + esc(L('addClip')) + '</button></div>'
        + '<div class="grp"><label class="chk"><input type="checkbox" id="force"' + (st.o.merge.force ? ' checked' : '') + '><span>' + esc(L('reencode')) + '<small>' + esc(L('reencodeSub')) + '</small></span></label></div>';
    }
    h += '<p class="hint" style="margin-top:24px">' + esc(L('ffmpegNote')) + ' · v0.1.0</p>';
    $('panelIn').innerHTML = h;
    bindPanel(); updateOut(); estimate();
  }
  function convTiles() {
    return tiles('convert', 'to', [['mp4', 'MP4', svgI('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M10 9.5v5l4-2.5z" class="fill"/>'), 'H.264'], ['mov', 'MOV', svgI('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M10 9.5v5l4-2.5z" class="fill"/>'), 'Apple'],
      ['gif', 'GIF', svgI('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M8 12h3M8 10v4M14 10v4M17 10h2"/>'), L('gifW').split(' ')[0] === 'GIF' ? '' : ''], ['mp3', 'MP3', svgI(ICONS.audio), '']], 't4');
  }
  function bindPanel() {
    var P = $('panelIn');
    P.querySelectorAll('[data-k]').forEach(function (b) {
      b.addEventListener('click', function () {
        var k = b.getAttribute('data-k'), s = b.getAttribute('data-s'), v = b.getAttribute('data-v');
        st.o[k][s] = v === 'true' ? true : v === 'false' ? false : (isNaN(+v) || v === '' ? v : +v);
        if (k === 'convert' && s === 'to' && v === 'gif') { var c = st.o.convert; if (!c.end || c.end - c.start > 15) { c.start = st.v ? st.v.currentTime || 0 : 0; c.end = Math.min((st.info || {}).dur || 10, c.start + 8); } }
        clearDone(); renderPanel(); syncSel();
      });
    });
    var inS = $('inS'), inE = $('inE');
    function rng() { return st.tool === 'trim' ? st.o.trim : st.o.convert; }
    if (inS) {
      var apply = function () {
        var r = rng(), s = parseTc(inS.value), e = parseTc(inE.value), d = st.info ? st.info.dur : 0;
        if (!isNaN(s)) r.start = Math.max(0, Math.min(d, s)); if (!isNaN(e)) r.end = Math.max(0, Math.min(d, e));
        syncSel(); updateRangeTexts();
      };
      inS.addEventListener('change', apply); inE.addEventListener('change', apply);
      $('setS').addEventListener('click', function () { var r = rng(); r.start = Math.min(vid.currentTime || 0, (r.end || (st.info || {}).dur || 0) - 0.1); if (r.start < 0) r.start = 0; syncSel(); updateRangeTexts(); });
      $('setE').addEventListener('click', function () { var r = rng(); r.end = Math.max(vid.currentTime || 0, r.start + 0.1); syncSel(); updateRangeTexts(); });
    }
    var tgt = $('tgt'); if (tgt) tgt.addEventListener('input', function () { st.o.compress.targetMB = tgt.value; estimate(); });
    var gw = $('gifW'), gf = $('gifF');
    if (gw) gw.addEventListener('change', function () { st.o.convert.gifWidth = +gw.value; });
    if (gf) gf.addEventListener('change', function () { st.o.convert.gifFps = +gf.value; });
    var fo = $('force'); if (fo) fo.addEventListener('change', function () { st.o.merge.force = fo.checked; });
    var ac = $('addClip'); if (ac) ac.addEventListener('click', function () { pick(true); });
    var cl = P.querySelector('.clips');
    if (cl) cl.addEventListener('click', function (e) {
      var li = e.target.closest('li'); if (!li) return; var i = +li.getAttribute('data-i'), b = e.target.closest('[data-a]');
      if (!b) { show(st.clips[i]); return; }
      var a = b.getAttribute('data-a'), c = st.clips;
      if (a === 'up' && i > 0) c.splice(i - 1, 0, c.splice(i, 1)[0]);
      else if (a === 'dn' && i < c.length - 1) c.splice(i + 1, 0, c.splice(i, 1)[0]);
      else if (a === 'rm') { c.splice(i, 1); if (!c.length) reset(); else if (st.file === li.dataset.p) show(c[0]); }
      renderPanel();
    });
  }
  function updateRangeTexts() {
    var r = st.tool === 'trim' ? st.o.trim : st.o.convert, d = st.info ? st.info.dur : 0, e = r.end || d;
    if ($('inS')) { $('inS').value = tc(r.start); $('inE').value = tc(e); }
    if ($('keepLen')) $('keepLen').textContent = tc(Math.max(0, e - r.start));
  }
  function estimate() {
    var el = $('estSize'); if (!el || !st.info) return;
    var o = st.o.compress, info = st.info, kb;
    if (+o.targetMB > 0) { el.textContent = '≈ ' + (+o.targetMB).toFixed(0) + ' MB'; return; }
    var h = o.height && o.height < info.h ? o.height : info.h;
    kb = FF.kbpsFor(h || 720) * ({ high: 0.8, mid: 0.5, low: 0.3 }[o.quality] || 0.5);
    var br = info.bitrate || (st.size && info.dur ? st.size * 8 / info.dur / 1000 : 0);
    if (br) kb = Math.min(kb, Math.max(150, br * 0.9 - (info.hasAudio ? 128 : 0)));
    var bytes = (kb + (info.hasAudio ? 128 : 0)) * 1000 / 8 * info.dur;
    var red = st.size ? Math.round(100 - bytes / st.size * 100) : 0;
    el.textContent = '≈ ' + mb(bytes) + (red > 0 ? '  (−' + red + '%)' : '');
  }

  /* ---------- output name ---------- */
  function plan() {
    var t = st.tool;
    if (!st.info && t !== 'merge') throw new Error(L('needFile'));
    if (t === 'merge') {
      if (st.clips.length < 2) throw new Error(L('mergeNeed'));
      return { merge: true };
    }
    var o = JSON.parse(JSON.stringify(st.o[t])); o.input = st.file;
    if (t === 'trim' || (t === 'convert' && o.to === 'gif')) { if (!o.end) o.end = st.info.dur; if (!(o.end > o.start)) throw new Error(L('badRange')); }
    return FF.build(t, o, st.info, st.enc);
  }
  function updateOut() {
    var el = $('outname'), go = $('go');
    var ready = st.tool === 'merge' ? st.clips.length >= 2 : !!st.info;
    go.disabled = !ready || st.busy;
    if (!ready) { el.innerHTML = ''; return; }
    var p; try { p = plan(); } catch (e) { el.textContent = e.message; return; }
    var src = st.tool === 'merge' ? st.clips[0].path : st.file;
    var nm = stem(src) + '_' + (p.merge ? 'merged' : p.suffix) + '.' + (p.merge ? (FF.sameKind(st.clips.map(function (c) { return c.info; })) && !st.o.merge.force ? src.split('.').pop().toLowerCase() : 'mp4') : p.ext);
    el.innerHTML = esc(L('outTo')) + '<b>' + esc(nm) + '</b> · ' + esc(L('sameFolder'));
  }

  /* ---------- timeline ---------- */
  var vid = $('vid'); st.v = vid;
  var track = $('track'), sel = $('sel');
  function pct(t) { var d = st.info && st.info.dur || vid.duration || 0; return d ? Math.max(0, Math.min(100, t / d * 100)) : 0; }
  function syncSel() {
    var on = st.info && (st.tool === 'trim' || (st.tool === 'convert' && st.o.convert.to === 'gif'));
    sel.hidden = !on; if (!on) return;
    var r = st.tool === 'trim' ? st.o.trim : st.o.convert, e = r.end || st.info.dur;
    sel.style.left = pct(r.start) + '%'; sel.style.width = Math.max(0, pct(e) - pct(r.start)) + '%';
  }
  function tick() {
    var d = st.info && st.info.dur || vid.duration || 0;
    $('played').style.width = pct(vid.currentTime) + '%'; $('knob').style.left = pct(vid.currentTime) + '%';
    $('tcNow').textContent = tc(vid.currentTime); $('tcDur').textContent = tc(d);
    var r = st.tool === 'trim' ? st.o.trim : st.tool === 'convert' && st.o.convert.to === 'gif' ? st.o.convert : null;
    if (r && !vid.paused && r.end && vid.currentTime >= r.end) { vid.pause(); vid.currentTime = r.start; }
  }
  vid.addEventListener('timeupdate', tick);
  vid.addEventListener('play', function () { $('play').classList.add('on'); var r = st.tool === 'trim' ? st.o.trim : null; if (r && r.end && (vid.currentTime < r.start || vid.currentTime >= r.end - 0.05)) vid.currentTime = r.start; });
  vid.addEventListener('pause', function () { $('play').classList.remove('on'); });
  $('play').addEventListener('click', function () { if (vid.paused) vid.play().catch(function () {}); else vid.pause(); });
  var drag = null;
  function tAt(x) { var b = track.getBoundingClientRect(), d = st.info && st.info.dur || vid.duration || 0; return Math.max(0, Math.min(d, (x - b.left) / b.width * d)); }
  track.addEventListener('pointerdown', function (e) {
    var r = st.tool === 'trim' ? st.o.trim : st.tool === 'convert' && st.o.convert.to === 'gif' ? st.o.convert : null;
    drag = e.target.id === 'h1' ? 's' : e.target.id === 'h2' ? 'e' : 'seek';
    if (drag !== 'seek' && !r) drag = 'seek';
    track.setPointerCapture(e.pointerId); move(e);
  });
  function move(e) {
    if (!drag) return; var t = tAt(e.clientX), r = st.tool === 'trim' ? st.o.trim : st.o.convert;
    if (drag === 'seek') { vid.currentTime = t; tick(); return; }
    if (drag === 's') r.start = Math.min(t, (r.end || st.info.dur) - 0.1); else r.end = Math.max(t, r.start + 0.1);
    vid.currentTime = drag === 's' ? r.start : r.end; syncSel(); updateRangeTexts(); tick();
  }
  track.addEventListener('pointermove', move);
  track.addEventListener('pointerup', function () { drag = null; });
  document.addEventListener('keydown', function (e) {
    if (!st.info || /INPUT|SELECT|TEXTAREA/.test(e.target.tagName)) return;
    if (e.code === 'Space') { e.preventDefault(); $('play').click(); }
    else if (e.key === 'ArrowLeft') vid.currentTime = Math.max(0, vid.currentTime - (e.shiftKey ? 5 : 1 / 30));
    else if (e.key === 'ArrowRight') vid.currentTime = Math.min(st.info.dur, vid.currentTime + (e.shiftKey ? 5 : 1 / 30));
    else if (e.key.toLowerCase() === 'i' && st.tool === 'trim') $('setS') && $('setS').click();
    else if (e.key.toLowerCase() === 'o' && st.tool === 'trim') $('setE') && $('setE').click();
  });

  /* ---------- open files ---------- */
  function reset() { st.file = null; st.info = null; vid.hidden = true; vid.removeAttribute('src'); $('empty').hidden = false; $('transport').hidden = true; $('meta').hidden = true; $('poster').hidden = true; $('nopv').hidden = true; updateOut(); }
  function show(c) {
    st.file = c.path; st.info = c.info; st.size = c.size || 0;
    st.o.trim.start = 0; st.o.trim.end = c.info.dur; st.o.convert.start = 0; st.o.convert.end = Math.min(c.info.dur, 8);
    $('empty').hidden = true; $('transport').hidden = false; $('nopv').hidden = true; $('poster').hidden = true;
    vid.hidden = false; vid.src = c.url; vid.load();
    var i = c.info, chips = [];
    if (i.w) chips.push(i.w + '×' + i.h); if (i.fps) chips.push(Math.round(i.fps) + ' fps'); chips.push(tc(i.dur)); if (c.size) chips.push(mb(c.size));
    var cod = [i.vcodec, i.acodec].filter(Boolean).join(' / '); if (cod) chips.push(cod.toUpperCase());
    $('meta').innerHTML = '<span class="nm">' + esc(c.name) + '</span>' + chips.map(function (x) { return '<span class="chip">' + esc(x) + '</span>'; }).join('');
    $('meta').hidden = false; clearDone(); renderPanel(); syncSel(); tick();
  }
  vid.addEventListener('error', function () {
    if (!st.file) return; vid.hidden = true; $('nopv').hidden = false;
    if (st.engine) {
      inv('temp_path', { name: 'poster.jpg' }).then(function (pp) {
        return ff(['-hide_banner', '-y', '-ss', String(Math.min(1, (st.info.dur || 0) / 2)), '-i', st.file, '-frames:v', '1', '-vf', 'scale=960:-2', pp]).then(function () {
          var im = $('poster'); im.src = TA.core.convertFileSrc(pp) + '?t=' + Date.now(); im.hidden = false;
        });
      }).catch(function () {});
    }
  });

  async function addPaths(paths, append) {
    if (!paths || !paths.length) return;
    toast(L('loading'), 1500);
    var added = [];
    for (var i = 0; i < paths.length; i++) {
      var p = paths[i], info;
      try { info = await probeOnly(p); } catch (e) { info = FF.parseInfo(''); }
      if (!info.dur) { toast(L('notVideo') + base(p), 5000); continue; }
      var size = 0; try { size = await inv('file_size', { path: p }); } catch (e) {}
      added.push({ path: p, name: base(p), info: info, size: size, url: TA.core.convertFileSrc(p) });
    }
    if (!added.length) return;
    if (append || st.tool === 'merge') st.clips = st.clips.concat(added); else st.clips = added.concat(st.clips.filter(function (c) { return added.every(function (a) { return a.path !== c.path; }); }));
    if (paths.length > 1 && !append && st.tool !== 'merge') { st.tool = 'merge'; renderRail(); }
    show(append ? (st.info ? st.clips.filter(function (c) { return c.path === st.file; })[0] || added[0] : added[0]) : added[0]);
  }
  function pick(append) {
    if (st.engine) {
      TA.dialog.open({ multiple: true, filters: [{ name: 'Video', extensions: ['mp4', 'mov', 'm4v', 'mkv', 'webm', 'avi', 'wmv', 'flv', 'ts', 'm2ts', 'mts', '3gp', 'mpg', 'mpeg', 'gif', 'mp3', 'm4a', 'wav'] }] })
        .then(function (r) { if (r) addPaths(Array.isArray(r) ? r : [r], append); });
    } else { $('fileIn').dataset.append = append ? '1' : ''; $('fileIn').click(); }
  }
  $('openBtn').addEventListener('click', function () { pick(false); });
  $('openBtn2').addEventListener('click', function () { pick(false); });
  /* browser preview mode (no engine): open with <input> */
  $('fileIn').addEventListener('change', function () {
    var fs = Array.prototype.slice.call(this.files || []); if (!fs.length) return;
    var append = this.dataset.append === '1';
    var loadOne = function (f) {
      return new Promise(function (res) {
        var u = URL.createObjectURL(f), v = document.createElement('video'); v.preload = 'metadata'; v.src = u;
        v.onloadedmetadata = function () { res({ path: f.name, name: f.name, size: f.size, url: u, info: { dur: v.duration, w: v.videoWidth, h: v.videoHeight, fps: 0, vcodec: '', acodec: '', hasVideo: true, hasAudio: true, rotate: 0, bitrate: 0 } }); };
        v.onerror = function () { res(null); };
      });
    };
    Promise.all(fs.map(loadOne)).then(function (list) {
      list = list.filter(Boolean); if (!list.length) return;
      st.clips = append || st.tool === 'merge' ? st.clips.concat(list) : list;
      if (list.length > 1 && !append) { st.tool = 'merge'; renderRail(); }
      show(list[0]);
    });
    this.value = '';
  });
  /* drag & drop (installed app) */
  if (TA && TA.webviewWindow) {
    try {
      TA.webviewWindow.getCurrentWebviewWindow().onDragDropEvent(function (ev) {
        var p = ev.payload;
        if (p.type === 'enter' || p.type === 'over') $('dropov').hidden = false;
        else if (p.type === 'leave') $('dropov').hidden = true;
        else if (p.type === 'drop') { $('dropov').hidden = true; addPaths(p.paths || [], st.tool === 'merge' && st.clips.length > 0); }
      });
    } catch (e) {}
  }

  /* ---------- run ---------- */
  function clearDone() { $('done').hidden = true; $('done').innerHTML = ''; }
  function setProg(f) { var p = Math.max(0, Math.min(1, f)); $('pfill').style.width = (p * 100).toFixed(1) + '%'; $('ptext').textContent = L('working') + ' · ' + Math.round(p * 100) + '%'; }
  $('go').addEventListener('click', async function () {
    if (st.busy) return;
    if (!st.engine) { toast(L('noEngine'), 4000); return; }
    var p; try { p = plan(); } catch (e) { toast(e.message, 4000); return; }
    vid.pause(); st.busy = true; clearDone(); updateOut();
    $('prog').hidden = false; setProg(0);
    try {
      var src = st.tool === 'merge' ? st.clips[0].path : st.file, outDur;
      if (p.merge) {
        var listPath = await inv('temp_write', { name: 'concat.txt', content: FF.concatList(st.clips.map(function (c) { return c.path; })) });
        p = FF.buildMerge(st.clips.map(function (c) { return c.path; }), st.clips.map(function (c) { return c.info; }), st.enc, listPath, st.o.merge.force);
      }
      outDur = p.outDur || 1;
      var out = await inv('free_path', { dir: dir(src), stem: stem(src) + '_' + p.suffix, ext: p.ext });
      st.lastOut = out;
      var args = p.args.map(function (x) { return x === '{OUT}' ? out : x; });
      await ff(args, function (line) { var s = FF.progressSec(line); if (s >= 0) setProg(s / outDur); if (/^progress=end/.test(line)) setProg(1); });
      setProg(1); st.lastOut = null;
      var size = 0; try { size = await inv('file_size', { path: out }); } catch (e) {}
      $('done').innerHTML = '<div class="dt"><span class="ok">' + svgI('<path d="M5 12.5l4.5 4.5L19 7.5"/>') + '</span><span style="min-width:0"><b>' + esc(base(out)) + '</b><small>' + esc(L('doneT')) + (size ? ' · ' + mb(size) : '') + '</small></span></div>'
        + '<div class="acts"><button class="btn" type="button" id="oOpen">' + esc(L('openFile')) + '</button><button class="btn" type="button" id="oShow">' + esc(L('showFile')) + '</button></div>';
      $('done').hidden = false;
      $('oOpen').onclick = function () { inv('open_file', { path: out }).catch(function (e) { toast(String(e)); }); };
      $('oShow').onclick = function () { inv('reveal', { path: out }).catch(function (e) { toast(String(e)); }); };
    } catch (e) {
      var retry = !st.cancelled && st.enc === 'h264_mf' && /\slibopenh264\s/.test(st.encList || '');
      if (retry) { st.enc = 'libopenh264'; st.retry = true; }
      else if (st.cancelled) toast(L('cancelled')); else toast(L('fail') + (e && e.message || e), 8000);
      if (st.lastOut) { inv('remove_partial', { path: st.lastOut }).catch(function () {}); st.lastOut = null; }
    } finally {
      st.busy = false; st.cancelled = false; $('prog').hidden = true; updateOut();
      if (st.retry) { st.retry = false; setTimeout(function () { $('go').click(); }, 50); }
    }
  });
  $('cancel').addEventListener('click', function () { if (st.child) { st.cancelled = true; st.child.kill().catch(function () {}); } });

  /* ---------- init ---------- */
  function i18n() {
    document.documentElement.lang = lang(); document.title = L('appName');
    document.querySelectorAll('[data-t]').forEach(function (el) { el.textContent = L(el.getAttribute('data-t')); });
    renderRail(); renderPanel();
  }
  $('lang').value = S.lang;
  $('lang').addEventListener('change', function () { S.lang = this.value; persist(); i18n(); });
  i18n();
  if (TA && TA.shell && inv) {
    TA.shell.Command.sidecar('binaries/ffmpeg', ['-hide_banner', '-encoders']).execute().then(function (o) {
      st.engine = true; st.encList = o.stdout || ''; st.enc = FF.pickEncoder(o.stdout || '', isMac ? 'mac' : 'win'); updateOut();
    }, function (e) { toast('FFmpeg: ' + e, 6000); });
  }
})();
