/* 홍라이프 달력 — 일정·노트·나라별 공휴일. 모든 자료는 이 기기(localStorage)에만 저장. */
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var KEY = 'hlcal.v1';
  var COLORS = ['#4F46E5', '#E07A1F', '#9B4DCA', '#D9467A', '#6B7280', '#1F8AA8'];
  var COUNTRIES = [['KR', '대한민국', 'South Korea', 'ko'], ['US', '미국', 'United States', 'en']];

  var T = {
    ko: { appName: '홍라이프 달력', today: '오늘', month: '월', list: '목록', addEvent: '일정 추가', addOnDay: '이 날 일정 추가', note: '노트', saved: '저장됨',
      notePh: '이 날의 메모를 자유롭게 적어요. 자동으로 저장돼요.', searchPh: '일정·노트 찾기', newEvent: '새 일정', editEvent: '일정 고치기', fTitle: '제목', fStart: '시작 날짜', fEnd: '끝 날짜',
      allDay: '하루 종일', fFrom: '시작 시간', fTo: '끝 시간', repeat: '반복', rNone: '없음', rD: '매일', rW: '매주', rM: '매월', rY: '매년', alarm: '알림', aNone: '없음', a0: '정시', a10: '10분 전', a60: '1시간 전', a1440: '하루 전',
      color: '색', ddayPin: '위쪽에 D-day로 보이기', memo: '메모', del: '지우기', cancel: '취소', save: '저장', settings: '설정', country: '나라 (공휴일)', lang: '언어', auto: '자동',
      weekStart: '한 주 시작', sun: '일요일', mon: '월요일', backup: '백업', exJson: '백업 파일 저장', exIcs: '캘린더 파일(.ics) 저장', imp: '불러오기', done: '완료',
      privacy: '일정과 노트는 이 기기에만 저장되고 어디로도 보내지 않아요.', prev: '이전 달', next: '다음 달', search: '찾기', close: '닫기',
      wd: ['일', '월', '화', '수', '목', '금', '토'], noEv: '일정이 없어요.', more: '개 더', delQ: '이 일정을 지울까요?', imported: '개를 불러왔어요.', impFail: '불러오지 못했어요. 파일을 확인해 주세요.',
      noRes: '찾는 내용이 없어요.', upcoming: '다가오는 일정과 공휴일 (60일)', holRange: '공휴일 자료: ', holSrc: '공식 발표 기준', allDayL: '하루 종일', noteL: '노트', dday: 'D-day', remind: '알림',
      titleFmt: function (y, m) { return y + '년 ' + (m + 1) + '월'; }, dayFmt: function (d) { return d.getFullYear() + '년 ' + (d.getMonth() + 1) + '월 ' + d.getDate() + '일 ' + T.ko.wd[d.getDay()] + '요일'; },
      shortFmt: function (d) { return (d.getMonth() + 1) + '월 ' + d.getDate() + '일 (' + T.ko.wd[d.getDay()] + ')'; } },
    en: { appName: 'Hong Life Calendar', today: 'Today', month: 'Month', list: 'List', addEvent: 'Add event', addOnDay: 'Add event on this day', note: 'Note', saved: 'Saved',
      notePh: 'Write anything for this day. It saves automatically.', searchPh: 'Search events and notes', newEvent: 'New event', editEvent: 'Edit event', fTitle: 'Title', fStart: 'Start date', fEnd: 'End date',
      allDay: 'All day', fFrom: 'Start time', fTo: 'End time', repeat: 'Repeat', rNone: 'None', rD: 'Daily', rW: 'Weekly', rM: 'Monthly', rY: 'Yearly', alarm: 'Reminder', aNone: 'None', a0: 'At start', a10: '10 min before', a60: '1 hour before', a1440: '1 day before',
      color: 'Color', ddayPin: 'Show as a countdown at the top', memo: 'Memo', del: 'Delete', cancel: 'Cancel', save: 'Save', settings: 'Settings', country: 'Country (holidays)', lang: 'Language', auto: 'Auto',
      weekStart: 'Week starts on', sun: 'Sunday', mon: 'Monday', backup: 'Backup', exJson: 'Save backup file', exIcs: 'Save calendar file (.ics)', imp: 'Import', done: 'Done',
      privacy: 'Your events and notes stay on this device and are never sent anywhere.', prev: 'Previous month', next: 'Next month', search: 'Search', close: 'Close',
      wd: ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'], noEv: 'No events.', more: ' more', delQ: 'Delete this event?', imported: ' items imported.', impFail: "Couldn't import that file.",
      noRes: 'Nothing found.', upcoming: 'Upcoming events and holidays (60 days)', holRange: 'Holiday data: ', holSrc: 'from official announcements', allDayL: 'All day', noteL: 'Note', dday: 'D-day', remind: 'Reminder',
      titleFmt: function (y, m) { return ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'][m] + ' ' + y; },
      dayFmt: function (d) { return d.toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' }); },
      shortFmt: function (d) { return d.toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric' }); } }
  };

  /* ---------- 저장 ---------- */
  function load() {
    var d = null;
    try { d = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) { d = null; }
    if (!d || typeof d !== 'object') d = {};
    d.ev = Array.isArray(d.ev) ? d.ev : [];
    d.notes = d.notes && typeof d.notes === 'object' ? d.notes : {};
    d.set = d.set && typeof d.set === 'object' ? d.set : {};
    d.fired = d.fired && typeof d.fired === 'object' ? d.fired : {};
    return d;
  }
  var DB = load();
  function save() { try { localStorage.setItem(KEY, JSON.stringify(DB)); } catch (e) { toast('저장 공간이 부족해요 / Storage is full'); } }

  var nav = (navigator.language || 'en').toLowerCase();
  function lang() { var l = DB.set.lang || 'auto'; if (l === 'auto') l = nav.slice(0, 2) === 'ko' ? 'ko' : 'en'; return T[l] ? l : 'en'; }
  function country() {
    if (DB.set.country) return DB.set.country;
    if (/^ko/.test(nav)) return 'KR';
    if (/-us$/.test(nav) || nav === 'en') return 'US';
    return 'KR';
  }
  var L = T[lang()];

  /* ---------- 날짜 도구 ---------- */
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function key(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function parse(k) { var p = String(k || '').split('-'); var d = new Date(+p[0], +p[1] - 1, +p[2]); return isNaN(d) ? null : d; }
  function addDays(d, n) { var x = new Date(d); x.setDate(x.getDate() + n); return x; }
  function dayDiff(a, b) { return Math.round((Date.UTC(b.getFullYear(), b.getMonth(), b.getDate()) - Date.UTC(a.getFullYear(), a.getMonth(), a.getDate())) / 864e5); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function uid() { return Date.now().toString(36) + Math.random().toString(36).slice(2, 8); }
  var TODAY = new Date(); TODAY.setHours(0, 0, 0, 0);

  function holiday(k) {
    var H = (window.HL_HOLIDAYS || {})[country()] || {};
    var h = H[k];
    return h ? { name: lang() === 'ko' ? h[0] : h[1], sub: !!h[2] } : null;
  }

  /* 반복 일정 펼치기: 날짜 하나에 걸리는지 */
  function occursOn(ev, d) {
    var s = parse(ev.d); if (!s) return false;
    var e = parse(ev.e) || s; var len = Math.max(0, dayDiff(s, e));
    var diff = dayDiff(s, d);
    if (diff < 0) return false;
    if (!ev.r) return diff <= len;
    for (var back = 0; back <= len; back++) {
      var x = addDays(d, -back), dd = dayDiff(s, x);
      if (dd < 0) continue;
      if (ev.r === 'd') return true;
      if (ev.r === 'w' && dd % 7 === 0) return true;
      if (ev.r === 'm' && x.getDate() === s.getDate()) return true;
      if (ev.r === 'y' && x.getDate() === s.getDate() && x.getMonth() === s.getMonth()) return true;
    }
    return false;
  }
  function eventsOn(d) {
    return DB.ev.filter(function (ev) { return occursOn(ev, d); }).sort(function (a, b) {
      var ta = a.all ? '' : (a.s || ''), tb = b.all ? '' : (b.s || '');
      return ta < tb ? -1 : ta > tb ? 1 : 0;
    });
  }
  /* 다음 발생일(오늘 포함) */
  function nextOcc(ev, from) {
    var s = parse(ev.d); if (!s) return null;
    if (!ev.r) return dayDiff(from, s) >= 0 ? s : null;
    for (var i = 0; i < 800; i++) { var x = addDays(from, i); if (occursOn(ev, x) && (dayDiff(s, x) >= 0)) return x; }
    return null;
  }

  /* ---------- 상태 ---------- */
  var cur = new Date(TODAY.getFullYear(), TODAY.getMonth(), 1);
  var sel = new Date(TODAY);
  var view = 'month';

  /* ---------- 글자 바꾸기 ---------- */
  function i18n() {
    L = T[lang()];
    document.documentElement.lang = lang();
    document.title = L.appName;
    [].forEach.call(document.querySelectorAll('[data-t]'), function (el) { var v = L[el.getAttribute('data-t')]; if (typeof v === 'string') el.textContent = v; });
    [].forEach.call(document.querySelectorAll('[data-tp]'), function (el) { var v = L[el.getAttribute('data-tp')]; if (v) el.placeholder = v; });
    [].forEach.call(document.querySelectorAll('[data-ta]'), function (el) { var v = L[el.getAttribute('data-ta')]; if (v) el.setAttribute('aria-label', v); });
  }

  /* ---------- 달력 그리기 ---------- */
  function render() {
    var ws = +(DB.set.ws || 0);
    $('title').textContent = L.titleFmt(cur.getFullYear(), cur.getMonth());
    var wk = '';
    for (var i = 0; i < 7; i++) { var w = (i + ws) % 7; wk += '<div class="s' + w + '">' + L.wd[w] + '</div>'; }
    $('wk').innerHTML = wk;
    var first = new Date(cur), start = addDays(first, -((first.getDay() - ws + 7) % 7));
    var html = '';
    for (var c = 0; c < 42; c++) {
      var d = addDays(start, c), k = key(d);
      if (c === 35 && d.getMonth() !== cur.getMonth()) break;
      var h = holiday(k), evs = eventsOn(d), cls = 'c d' + d.getDay();
      if (d.getMonth() !== cur.getMonth()) cls += ' out';
      if (h) cls += ' hol';
      if (!dayDiff(d, TODAY)) cls += ' today';
      if (!dayDiff(d, sel)) cls += ' sel';
      var lab = L.dayFmt(d) + (h ? ', ' + h.name : '') + (evs.length ? ', ' + evs.length + (lang() === 'ko' ? '개 일정' : ' events') : '');
      html += '<button type="button" class="' + cls + '" data-k="' + k + '" aria-label="' + esc(lab) + '"><span class="n"><span>' + d.getDate() + '</span></span>';
      if (h) html += '<span class="h">' + esc(h.name) + '</span>';
      var shown = 0;
      evs.forEach(function (ev) { if (shown < 3) html += '<span class="e" style="background:' + esc(ev.c || COLORS[0]) + '">' + esc((!ev.all && ev.s ? ev.s + ' ' : '') + ev.t) + '</span>'; shown++; });
      if (evs.length > 3) html += '<span class="more">+' + (evs.length - 3) + L.more + '</span>';
      if (evs.length) html += '<span class="dots">' + evs.slice(0, 4).map(function (ev) { return '<i style="background:' + esc(ev.c || COLORS[0]) + '"></i>'; }).join('') + '</span>';
      if (DB.notes[k]) html += '<i class="nt" title="' + esc(L.noteL) + '"></i>';
      html += '</button>';
    }
    $('grid').innerHTML = html;
    $('grid').hidden = view !== 'month'; $('wk').hidden = view !== 'month'; $('agenda').hidden = view !== 'list';
    if (view === 'list') renderAgenda();
    renderDay(); renderDdays();
  }

  function renderAgenda() {
    var out = '<h4>' + esc(L.upcoming) + '</h4>', any = false;
    for (var i = 0; i < 60; i++) {
      var d = addDays(TODAY, i), k = key(d), h = holiday(k), evs = eventsOn(d);
      if (!h && !evs.length && !DB.notes[k]) continue;
      any = true;
      out += '<h4 class="' + (h || d.getDay() === 0 ? 'hd' : '') + '">' + esc(L.shortFmt(d)) + (h ? ' · ' + esc(h.name) : '') + '</h4><ul class="evs">';
      evs.forEach(function (ev) { out += evItem(ev, k); });
      if (DB.notes[k]) out += '<li><button type="button" data-day="' + k + '"><span class="bar" style="background:var(--gold)"></span><span><b>' + esc(L.noteL) + '</b><small>' + esc(DB.notes[k].slice(0, 120)) + '</small></span></button></li>';
      out += '</ul>';
    }
    if (!any) out += '<p class="evs empty">' + esc(L.noEv) + '</p>';
    $('agenda').innerHTML = out;
  }

  function evItem(ev, k) {
    var when = ev.all ? L.allDayL : (ev.s || '') + (ev.u ? '–' + ev.u : '');
    var extra = [];
    if (ev.r) extra.push(L['r' + ev.r.toUpperCase()]);
    if (ev.a !== '' && ev.a != null) extra.push('🔔 ' + L['a' + ev.a]);
    return '<li><button type="button" data-ev="' + esc(ev.id) + '" data-day="' + k + '"><span class="bar" style="background:' + esc(ev.c || COLORS[0]) + '"></span><span><b>' + esc(ev.t) + '</b><small>' + esc(when + (extra.length ? ' · ' + extra.join(' · ') : '')) + (ev.m ? '\n' + esc(ev.m) : '') + '</small></span></button></li>';
  }

  function renderDay() {
    var k = key(sel), h = holiday(k), evs = eventsOn(sel);
    $('dTitle').textContent = L.dayFmt(sel);
    var dd = dayDiff(TODAY, sel);
    $('dSub').textContent = (h ? h.name : '') + (dd && Math.abs(dd) < 1000 ? (h ? ' · ' : '') + (dd > 0 ? 'D-' + dd : 'D+' + (-dd)) : '');
    $('dList').innerHTML = evs.length ? evs.map(function (ev) { return evItem(ev, k); }).join('') : '<li class="empty">' + esc(L.noEv) + '</li>';
    var n = $('note'); if (document.activeElement !== n) n.value = DB.notes[k] || '';
  }

  function renderDdays() {
    var list = DB.ev.filter(function (e) { return e.dd; }).map(function (e) { var x = nextOcc(e, TODAY); return x ? { e: e, x: x, n: dayDiff(TODAY, x) } : null; })
      .filter(Boolean).sort(function (a, b) { return a.n - b.n; }).slice(0, 8);
    var box = $('ddays');
    box.hidden = !list.length;
    box.innerHTML = list.map(function (o) { return '<button type="button" data-go="' + key(o.x) + '"><b>' + (o.n ? 'D-' + o.n : 'D-day') + '</b>' + esc(o.e.t) + '</button>'; }).join('');
  }

  /* ---------- 날짜 고르기 ---------- */
  function pick(k, open) {
    var d = parse(k); if (!d) return;
    sel = d;
    if (d.getMonth() !== cur.getMonth() || d.getFullYear() !== cur.getFullYear()) cur = new Date(d.getFullYear(), d.getMonth(), 1);
    render();
    if (open && matchMedia('(max-width:900px)').matches) $('day').classList.add('open');
  }

  /* ---------- 일정 편집 ---------- */
  var editing = null, colorPick = COLORS[0];
  function swatches() {
    $('fC').innerHTML = COLORS.map(function (c, i) { return '<button type="button" data-c="' + c + '" style="background:' + c + '" aria-label="' + (i + 1) + '" aria-pressed="' + (c === colorPick) + '"></button>'; }).join('');
  }
  function openEd(ev, dayK) {
    editing = ev || null;
    $('edTitle').textContent = ev ? L.editEvent : L.newEvent;
    $('fT').value = ev ? ev.t : '';
    $('fD').value = ev ? ev.d : (dayK || key(sel));
    $('fE').value = ev && ev.e && ev.e !== ev.d ? ev.e : '';
    $('fAll').checked = ev ? !!ev.all : true;
    $('fS').value = ev && ev.s ? ev.s : '09:00'; $('fU').value = ev && ev.u ? ev.u : '10:00';
    $('fR').value = ev ? (ev.r || '') : ''; $('fA').value = ev ? (ev.a == null ? '' : String(ev.a)) : '';
    $('fDd').checked = ev ? !!ev.dd : false; $('fM').value = ev ? (ev.m || '') : '';
    colorPick = ev ? (ev.c || COLORS[0]) : COLORS[0]; swatches();
    $('timeRow').hidden = $('fAll').checked; $('edDel').hidden = !ev;
    $('ed').showModal(); setTimeout(function () { $('fT').focus(); }, 30);
  }
  $('fAll').addEventListener('change', function () { $('timeRow').hidden = this.checked; });
  $('fC').addEventListener('click', function (e) { var b = e.target.closest('[data-c]'); if (!b) return; colorPick = b.getAttribute('data-c'); swatches(); });
  $('edCancel').addEventListener('click', function () { $('ed').close(); });
  $('edDel').addEventListener('click', function () {
    if (!editing || !confirm(L.delQ)) return;
    DB.ev = DB.ev.filter(function (x) { return x.id !== editing.id; }); save(); $('ed').close(); render();
  });
  $('edForm').addEventListener('submit', function (e) {
    var t = $('fT').value.trim(), d = $('fD').value;
    if (!t || !parse(d)) { e.preventDefault(); $('fT').focus(); return; }
    var en = $('fE').value; if (en && dayDiff(parse(d), parse(en)) < 0) en = d;
    var ev = editing || { id: uid() };
    ev.t = t; ev.d = d; ev.e = en || d; ev.all = $('fAll').checked;
    ev.s = ev.all ? '' : $('fS').value; ev.u = ev.all ? '' : $('fU').value;
    ev.r = $('fR').value; ev.a = $('fA').value; ev.c = colorPick; ev.dd = $('fDd').checked; ev.m = $('fM').value.trim();
    if (!editing) DB.ev.push(ev);
    save(); sel = parse(d); cur = new Date(sel.getFullYear(), sel.getMonth(), 1); render();
    if (ev.a !== '') askNotify();
  });

  /* ---------- 노트 (자동 저장) ---------- */
  var nt;
  $('note').addEventListener('input', function () {
    var k = key(sel), v = this.value;
    clearTimeout(nt);
    nt = setTimeout(function () {
      if (v.trim()) DB.notes[k] = v; else delete DB.notes[k];
      save(); $('nSaved').hidden = false; setTimeout(function () { $('nSaved').hidden = true; }, 1400);
      var cell = document.querySelector('.c[data-k="' + k + '"]');
      if (cell) { var i = cell.querySelector('.nt'); if (v.trim() && !i) cell.insertAdjacentHTML('beforeend', '<i class="nt"></i>'); if (!v.trim() && i) i.remove(); }
    }, 350);
  });

  /* ---------- 찾기 ---------- */
  $('searchBtn').addEventListener('click', function () { var b = $('searchBar'); b.hidden = !b.hidden; if (!b.hidden) $('q').focus(); });
  $('q').addEventListener('input', function () {
    var q = this.value.trim().toLowerCase(), r = [];
    if (q) {
      DB.ev.forEach(function (ev) { if ((ev.t + ' ' + (ev.m || '')).toLowerCase().indexOf(q) > -1) r.push({ k: ev.d, t: ev.t, s: L.shortFmt(parse(ev.d)) }); });
      Object.keys(DB.notes).forEach(function (k) { var v = DB.notes[k]; var i = v.toLowerCase().indexOf(q); if (i > -1) r.push({ k: k, t: L.noteL + ' · ' + L.shortFmt(parse(k)), s: v.slice(Math.max(0, i - 20), i + 60) }); });
    }
    $('qres').innerHTML = !q ? '' : (r.length ? r.slice(0, 40).map(function (o) { return '<button type="button" data-go="' + o.k + '">' + esc(o.t) + '<small>' + esc(o.s) + '</small></button>'; }).join('') : '<button type="button" disabled>' + esc(L.noRes) + '</button>');
  });

  /* ---------- 클릭 연결 ---------- */
  document.addEventListener('click', function (e) {
    var g = e.target.closest('[data-go]'); if (g) { pick(g.getAttribute('data-go'), true); $('searchBar').hidden = true; return; }
    var c = e.target.closest('.c[data-k]'); if (c) { pick(c.getAttribute('data-k'), true); return; }
    var evb = e.target.closest('[data-ev]');
    if (evb) { var id = evb.getAttribute('data-ev'), ev = DB.ev.filter(function (x) { return x.id === id; })[0]; if (ev) openEd(ev); return; }
    var db = e.target.closest('[data-day]'); if (db) pick(db.getAttribute('data-day'), true);
  });
  $('prev').addEventListener('click', function () { cur = new Date(cur.getFullYear(), cur.getMonth() - 1, 1); render(); });
  $('next').addEventListener('click', function () { cur = new Date(cur.getFullYear(), cur.getMonth() + 1, 1); render(); });
  $('today').addEventListener('click', function () { pick(key(TODAY), false); });
  $('addBtn').addEventListener('click', function () { openEd(null); });
  $('dAdd').addEventListener('click', function () { openEd(null, key(sel)); });
  $('dClose').addEventListener('click', function () { $('day').classList.remove('open'); });
  $('vMonth').addEventListener('click', function () { view = 'month'; $('vMonth').setAttribute('aria-selected', 'true'); $('vList').setAttribute('aria-selected', 'false'); render(); });
  $('vList').addEventListener('click', function () { view = 'list'; $('vList').setAttribute('aria-selected', 'true'); $('vMonth').setAttribute('aria-selected', 'false'); render(); });
  document.addEventListener('keydown', function (e) {
    if (/INPUT|TEXTAREA|SELECT/.test((e.target || {}).tagName || '') || document.querySelector('dialog[open]')) return;
    if (e.key === 'ArrowLeft') $('prev').click(); else if (e.key === 'ArrowRight') $('next').click();
    else if (e.key === 't' || e.key === 'T') $('today').click(); else if (e.key === 'n' || e.key === 'N') { e.preventDefault(); openEd(null); }
  });
  /* 휴대폰: 좌우로 밀어 달 넘기기 */
  var sx = null;
  $('calWrap').addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
  $('calWrap').addEventListener('touchend', function (e) { if (sx == null) return; var dx = e.changedTouches[0].clientX - sx; sx = null; if (Math.abs(dx) > 60) (dx < 0 ? $('next') : $('prev')).click(); });

  /* ---------- 설정 ---------- */
  function fillCountries() {
    $('sC').innerHTML = COUNTRIES.map(function (c) { return '<option value="' + c[0] + '">' + (lang() === 'ko' ? c[1] : c[2]) + '</option>'; }).join('');
    $('sC').value = country();
    var R = (window.HL_HOLIDAY_RANGE || {})[country()];
    $('sCHint').textContent = R ? L.holRange + R[0] + ' ~ ' + R[1] + ' (' + L.holSrc + ')' : '';
  }
  $('setBtn').addEventListener('click', function () { fillCountries(); $('sL').value = DB.set.lang || 'auto'; $('sW').value = String(DB.set.ws || 0); $('st').showModal(); });
  $('sC').addEventListener('change', function () { DB.set.country = this.value; save(); fillCountries(); render(); });
  $('sL').addEventListener('change', function () { DB.set.lang = this.value; save(); i18n(); fillCountries(); render(); });
  $('sW').addEventListener('change', function () { DB.set.ws = +this.value; save(); render(); });

  function download(name, text, type) {
    var b = new Blob([text], { type: type }), a = document.createElement('a');
    a.href = URL.createObjectURL(b); a.download = name; document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }
  $('exJson').addEventListener('click', function () { download('honglife-calendar-backup-' + key(new Date()) + '.json', JSON.stringify({ app: 'honglife-calendar', v: 1, ev: DB.ev, notes: DB.notes }, null, 1), 'application/json'); });
  function icsEsc(s) { return String(s || '').replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\r?\n/g, '\\n'); }
  $('exIcs').addEventListener('click', function () {
    var out = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Hong Life//Calendar//KO', 'CALSCALE:GREGORIAN'];
    DB.ev.forEach(function (ev) {
      var d = ev.d.replace(/-/g, ''), e = addDays(parse(ev.e || ev.d), 1);
      out.push('BEGIN:VEVENT', 'UID:' + ev.id + '@honglifecalc', 'SUMMARY:' + icsEsc(ev.t));
      if (ev.all || !ev.s) out.push('DTSTART;VALUE=DATE:' + d, 'DTEND;VALUE=DATE:' + key(e).replace(/-/g, ''));
      else { out.push('DTSTART:' + d + 'T' + ev.s.replace(':', '') + '00'); if (ev.u) out.push('DTEND:' + (ev.e || ev.d).replace(/-/g, '') + 'T' + ev.u.replace(':', '') + '00'); }
      if (ev.r) out.push('RRULE:FREQ=' + { d: 'DAILY', w: 'WEEKLY', m: 'MONTHLY', y: 'YEARLY' }[ev.r]);
      if (ev.m) out.push('DESCRIPTION:' + icsEsc(ev.m));
      out.push('END:VEVENT');
    });
    out.push('END:VCALENDAR');
    download('honglife-calendar.ics', out.join('\r\n'), 'text/calendar');
  });
  $('imp').addEventListener('change', function () {
    var f = this.files && this.files[0]; if (!f) return; var self = this;
    f.text().then(function (txt) {
      var n = 0;
      if (/^\s*\{/.test(txt)) {
        var j = JSON.parse(txt);
        (j.ev || []).forEach(function (ev) { if (ev && ev.t && parse(ev.d) && !DB.ev.some(function (x) { return x.id === ev.id; })) { DB.ev.push(ev); n++; } });
        Object.keys(j.notes || {}).forEach(function (k) { if (parse(k) && !DB.notes[k]) { DB.notes[k] = String(j.notes[k]); n++; } });
      } else {
        txt.replace(/\r?\n[ \t]/g, '').split('BEGIN:VEVENT').slice(1).forEach(function (b) {
          var g = function (re) { var m = b.match(re); return m ? m[1].trim() : ''; };
          var t = g(/\nSUMMARY[^:]*:(.*)/), ds = g(/\nDTSTART[^:]*:(\d{8})/), tm = g(/\nDTSTART[^:]*:\d{8}T(\d{4})/);
          if (!t || !ds) return;
          var d = ds.slice(0, 4) + '-' + ds.slice(4, 6) + '-' + ds.slice(6, 8);
          var rr = g(/\nRRULE:FREQ=(\w+)/);
          DB.ev.push({ id: uid(), t: t.replace(/\\,/g, ',').replace(/\\;/g, ';').replace(/\\n/g, ' '), d: d, e: d, all: !tm, s: tm ? tm.slice(0, 2) + ':' + tm.slice(2) : '', u: '', r: { DAILY: 'd', WEEKLY: 'w', MONTHLY: 'm', YEARLY: 'y' }[rr] || '', a: '', c: COLORS[0], dd: false, m: g(/\nDESCRIPTION:(.*)/).replace(/\\n/g, '\n').replace(/\\,/g, ',') });
          n++;
        });
      }
      save(); render(); toast(n + L.imported);
    }).catch(function () { toast(L.impFail); }).then(function () { self.value = ''; });
  });

  /* ---------- 알림 ---------- */
  function notify(title, body) {
    try {
      var tn = window.__TAURI__ && window.__TAURI__.notification;
      if (tn && tn.sendNotification) { tn.sendNotification({ title: title, body: body }); return; }
    } catch (e) {}
    try { if ('Notification' in window && Notification.permission === 'granted') new Notification(title, { body: body, icon: 'img/pet-retr.svg' }); else toast(title + ' · ' + body); } catch (e) { toast(title + ' · ' + body); }
  }
  function askNotify() {
    try {
      var tn = window.__TAURI__ && window.__TAURI__.notification;
      if (tn && tn.requestPermission) { tn.isPermissionGranted().then(function (ok) { if (!ok) tn.requestPermission(); }); return; }
      if ('Notification' in window && Notification.permission === 'default') Notification.requestPermission();
    } catch (e) {}
  }
  function tick() {
    var now = new Date(), t0 = new Date(now); t0.setHours(0, 0, 0, 0);
    for (var off = 0; off <= 1; off++) {
      var d = addDays(t0, off), k = key(d);
      eventsOn(d).forEach(function (ev) {
        if (ev.a === '' || ev.a == null) return;
        var hm = (ev.all || !ev.s) ? '09:00' : ev.s, p = hm.split(':');
        var at = new Date(d.getFullYear(), d.getMonth(), d.getDate(), +p[0], +p[1]); at = new Date(at.getTime() - (+ev.a) * 60000);
        var fk = ev.id + '|' + k;
        if (now >= at && now - at < 6 * 3600e3 && !DB.fired[fk]) {
          DB.fired[fk] = 1; save();
          notify(L.remind + ' · ' + ev.t, L.shortFmt(d) + ' ' + (ev.all ? L.allDayL : ev.s));
        }
      });
    }
  }

  var tt; function toast(m) { var t = $('toast'); t.textContent = m; t.hidden = false; clearTimeout(tt); tt = setTimeout(function () { t.hidden = true; }, 3200); }

  i18n(); render(); tick(); setInterval(tick, 30000);
  document.addEventListener('visibilitychange', function () { if (!document.hidden) { var n = new Date(); n.setHours(0, 0, 0, 0); if (dayDiff(TODAY, n)) { TODAY = n; render(); } tick(); } });
})();
