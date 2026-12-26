/* Hong Life Video Editor — ffmpeg 명령 만들기 (브라우저·Node 공용, 화면 코드 없음) */
(function (root) {
  'use strict';

  function num(x, d) { var v = parseFloat(x); return isFinite(v) ? v : d; }
  function even(n) { n = Math.round(n); return n % 2 ? n - 1 : n; }
  function sec(s) { return Math.max(0, Math.round(s * 1000) / 1000).toFixed(3); }

  /* ffmpeg -i 출력(stderr)에서 길이·크기·코덱 읽기 */
  function parseInfo(txt) {
    var info = { dur: 0, w: 0, h: 0, fps: 0, vcodec: '', acodec: '', hasVideo: false, hasAudio: false, rotate: 0, bitrate: 0 };
    var m = /Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)/.exec(txt);
    if (m) info.dur = (+m[1]) * 3600 + (+m[2]) * 60 + parseFloat(m[3]);
    var b = /bitrate:\s*(\d+)\s*kb\/s/.exec(txt); if (b) info.bitrate = +b[1];
    var lines = txt.split(/\r?\n/);
    for (var i = 0; i < lines.length; i++) {
      var L = lines[i];
      var v = /Stream #\d+:\d+.*?: Video: (\w+)/.exec(L);
      if (v && !info.hasVideo && !/attached pic/.test(L)) {
        info.hasVideo = true; info.vcodec = v[1];
        var s = /,\s*(\d{2,5})x(\d{2,5})[\s,\[]/.exec(L); if (s) { info.w = +s[1]; info.h = +s[2]; }
        var f = /,\s*([\d.]+)\s*fps/.exec(L) || /,\s*([\d.]+)\s*tbr/.exec(L); if (f) info.fps = parseFloat(f[1]);
      }
      var a = /Stream #\d+:\d+.*?: Audio: (\w+)/.exec(L);
      if (a && !info.hasAudio) { info.hasAudio = true; info.acodec = a[1]; }
      var r = /rotation of (-?[\d.]+) degrees/.exec(L);
      if (r) info.rotate = ((Math.round(-parseFloat(r[1])) % 360) + 360) % 360;
    }
    if (info.rotate === 90 || info.rotate === 270) { var t = info.w; info.w = info.h; info.h = t; }
    return info;
  }

  /* 쓸 수 있는 H.264 인코더 고르기 (ffmpeg -encoders 출력) */
  function pickEncoder(encList, platform) {
    var has = function (n) { return new RegExp('\\s' + n + '\\s').test(encList); };
    var order = platform === 'mac' ? ['h264_videotoolbox', 'libx264', 'libopenh264', 'h264_mf']
      : ['libx264', 'h264_mf', 'libopenh264', 'h264_videotoolbox'];
    for (var i = 0; i < order.length; i++) if (has(order[i])) return order[i];
    return 'mpeg4';
  }

  function kbpsFor(h) { return h <= 480 ? 1500 : h <= 720 ? 3000 : h <= 1080 ? 6000 : h <= 1440 ? 10000 : 16000; }

  function vEnc(enc, kbps) {
    var a = ['-c:v', enc, '-b:v', Math.round(kbps) + 'k', '-maxrate', Math.round(kbps * 1.5) + 'k', '-bufsize', Math.round(kbps * 2) + 'k'];
    if (enc === 'h264_videotoolbox') a.push('-allow_sw', '1', '-pix_fmt', 'yuv420p');
    else if (enc === 'h264_mf') a.push('-pix_fmt', 'nv12', '-rate_control', 'cbr');
    else if (enc === 'libx264') a.push('-preset', 'veryfast', '-pix_fmt', 'yuv420p');
    else a.push('-pix_fmt', 'yuv420p');
    return a;
  }
  var AAC = ['-c:a', 'aac', '-b:a', '160k'];
  var MP4 = ['-movflags', '+faststart'];
  function head() { return ['-hide_banner', '-y', '-nostats', '-progress', 'pipe:1']; }

  /* 도구별 명령. 돌려주는 값: {args, ext, suffix, outDur} — 출력 파일 경로는 args 마지막에 '{OUT}' 자리표시 */
  function build(tool, o, info, enc) {
    var IN = o.input, a = head(), ext = 'mp4', suffix = 'edit', outDur = info.dur, kb;
    var cap = function (k) { return info.bitrate ? Math.min(k, Math.max(800, info.bitrate * 1.3)) : k; };
    var srcKb = cap(kbpsFor(info.h || 1080));
    switch (tool) {
      case 'trim': {
        var s = Math.max(0, num(o.start, 0)), e = Math.min(info.dur || 1e9, num(o.end, info.dur));
        if (!(e > s)) throw new Error('range');
        outDur = e - s; suffix = 'cut';
        ext = (o.fast && /\.(mov|mkv|webm|mp4|m4v)$/i.test(IN)) ? IN.split('.').pop().toLowerCase() : 'mp4';
        a.push('-ss', sec(s), '-i', IN, '-t', sec(outDur), '-map', '0:v:0?', '-map', '0:a:0?');
        if (o.fast) a.push('-c', 'copy', '-avoid_negative_ts', 'make_zero');
        else a = a.concat(vEnc(enc, srcKb), AAC);
        if (ext === 'mp4' || ext === 'mov' || ext === 'm4v') a = a.concat(MP4);
        break;
      }
      case 'compress': {
        var H = num(o.height, 0); var tgtH = H && H < info.h ? H : info.h;
        if (o.targetMB > 0 && info.dur > 0) kb = Math.max(200, o.targetMB * 8192 / info.dur - (info.hasAudio ? 128 : 0));
        else kb = kbpsFor(tgtH || 720) * ({ high: 0.8, mid: 0.5, low: 0.3 }[o.quality] || 0.5);
        if (info.bitrate) kb = Math.min(kb, info.bitrate * 0.9);
        suffix = 'small';
        a.push('-i', IN);
        if (H && H < info.h) a.push('-vf', 'scale=-2:' + even(H));
        a = a.concat(vEnc(enc, kb), info.hasAudio ? ['-c:a', 'aac', '-b:a', '128k'] : ['-an'], MP4);
        break;
      }
      case 'rotate': {
        var f = { r90: 'transpose=1', r270: 'transpose=2', r180: 'hflip,vflip', fh: 'hflip', fv: 'vflip' }[o.op] || 'transpose=1';
        suffix = 'rotated';
        a.push('-i', IN, '-vf', f);
        a = a.concat(vEnc(enc, srcKb), info.hasAudio ? AAC : ['-an'], MP4);
        break;
      }
      case 'ratio': {
        var R = { '9:16': [9, 16], '1:1': [1, 1], '16:9': [16, 9], '4:5': [4, 5] }[o.ratio] || [9, 16];
        var base = Math.min(1080, Math.min(info.w || 1080, info.h || 1080));
        var W, Hh;
        if (R[0] <= R[1]) { W = even(base); Hh = even(base * R[1] / R[0]); } else { Hh = even(base); W = even(base * R[0] / R[1]); }
        var vf;
        if (o.fit === 'crop') vf = 'scale=' + W + ':' + Hh + ':force_original_aspect_ratio=increase,crop=' + W + ':' + Hh + ',setsar=1';
        else if (o.fit === 'black') vf = 'scale=' + W + ':' + Hh + ':force_original_aspect_ratio=decrease,pad=' + W + ':' + Hh + ':(ow-iw)/2:(oh-ih)/2:black,setsar=1';
        else vf = 'split[a][b];[a]scale=' + W + ':' + Hh + ':force_original_aspect_ratio=increase,crop=' + W + ':' + Hh + ',boxblur=24:4[bg];[b]scale=' + W + ':' + Hh + ':force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1';
        suffix = o.ratio.replace(':', 'x');
        a.push('-i', IN, '-filter_complex', '[0:v]' + vf + '[v]', '-map', '[v]', '-map', '0:a:0?');
        a = a.concat(vEnc(enc, cap(kbpsFor(Math.min(W, Hh)) * (o.fit === 'blur' ? 1.2 : 1))), AAC, MP4);
        break;
      }
      case 'audio': {
        if (o.op === 'mute') { suffix = 'mute'; ext = 'mp4'; a.push('-i', IN, '-map', '0:v:0', '-c:v', 'copy', '-an'); a = a.concat(MP4); }
        else if (o.op === 'm4a') { suffix = 'audio'; ext = 'm4a'; a.push('-i', IN, '-vn', '-c:a', 'aac', '-b:a', '192k'); }
        else { suffix = 'audio'; ext = 'mp3'; a.push('-i', IN, '-vn', '-c:a', 'libmp3lame', '-b:a', '192k'); }
        break;
      }
      case 'convert': {
        var to = o.to || 'mp4'; ext = to; suffix = 'converted';
        if (to === 'gif') {
          var gw = num(o.gifWidth, 480), fps = num(o.gifFps, 12);
          var gs = Math.max(0, num(o.start, 0)), ge = Math.min(info.dur || 1e9, num(o.end, Math.min(info.dur, gs + 10)));
          outDur = Math.max(0.1, ge - gs);
          a.push('-ss', sec(gs), '-t', sec(outDur), '-i', IN, '-filter_complex',
            '[0:v]fps=' + fps + ',scale=' + gw + ':-2:flags=lanczos,split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4', '-loop', '0');
        } else if (to === 'mp3') {
          a.push('-i', IN, '-vn', '-c:a', 'libmp3lame', '-b:a', '192k');
        } else {
          var copyOk = info.vcodec === 'h264' && (!info.hasAudio || info.acodec === 'aac');
          a.push('-i', IN, '-map', '0:v:0?', '-map', '0:a:0?');
          a = a.concat(copyOk ? ['-c', 'copy'] : vEnc(enc, srcKb).concat(info.hasAudio ? AAC : []), MP4);
        }
        break;
      }
      default: throw new Error('tool');
    }
    a.push('{OUT}');
    return { args: a, ext: ext, suffix: suffix, outDur: outDur };
  }

  /* 합치기: 모두 같은 형식이면 다시 인코딩 없이(concat 목록 파일), 아니면 첫 영상 크기에 맞춰 다시 인코딩 */
  function sameKind(infos) {
    var f = infos[0];
    return infos.every(function (x) {
      return x.vcodec === f.vcodec && x.w === f.w && x.h === f.h && Math.abs((x.fps || 0) - (f.fps || 0)) < 0.5 && x.hasAudio === f.hasAudio && x.acodec === f.acodec && !x.rotate;
    });
  }
  function concatList(paths) {
    return paths.map(function (p) { return "file '" + p.replace(/'/g, "'\\''") + "'"; }).join('\n') + '\n';
  }
  function buildMerge(paths, infos, enc, listPath, forceEncode) {
    var a = head(), total = infos.reduce(function (s, x) { return s + (x.dur || 0); }, 0);
    var ext = 'mp4';
    if (!forceEncode && sameKind(infos)) {
      var e0 = paths[0].split('.').pop().toLowerCase();
      ext = /^(mp4|mov|m4v|mkv|webm)$/.test(e0) ? e0 : 'mp4';
      a.push('-f', 'concat', '-safe', '0', '-i', listPath, '-c', 'copy');
      if (ext === 'mp4' || ext === 'mov' || ext === 'm4v') a = a.concat(MP4);
      a.push('{OUT}');
      return { args: a, ext: ext, suffix: 'merged', outDur: total, fast: true };
    }
    var W = even(infos[0].w || 1280), H = even(infos[0].h || 720), fl = '', cat = '', n = paths.length, extra = 0;
    paths.forEach(function (p) { a.push('-i', p); });
    infos.forEach(function (x, i) {
      if (!x.hasAudio) { a.push('-f', 'lavfi', '-t', sec(x.dur || 1), '-i', 'anullsrc=r=48000:cl=stereo'); }
    });
    infos.forEach(function (x, i) {
      var ai = x.hasAudio ? i + ':a:0' : (n + (extra++)) + ':a';
      fl += '[' + i + ':v:0]scale=' + W + ':' + H + ':force_original_aspect_ratio=decrease,pad=' + W + ':' + H + ':(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,format=yuv420p[v' + i + '];';
      fl += '[' + ai + ']aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[a' + i + '];';
      cat += '[v' + i + '][a' + i + ']';
    });
    fl += cat + 'concat=n=' + n + ':v=1:a=1[v][a]';
    a.push('-filter_complex', fl, '-map', '[v]', '-map', '[a]');
    var mx = Math.max.apply(null, infos.map(function (x) { return x.bitrate || 0; }));
    var kb = kbpsFor(H); if (mx) kb = Math.min(kb, Math.max(800, mx * 1.3));
    a = a.concat(vEnc(enc, kb), AAC, MP4);
    a.push('{OUT}');
    return { args: a, ext: 'mp4', suffix: 'merged', outDur: total, fast: false };
  }

  /* -progress 출력에서 진행 시간(초) */
  function progressSec(line) {
    var m = /^out_time_(?:us|ms)=(\d+)/.exec(line);
    if (m) return +m[1] / 1e6;
    var t = /^out_time=(\d+):(\d+):([\d.]+)/.exec(line);
    if (t) return (+t[1]) * 3600 + (+t[2]) * 60 + parseFloat(t[3]);
    return -1;
  }

  var FF = { parseInfo: parseInfo, pickEncoder: pickEncoder, build: build, buildMerge: buildMerge, concatList: concatList, sameKind: sameKind, progressSec: progressSec, kbpsFor: kbpsFor };
  if (typeof module !== 'undefined' && module.exports) module.exports = FF; else root.FF = FF;
})(this);
