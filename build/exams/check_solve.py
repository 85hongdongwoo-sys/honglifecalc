"""시험 정답 끝까지 대조 (2026-12-23) — 원본 정답 → 공개 자료 → 회차 페이지 정답표 → 풀기 창 채점 → 글쓰기 창 점수 합계.
사용:  python3 build/exams/check_solve.py <사이트 폴더> [나라 ...] [--no-browser] [--quiet]
  예:  python3 build/exams/check_solve.py /home/claude/_site_test br
하나라도 어긋나면 끝 코드 1. 자세한 설명: build/exams/CHECK_SOLVE.md

점검 내용 (공개된 모든 회차·영역·외국어 선택마다)
 1) 원본(build/exams/<cc>/<slug>.json, gen_exams 의 norm_key 로 정리) == 공개 자료(data/*.json) 문항별.
    무효('*')·채점 제외('-')·어느 것이든('A|C')·모두('CE')·개수('2of:ADE') 유지, 외국어 선택 구간·caderno 순서,
    원본의 annulled/withdrawn/multi_correct/excluded_items/pilot_items 가 실제로 반영됐는지(생성기가 모르는 칸 포함).
 2) 회차 페이지 정답표(button.gc2 "gab. X") == 공개 정답, 풀기·글쓰기 링크.
 3) 풀기 창(headless chromium): 전부 정답 → 만점(무효는 정답, 제외는 빼고), 전부 오답 → 무효 개수만,
    섞어 찍기 → 파이썬 계산과 같음(맞음·틀림·빈칸·영역별·틀린 번호·문항 색·정답 표시),
    외국어 선택 바꾸기 → 1~5번 정답이 바뀌는지, 시간 끝 자동 채점 == 직접 채점.
 4) 글쓰기 창: 항목 점수 합계(전부 최고점 = 만점, 전부 0 = 0, 섞기 = 합).
"""
import functools, glob, hashlib, http.server, json, os, random, re, sys, threading

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(BUILD, 'pages'))
sys.path.insert(0, os.path.join(BUILD, 'redesign'))
import gen_exams as G  # noqa: E402  (생성기 자신의 정리 함수를 그대로 씀)
import rdlib as R  # noqa: E402

KNOWN_ROUND = {'only_scored',  # 화면의 문항 수에서 withdrawn 을 뺄지(표시만, 채점과 무관 — gen_exams.nqs, zh 2026-12-26)
               'year', 'label_local', 'date', 'duration_min', 'sections', 'files', 'key', 'key_items', 'key_multi', 'multi_correct',
               'withdrawn', 'annulled', 'key_variants', 'key_src', 'key_checked', 'essay_parts', 'merged_from', 'key_status_local', 'key_note_local', 'set_local', 'citations',
               'notes_local', 'applicants', 'label', 'todo_local', 'options', 'options_per_item', 'pilot_answers', 'label_alt_local', 'key_checked_src'}
# 채점에 영향을 주는데 norm_key 가 읽지 않는 칸 → 반영 안 됐으면 어긋남
DROP_FIELDS = ('excluded_items', 'pilot_items')


# ------------------------------------------------------------------ 채점 규칙 (REVIEW_1223.md 3-2, 화면 코드와 따로 씀)
def letters(k):
    k = k or ''
    if k.startswith('num:'):
        return set()
    k = re.sub(r'^([A-Z]*)\+?\d+of:', r'\1', k)
    return set(k.replace('|', ''))


def nnum(s):
    """화면 코드 nnum 과 같은 규칙: 전각·공백·쉼표 소수점·앞뒤 0 정리"""
    t = ''.join(chr(ord(c) - 65248) if c in '０１２３４５６７８９．，－' else c for c in str(s or ''))
    t = re.sub(r'\s', '', t).replace('\u2212', '-').replace('\u2013', '-')
    t = t.replace(',', '') if ('.' in t and ',' in t) else t.replace(',', '.', 1)
    if not re.match(r'^[+-]?(\d+\.?\d*|\.\d+)$', t):
        return t
    neg = t[0] == '-'
    t = t.lstrip('+-')
    i, _, f = t.partition('.')
    i = i.lstrip('0') or '0'
    f = f.rstrip('0')
    v = i + ('.' + f if f else '')
    return ('-' if neg and v != '0' else '') + v


def judge(k, a):
    if (k or '').startswith('num:'):
        t = nnum(a)
        return 'blank' if not t else ('ok' if t == nnum(k[4:]) else 'no')
    a = ''.join(sorted(a or ''))
    if k == '-':
        return 'x'
    if k == '*':
        return 'ok'
    if not a:
        return 'blank'
    if '|' in k:
        return 'ok' if a in [''.join(sorted(x)) for x in k.split('|')] else 'no'
    m = re.match(r'^([A-Z]+)\+(\d+)of:(.+)$', k)
    if m:
        rest = [c for c in a if c not in m.group(1)]
        return 'ok' if set(m.group(1)) <= set(a) and len(rest) == int(m.group(2)) and set(rest) <= set(m.group(3)) else 'no'
    m = re.match(r'^(\d+)of:(.+)$', k)
    if m:
        return 'ok' if len(a) == int(m.group(1)) and len(set(a)) == len(a) and set(a) <= set(m.group(2)) else 'no'
    return 'ok' if a == ''.join(sorted(k)) else 'no'


def is_multi(k, opts=''):
    """화면 코드와 같은 뜻: 'CE'·'14'(모두), '14|25'(두 개 조합 중 하나), 개수형"""
    k = k or ''
    if k.startswith('num:'):
        return False
    return bool(re.match(r'^[A-Z]{2,}$', k)) or 'of:' in k or any(len(x) > 1 and set(x) <= set(opts) for x in k.split('|'))


def sn(n):
    n = str(n or '').split(',')[0]
    if n.count('(') > n.count(')'):  # 'Physics (A 1-35, B 36-50)' → 'Physics' (화면 코드·생성기 short_sec 과 같음)
        n = n.split(' (')[0]
    return re.sub(r'\s+e suas Tecnologias$', '', n)


def skipped(secs, marks):
    """영역 "attempt": {from,to,n} — NTA 규칙: 그 구간에서 먼저 답한 n개만 채점. 덜 답했으면 앞의 안 푼 문항을 빈칸으로 채우고 나머지는 채점 제외"""
    sk = set()
    for s_ in secs:
        a = s_.get('attempt')
        if not a:
            continue
        rng = range(a['from'], a['to'] + 1)
        ans = [q for q in rng if marks.get(q)]
        un = [q for q in rng if not marks.get(q)]
        keep = set(ans[:a['n']] + un[:max(0, a['n'] - len(ans))])
        sk |= {q for q in rng if q not in keep}
    return sk


def expect(keyof, qs, secs, marks, pts=None):
    ok = no = bl = 0
    wrong, by, st = [], {}, {}
    sk = skipped(secs, marks)
    for q in qs:
        k = keyof(q)
        j = 'x' if q in sk else judge(k, marks.get(q, ''))
        st[q] = j
        sec = next(s for s in secs if s['from'] <= q <= s['to'])
        nm = sn(sec.get('name_local'))
        by.setdefault(nm, [0, 0])
        if j == 'x':
            continue
        by[nm][1] += 1
        if j == 'ok':
            ok += 1
            by[nm][0] += 1
        elif j == 'no':
            no += 1
            wrong.append(q)
        else:
            bl += 1
            wrong.append(q)
    out = {'ok': ok, 'no': no, 'bl': bl, 'wrong': wrong, 'by': by, 'st': st}
    if pts:  # 점수 = 맞음×정답점수 − 틀림×감점, 만점 = 채점 문항 수×정답점수
        out['sc'], out['mx'] = ok * pts[0] - no * pts[1], (ok + no + bl) * pts[0]
    return out


def num_forms(v):
    """같은 값의 여러 적기: 그대로, 쉼표 소수점, 뒤 0 붙이기, 앞 0 붙이기"""
    n = nnum(v)  # 공식 표기가 '1,5' 처럼 쉼표여도 다른 적기는 정리한 값에서 만듦
    neg, b = n.startswith('-'), n.lstrip('-')
    return [v, n.replace('.', ',') if '.' in n else n, n + ('0' if '.' in n else '.0'), ('-' if neg else '') + '0' + b]


def correct_marks(k, opts, turn):
    """공식 정답 그대로 찍기. 어느 것이든은 turn 번째 보기, 개수형은 앞에서 n개, 무효는 번갈아 빈칸/아무 글자."""
    if k.startswith('num:'):
        f = num_forms(k[4:])
        return f[turn % len(f)]
    if k == '-':
        return ''
    if k == '*':
        return opts[turn % len(opts)] if turn % 2 else ''
    if '|' in k:
        alts = k.split('|')
        return alts[turn % len(alts)]
    m = re.match(r'^([A-Z]+)\+(\d+)of:(.+)$', k)
    if m:
        pool = [c for c in m.group(3) if c not in m.group(1)]
        s = turn % len(pool)
        return m.group(1) + ''.join((pool[s:] + pool[:s])[:int(m.group(2))])
    m = re.match(r'^(\d+)of:(.+)$', k)
    if m:
        pool = m.group(2)
        n = int(m.group(1))
        s = turn % len(pool)
        return ''.join((pool[s:] + pool[:s])[:n])
    return k


def wrong_marks(k, opts):
    if k == '-':
        return ''
    if k.startswith('num:'):
        import decimal
        try:
            return str(decimal.Decimal(nnum(k[4:])) + 1)
        except decimal.InvalidOperation:
            return '9' + k[4:]
    if k == '*':
        return opts[0]
    m = re.match(r'^([A-Z]+)\+(\d+)of:(.+)$', k)
    if m:
        return m.group(1)  # 고정 글자만 (하나 모자람)
    bad = [o for o in opts if o not in letters(k)]
    if bad:
        return bad[0]
    if is_multi(k, opts) and len(k) > 1 and '|' not in k and 'of:' not in k:
        return k[0]  # 모두 골라야 하는데 하나만
    return ''  # 모든 보기가 정답이라 틀릴 수 없음 → 빈칸


def row_opts(pr, data, q):
    io = pr.get('item_opts') or {}
    return io.get(str(q)) or pr.get('options') or data.get('options') or 'ABCDE'


def same_mark(k, v):
    return (v or '') if (k or '').startswith('num:') else ''.join(sorted(v or ''))


# ------------------------------------------------------------------ 1) 원본 vs 공개 자료
def plan(site, cc, D):
    """생성기 자신의 build() 로 공개될 회차·자료를 만든다 (같은 규칙, 같은 코드)."""
    info = G.build(site, D, {}, {}, '', '')
    out = {}
    for e in info['published']:
        for pg in e['_pages']:
            out[pg['data']] = (e, pg, G.page_data(site, D, e, pg))
    return out


KEY_RE = r'^(\*|-|num:[^\s]+|\d+of:[{o}]+|[{o}]+\+\d+of:[{o}]+|[{o}]+(\|[{o}]+)*)$'


def check_source(e, pg, want, data, errs):
    if want != data:
        for k in sorted(set(want) | set(data)):
            if k != 'rounds' and want.get(k) != data.get(k):
                errs.append('자료 칸 "%s" 다름: 생성기 %s / 공개 %s' % (k, str(want.get(k))[:60], str(data.get(k))[:60]))
        if len(want.get('rounds', [])) != len(data.get('rounds', [])):
            errs.append('caderno 수 다름: 생성기 %d / 공개 %d' % (len(want['rounds']), len(data['rounds'])))
    for ri, (cad, r) in enumerate(pg['rounds']):
        if ri >= len(data['rounds']):
            break
        pr, wr = data['rounds'][ri], want['rounds'][ri]
        tag = '[%s]' % (cad or r.get('label_local'))
        for k in sorted(set(pr) | set(wr)):
            if k != 'key' and pr.get(k) != wr.get(k):
                errs.append('%s 칸 "%s" 다름(생성기 %s / 공개 %s)' % (tag, k, str(wr.get(k))[:50], str(pr.get(k))[:50]))
        q0, q1 = G.qrange(r)
        want_k, got = wr.get('key'), pr.get('key')
        if (want_k is None) != (got is None):
            errs.append('%s 정답 있음/없음 다름' % tag)
        if want_k and got:
            if len(got) != q1 - q0 + 1:
                errs.append('%s 정답 길이 %d ≠ 문항 수 %d' % (tag, len(got), q1 - q0 + 1))
            for i, (a, b) in enumerate(zip(want_k, got)):
                if a != b:
                    errs.append('%s %d번 원본 %s / 공개 %s' % (tag, q0 + i, a, b))
        if got:
            # 원본 칸이 정말 반영됐는지 (norm_key 와 따로 확인)
            def at(q):
                i = int(q) - q0
                return got[i] if 0 <= i < len(got) else None
            for q in r.get('annulled') or []:
                if at(q) not in ('*', '-'):
                    errs.append('%s %s번 무효(annulled)인데 공개 정답 %s' % (tag, q, at(q)))
            for q in r.get('withdrawn') or []:
                if at(q) != '-':
                    errs.append('%s %s번 철회(withdrawn)인데 공개 정답 %s' % (tag, q, at(q)))
            for q, v in (r.get('multi_correct') or {}).items():
                if at(q) is None or set(at(q).split('|')) != set(str(v).replace('|', '')):
                    errs.append('%s %s번 복수정답 %s 인데 공개 %s' % (tag, q, v, at(q)))
            for f in DROP_FIELDS:
                for q in r.get(f) or []:
                    if at(q) != '-':
                        errs.append('%s %s번 %s(채점 제외)인데 공개 정답 %s — 생성기가 이 칸을 안 읽음' % (tag, q, f, at(q)))
            raw = r.get('key_items') or r.get('key_multi') or r.get('key')
            raw = list(raw) if isinstance(raw, str) else list(raw or [])
            for i, x in enumerate(raw[:len(got)]):
                if str(x) in ('*', '-') and got[i] != str(x) and not (str(x) == '*' and got[i] == '-'):
                    errs.append('%s %d번 원본 "%s" 인데 공개 %s' % (tag, q0 + i, x, got[i]))
            for i, k in enumerate(got):
                o = re.escape(row_opts(pr, data, q0 + i))
                if not re.match(KEY_RE.format(o=o), k):
                    errs.append('%s %d번 정답 "%s" 를 풀기 창 보기(%s)로 찍을 수 없음' % (tag, q0 + i, k, row_opts(pr, data, q0 + i)))
        extra = [f for f in set(r) - KNOWN_ROUND - set(DROP_FIELDS) if re.search(r'item|key|excl|pilot|drop|withdr|annul|option|multi|slot|score|correct', f)]
        if extra:
            errs.append('%s 생성기가 모르는 칸: %s (채점 영향 확인 필요)' % (tag, ', '.join(sorted(extra))))
        for v in pr.get('variants') or []:
            if len(v['key']) != v['to'] - v['from'] + 1:
                errs.append('%s 선택 %s 정답 길이 %d ≠ %d–%d' % (tag, v['name'], len(v['key']), v['from'], v['to']))
            if not any(s['from'] <= v['from'] and v['to'] <= s['to'] for s in pr['sections']):
                errs.append('%s 선택 %s 구간 %d–%d 이 한 영역 안에 없음' % (tag, v['name'], v['from'], v['to']))
        gv = pr.get('variants') or []
        if gv and got:
            main = got[gv[0]['from'] - q0:gv[0]['to'] - q0 + 1]
            if not any(list(v['key']) == main for v in gv):
                errs.append('%s 기본 정답 %d–%d 이 어느 선택과도 같지 않음' % (tag, gv[0]['from'], gv[0]['to']))


# ------------------------------------------------------------------ 2) 회차 페이지 정답표
def check_page(site, data, df, cfg, links, errs):
    fp = os.path.join(site, data['page'].lstrip('/'))
    if fp.endswith('/'):
        fp += 'index.html'
    if not os.path.exists(fp):
        errs.append('회차 페이지 없음 %s' % data['page'])
        return
    h = open(fp, encoding='utf-8').read()
    blocks = re.split(r'<section class="gt rd-cad(?: hs[wptr])?"', h)[1:]
    if len(blocks) != len(data['rounds']):
        errs.append('페이지 caderno 칸 %d ≠ 자료 %d' % (len(blocks), len(data['rounds'])))
    for ri, (b, pr) in enumerate(zip(blocks, data['rounds'])):
        tag = '[%s]' % pr['label']
        k = pr.get('key')
        q0 = pr['sections'][0]['from']
        if k:
            cells = re.findall(r'<button type="button" class="gc2(?: hs)?" data-s="(\d+)" data-q="(\d+)"[^>]*><b>(\d+)</b><span>([^<]*)</span>', b)
            seen = {}
            for s, q, q2, lab in cells:
                q = int(q)
                seen[q] = seen.get(q, 0) + 1
                v = k[q - q0]
                shown = cfg['annulled'] if v == '*' else (cfg['open_item'] if v == '-' else (v[4:] if v.startswith('num:') else v.replace('|', '/')))
                want = '%s %s' % (cfg['gab'], shown)
                lab = lab.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&quot;', '"').replace('&#x27;', "'")
                m_of = re.match(r'^(?:([A-Z]+)\+)?(\d+)of:([A-Z0-9]+)$', v)
                if m_of:  # '2of:ADE' 는 그 나라 말로 '2 aus ADE' 처럼 보임 (gen_exams.py 최종 검토 2026-12-23)
                    want = lab if (lab.startswith(cfg['gab'] + ' ') and all(x in lab for x in m_of.groups() if x) and 'of:' not in lab) else want
                if lab != want or int(q2) != q:
                    errs.append('%s 정답표 %d번 "%s" ≠ "%s"' % (tag, q, lab, want))
                sec = pr['sections'][int(s)] if int(s) < len(pr['sections']) else None
                if not sec or not sec['from'] <= q <= sec['to']:
                    errs.append('%s 정답표 %d번 영역 탭 %s 틀림' % (tag, q, s))
            allq = [q for s in pr['sections'] for q in range(s['from'], s['to'] + 1)]
            miss = [q for q in allq if seen.get(q) != 1]
            if miss:
                errs.append('%s 정답표 빠짐/중복 %s' % (tag, miss[:10]))
            for v in pr.get('variants') or []:
                nm = (cfg.get('lang_opts') or {}).get(v['name'], v['name'])
                if nm not in b:
                    errs.append('%s 외국어 선택 "%s" 안내 없음' % (tag, nm))
            for si in range(len(pr['sections'])):
                u = '%s?f=%s&amp;r=%d&amp;s=%d"' % (links['solve'], df, ri, si)
                if u not in b and u.replace('&amp;', '&') not in b:
                    errs.append('%s 영역 %d 풀기 링크 없음' % (tag, si))
        u = '%s?f=%s&amp;r=%d' % (links['essay'], df, ri)
        has_e = (u + '"') in b or (u.replace('&amp;', '&') + '"') in b or (u + '#') in b
        if bool(pr.get('essay')) != has_e:
            errs.append('%s 글쓰기 링크 %s' % (tag, '없음' if pr.get('essay') else '있으면 안 됨'))


# ------------------------------------------------------------------ 3) 풀기 창
JS_MARK = """(m) => { const miss=[]; for (const [q,s] of Object.entries(m)) { const r=document.querySelector('.q2[data-q="'+q+'"]');
  if(!r){miss.push(q);continue;} const n=r.querySelector('input.qnum');
  if(n){ n.focus(); n.value=s; n.dispatchEvent(new Event('input',{bubbles:true})); n.blur(); continue; }
  for (const c of s){ const b=r.querySelector('button[data-o="'+c+'"]'); if(!b){miss.push(q+':'+c);continue;} b.click(); } }
  const back={}, ro={}; document.querySelectorAll('.q2').forEach(r=>{ const n=r.querySelector('input.qnum');
    const v = n ? n.value : [...r.querySelectorAll('button.on')].map(b=>b.dataset.o).join(''); if(v) back[r.dataset.q]=v;
    ro[r.dataset.q] = n ? 'num' : [...r.querySelectorAll('button[data-o]')].map(b=>b.dataset.o).join(''); });
  return {miss, back, ro}; }"""
JS_READ = """() => { const res=document.querySelector('#rx-res'); if(!res||!res.classList.contains('on')) return null;
  const t=[...res.querySelectorAll('.tiles b')].map(x=>+x.textContent); const ps=[...res.querySelectorAll('p.wr')];
  const by=ps[0]?ps[0].textContent.replace(/^[^:]*:\\s*/,''):''; let wrong=[]; ps.forEach(p=>{ if(p.querySelector('a')) wrong=[...p.querySelectorAll('a')].map(a=>+a.textContent); });
  const rows={}; document.querySelectorAll('.q2').forEach(r=>{ const n=r.querySelector('input.qnum');
    rows[r.dataset.q]={c:['ok','no','x'].filter(c=>r.classList.contains(c)).join(''), key: n ? (n.title||'') : [...r.querySelectorAll('button.key')].map(b=>b.dataset.o).join('')}; });
  const sc=res.querySelector('.tiles .sc b'), mx=res.querySelector('.tiles .sc .mx');
  return {ok:t[0],no:t[1],bl:t[2],sc:sc?+sc.textContent.replace(',','.'):null,mx:mx?mx.textContent:null,by,wrong,tu:!!res.querySelector('.tu'),rows,cnt:(document.querySelector('#rx-cnt')||{}).textContent}; }"""


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


class QuietServer(http.server.ThreadingHTTPServer):
    def handle_error(self, request, client_address):  # 다음 시험으로 넘어가며 끊긴 연결(Broken pipe)은 무시
        pass


class Browser:
    """chromium 하나. 보통 풀기는 한 탭을 계속 씀(빠름, 열 때마다 저장소 비움), 시간 끝 시험만 가짜 시계를 쓰는 새 창."""
    def __init__(self, site):
        from playwright.sync_api import sync_playwright
        self.pw = sync_playwright().start()
        self.b = self.pw.chromium.launch()
        self.jserr = []
        self.srvs = []
        self.base = self.serve(site)
        self.ctx = self._ctx()
        self.pg = self.ctx.new_page()
        self.pg.on('pageerror', lambda e: self.jserr.append(str(e)))

    def serve(self, root):
        srv = QuietServer(('127.0.0.1', 0), functools.partial(QuietHandler, directory=root))
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.srvs.append(srv)
        return 'http://127.0.0.1:%d' % srv.server_address[1]

    def _ctx(self):
        ctx = self.b.new_context()
        # 바깥 주소(공식 PDF·광고 등)와 그림·글꼴·CSS 는 막음 — 채점에는 문서·스크립트·자료만 필요 (빠르게)
        ctx.route(re.compile(r'^(?!http://127\.0\.0\.1)|\.(svg|png|jpe?g|webp|gif|ico|woff2?|css)(\?|$)'), lambda route: route.abort())
        ctx.add_init_script('try{localStorage.clear()}catch(e){}')  # 이어 풀기·기록이 다음 시험에 섞이지 않게
        return ctx

    def page(self, path, clock=False):
        """(닫을 것, 탭) — clock 이면 새 창, 아니면 같은 탭"""
        if clock:
            ctx = self._ctx()
            pg = ctx.new_page()
            pg.on('pageerror', lambda e: self.jserr.append(str(e)))
            pg.clock.install()
            pg.goto(self.base + path, wait_until='domcontentloaded')
            return ctx, pg
        self.n = getattr(self, 'n', 0) + 1
        if self.n % 40 == 0:  # 한 탭을 오래 쓰면 메모리가 2 GB 넘게 자라 창이 꺼짐 → 40쪽마다 새 창 (2026-12-25)
            self.ctx.close()
            self.ctx = self._ctx()
            self.pg = self.ctx.new_page()
            self.pg.on('pageerror', lambda e: self.jserr.append(str(e)))
        self.pg.goto(self.base + path, wait_until='domcontentloaded')
        return None, self.pg

    def close(self):
        self.ctx.close()
        self.b.close()
        self.pw.stop()
        for s_ in self.srvs:
            s_.shutdown()


def by_text(by):
    return ' · '.join('%s %d/%d' % (k, v[0], v[1]) for k, v in by.items())


def run_solve(B, solve, df, ri, si, pr, vari, marks, timeup=False, switch_to=None):
    path = '%s?f=%s&r=%d%s' % (solve, df, ri, '' if si is None else '&s=%d' % si)
    ctx, pg = B.page(path, clock=timeup)
    try:
        pg.wait_for_selector('#rx-grid .q2', state='attached', timeout=15000)
        if vari:
            pg.select_option('#rx-var', vari)
        r = pg.evaluate(JS_MARK, {str(q): v for q, v in marks.items() if v})
        if switch_to:
            pg.select_option('#rx-var', switch_to)
        if timeup:
            secs = [pr['sections'][si]] if si is not None else pr['sections']
            qn = sum(s['to'] - s['from'] + 1 for s in secs)
            tot = pr['sections'][-1]['to'] - pr['sections'][0]['from'] + 1
            full = round(pr['min'] * 60 * qn / tot)
            pg.clock.fast_forward((full + 3) * 1000)
            pg.wait_for_timeout(50)
        else:
            pg.evaluate("() => document.getElementById('rx-fin').click()")
        res = pg.evaluate(JS_READ)
        varopts = pg.evaluate("() => [...document.querySelectorAll('#rx-var option')].map(o=>o.value)")
        return r, res, varopts
    finally:
        if ctx:
            ctx.close()


def compare(tag, exp, got, keyof, qs, r, marks, errs, pr, data, timeup=False):
    if got is None:
        errs.append('%s 채점 결과가 안 나옴' % tag)
        return
    for q in qs:  # 답안지 보기 버튼 = 그 문항 보기 목록 / 숫자 문항은 입력 칸
        want_o = 'num' if keyof(q).startswith('num:') else row_opts(pr, data, q)
        if r['ro'].get(str(q)) != want_o:
            errs.append('%s %d번 답안지 보기 "%s" ≠ "%s"' % (tag, q, r['ro'].get(str(q)), want_o))
    want_back = {str(q): same_mark(keyof(q), v) for q, v in marks.items() if v}
    gb = {q: same_mark(keyof(int(q)), v) for q, v in r['back'].items()}
    if gb != want_back:
        bad = [q for q in set(gb) | set(want_back) if gb.get(q) != want_back.get(q)][:5]
        errs.append('%s 답안지에 찍은 것이 그대로 안 남음 (%s)' % (tag, ', '.join('%s번 %s→%s' % (q, want_back.get(q, ''), gb.get(q, '')) for q in bad)))
    for k in ('ok', 'no', 'bl'):
        if got[k] != exp[k]:
            errs.append('%s %s 화면 %s / 계산 %s' % (tag, {'ok': '맞음', 'no': '틀림', 'bl': '빈칸'}[k], got[k], exp[k]))
    if data.get('pts'):
        if got.get('sc') != exp['sc'] or not re.match(r'^/\s*%d$' % exp['mx'], (got.get('mx') or '').strip()):
            errs.append('%s 점수 화면 %s %s / 계산 %s / %s' % (tag, got.get('sc'), got.get('mx'), exp['sc'], exp['mx']))
    elif got.get('sc') is not None:
        errs.append('%s 점수 칸이 없어야 하는데 보임' % tag)
    if got['by'].strip() != by_text(exp['by']).strip():
        errs.append('%s 영역별 화면 "%s" / 계산 "%s"' % (tag, got['by'], by_text(exp['by'])))
    if got['wrong'] != exp['wrong']:
        errs.append('%s 틀린 번호 목록 다름' % tag)
    if timeup and not got['tu']:
        errs.append('%s 시간 끝 안내 없음' % tag)
    for q in qs:
        row = got['rows'].get(str(q))
        if not row:
            errs.append('%s %d번 줄 없음' % (tag, q))
            continue
        j = exp['st'][q]
        if row['c'] != {'ok': 'ok', 'x': 'x'}.get(j, 'no'):
            errs.append('%s %d번 색 %s / 계산 %s' % (tag, q, row['c'], j))
        k = keyof(q)
        if k.startswith('num:'):
            if row['key'] != k[4:]:
                errs.append('%s %d번 채점 후 정답 값 "%s" ≠ 공식 "%s"' % (tag, q, row['key'], k[4:]))
            continue
        kl = '' if (k in ('*', '-') or 'of:' in k) else ''.join(sorted(letters(k)))
        if ''.join(sorted(row['key'])) != kl:
            errs.append('%s %d번 채점 후 정답 표시 "%s" ≠ 공식 "%s"' % (tag, q, row['key'], k))


def check_solve(B, solve, df, data, errs, stats):
    for ri, pr in enumerate(data['rounds']):
        if not pr.get('key'):
            continue
        q0 = pr['sections'][0]['from']
        combos = [(si, [pr['sections'][si]]) for si in range(len(pr['sections']))]
        if len(pr['sections']) > 1:
            combos.append((None, pr['sections']))
        timer_done = False
        for si, secs in combos:
            qs = [q for s in secs for q in range(s['from'], s['to'] + 1)]
            VAR = [v for v in pr.get('variants') or [] if v['from'] in qs]
            for vn in [v['name'] for v in VAR] or [None]:
                def keyof(q, vn=vn):
                    v = next((x for x in VAR if x['name'] == vn), None)
                    if v and v['from'] <= q <= v['to']:
                        return v['key'][q - v['from']]
                    return pr['key'][q - q0]
                if all(keyof(q) == '-' for q in qs):
                    continue  # 채점할 문항이 없는 영역(서술형만)
                tag = '[%s · %s%s]' % (pr['label'], '전체' if si is None else (sn(secs[0].get('name_local')) or '영역%d' % si), (' · ' + vn) if vn else '')
                rnd = random.Random(int(hashlib.md5(('%s|%d|%s|%s' % (df, ri, si, vn)).encode()).hexdigest()[:8], 16))
                O = lambda q: row_opts(pr, data, q)  # noqa: E731
                # 만점
                mk = {q: correct_marks(keyof(q), O(q), i) for i, q in enumerate(qs)}
                exp = expect(keyof, qs, secs, mk, data.get('pts'))
                r, got, vo = run_solve(B, solve, df, ri, si, pr, vn, mk)
                if r['miss']:
                    errs.append('%s 찍을 수 없는 보기 %s' % (tag, r['miss'][:5]))
                compare(tag + ' 만점', exp, got, keyof, qs, r, mk, errs, pr, data)
                counted = sum(1 for q in qs if keyof(q) != '-' and q not in skipped(secs, mk))  # 골라 푸는 구간(attempt)은 n개만
                if got and got['ok'] != counted:
                    errs.append('%s 만점인데 %s/%d' % (tag, got['ok'], counted))
                if VAR and vo != [v['name'] for v in VAR]:
                    errs.append('%s 외국어 선택 목록 %s ≠ %s' % (tag, vo, [v['name'] for v in VAR]))
                stats['solve'] += 1
                # 전부 오답
                mk = {q: wrong_marks(keyof(q), O(q)) for q in qs}
                exp = expect(keyof, qs, secs, mk, data.get('pts'))
                r, got, _ = run_solve(B, solve, df, ri, si, pr, vn, mk)
                compare(tag + ' 전부오답', exp, got, keyof, qs, r, mk, errs, pr, data)
                nann = sum(1 for q in qs if keyof(q) == '*' and q not in skipped(secs, mk))
                if got and got['ok'] != nann:
                    errs.append('%s 전부 오답인데 맞음 %s (무효 %d개여야 함)' % (tag, got['ok'], nann))
                stats['solve'] += 1
                # 골라 푸는 구간(attempt n개): 구간마다 n+2개를 답함 — 앞 n개는 오답, 뒤 2개는 정답 → 먼저 답한 n개(오답)만 채점, 정답 2개는 제외여야 함.
                # 또 n−3개만 답하면 → 3개는 빈칸, 나머지는 제외
                for a in [s_['attempt'] for s_ in secs if s_.get('attempt')]:
                    for kind_ in ('more', 'less'):
                        rng = [q for q in range(a['from'], a['to'] + 1) if keyof(q) not in ('-', '*')]
                        mk = {q: correct_marks(keyof(q), O(q), i) for i, q in enumerate(qs) if not a['from'] <= q <= a['to']}
                        if kind_ == 'more':
                            for i, q in enumerate(rng[:a['n'] + 2]):
                                mk[q] = wrong_marks(keyof(q), O(q)) if i < a['n'] else correct_marks(keyof(q), O(q), i)
                        else:
                            for i, q in enumerate(rng[2:2 + a['n'] - 3]):
                                mk[q] = correct_marks(keyof(q), O(q), i)
                        mk = {q: v for q, v in mk.items() if v}
                        exp = expect(keyof, qs, secs, mk, data.get('pts'))
                        r, got, _ = run_solve(B, solve, df, ri, si, pr, vn, mk)
                        t2 = '%s 골라풀기 %d–%d(%s)' % (tag, a['from'], a['to'], kind_)
                        compare(t2, exp, got, keyof, qs, r, mk, errs, pr, data)
                        inr = [q for q in range(a['from'], a['to'] + 1) if exp['st'][q] != 'x']
                        if len(inr) != a['n']:
                            errs.append('%s 채점 문항 %d개 ≠ %d' % (t2, len(inr), a['n']))
                        if got and got.get('cnt') and not re.match(r'^\d+ / %d$' % (len(qs) - sum(x['to'] - x['from'] + 1 - x['n'] for x in [y['attempt'] for y in secs if y.get('attempt')])), got['cnt']):
                            errs.append('%s 답한 수 표시 "%s"' % (t2, got['cnt']))
                        stats['solve'] += 1
                # 섞기
                mk = {}
                for q in qs:
                    k, c = keyof(q), rnd.random()
                    if c < 0.45:
                        mk[q] = correct_marks(k, O(q), rnd.randrange(5))
                    elif c < 0.75:
                        mk[q] = wrong_marks(k, O(q))
                    elif c < 0.9:
                        mk[q] = ''
                    else:
                        mk[q] = '' if k == '-' else (str(rnd.randrange(10)) if k.startswith('num:') else rnd.choice(O(q)))
                exp = expect(keyof, qs, secs, mk, data.get('pts'))
                r, got, _ = run_solve(B, solve, df, ri, si, pr, vn, mk)
                compare(tag + ' 섞기', exp, got, keyof, qs, r, mk, errs, pr, data)
                stats['solve'] += 1
                # 시간 끝 자동 채점 (회차마다 한 번, 같은 섞기 답)
                if pr.get('min') and not timer_done:
                    r2, got2, _ = run_solve(B, solve, df, ri, si, pr, vn, mk, timeup=True)
                    compare(tag + ' 시간끝', exp, got2, keyof, qs, r2, mk, errs, pr, data, timeup=True)
                    if got and got2 and (got['ok'], got['no'], got['bl']) != (got2['ok'], got2['no'], got2['bl']):
                        errs.append('%s 시간 끝 채점 %s ≠ 직접 채점 %s' % (tag, (got2['ok'], got2['no'], got2['bl']), (got['ok'], got['no'], got['bl'])))
                    timer_done = True
                    stats['timer'] += 1
            # 외국어 바꾸기: 첫 선택 정답을 찍고 다른 선택으로 바꾼 뒤 채점 → 바뀐 정답으로 채점돼야 함
            for b2 in VAR[1:]:
                a = VAR[0]
                def ka(q):
                    return a['key'][q - a['from']] if a['from'] <= q <= a['to'] else pr['key'][q - q0]
                def kb(q):
                    return b2['key'][q - b2['from']] if b2['from'] <= q <= b2['to'] else pr['key'][q - q0]
                mk = {q: correct_marks(ka(q), row_opts(pr, data, q), i) for i, q in enumerate(qs)}
                exp = expect(kb, qs, secs, mk, data.get('pts'))
                r, got, _ = run_solve(B, solve, df, ri, si, pr, a['name'], mk, switch_to=b2['name'])
                tag = '[%s · %s → %s]' % (pr['label'], a['name'], b2['name'])
                compare(tag + ' 바꾸기', exp, got, kb, qs, r, mk, errs, pr, data)
                diff = sum(1 for q in range(a['from'], a['to'] + 1) if judge(kb(q), ka(q)) != 'ok')
                if got and diff and got['ok'] == expect(ka, qs, secs, mk)['ok']:
                    errs.append('%s 선택을 바꿔도 %d–%d번 정답이 안 바뀜' % (tag, a['from'], a['to']))
                stats['switch'] += 1


# ------------------------------------------------------------------ 4) 글쓰기 창
def check_essay(B, essay, df, data, errs, stats):
    for ri, pr in enumerate(data['rounds']):
        if not pr.get('essay'):
            continue
        E = pr['essay'][0]
        n = len(E.get('rubric_local') or [])
        marks = E.get('marks') or (int(1000 / n + 0.5) * n if n else 0)  # 화면 코드와 같음: 만점이 없으면 1000점을 항목 수로
        tag = '[%s · 글쓰기]' % pr['label']
        ctx, pg = B.page('%s?f=%s&r=%d' % (essay, df, ri))
        try:
            pg.wait_for_selector('#ex-send', state='attached', timeout=15000)
            pg.evaluate("() => document.getElementById('ex-send').click()")
            pg.wait_for_selector('#ex-comp:not([hidden])', state='attached', timeout=5000)
            info = pg.evaluate("""() => { const s=[...document.querySelectorAll('#ex-comp select')], t=document.querySelector('#ex-comp .rtot');
              return {n:s.length, opts:s.map(x=>[...x.options].map(o=>+o.value)), max:t?t.textContent:null}; }""")
            if info['n'] != n:
                errs.append('%s 항목 수 %d ≠ 원본 %d' % (tag, info['n'], n))
            if not n:  # 채점 항목이 없으면 합계 칸도 없어야 함 ('0 / 0' 금지)
                if info['max'] is not None:
                    errs.append('%s 채점 항목이 없는데 합계 "%s" 가 보임' % (tag, info['max'].strip()))
            elif not re.search(r'/\s*%s\s*$' % re.escape(str(marks)), info['max'] or ''):
                errs.append('%s 만점 표시 "%s" ≠ %s' % (tag, info['max'].strip(), marks))
            if info['opts']:
                for name, pick in (('전부최고', lambda o, i: max(o)), ('전부0', lambda o, i: min(o)), ('섞기', lambda o, i: o[(i * 2 + 1) % len(o)])):
                    vals = [pick(o, i) for i, o in enumerate(info['opts'])]
                    tot = pg.evaluate("""(v) => { const s=[...document.querySelectorAll('#ex-comp select')]; s.forEach((x,i)=>{x.value=String(v[i]);});
                      document.querySelector('#ex-comp').dispatchEvent(new Event('change',{bubbles:true})); return +document.querySelector('#ex-tot').textContent; }""", vals)
                    if tot != sum(vals):
                        errs.append('%s %s 합계 화면 %s / 계산 %d' % (tag, name, tot, sum(vals)))
                tops = sum(max(o) for o in info['opts'])
                if tops != marks:
                    errs.append('%s 항목 최고점 합 %d ≠ 만점 %s' % (tag, tops, marks))
            stats['essay'] += 1
        finally:
            if ctx:
                ctx.close()


# ------------------------------------------------------------------ 합성 문항 자체 시험 (숫자 입력·문항별 보기·복수 정답 등)
SELF_KEY = ['A', 'num:-0.2', 'num:040', 'num:6.25', 'num:7.00', 'E', 'G', 'A|C', 'CE', '2of:ADE', 'B+1of:ACDE', '*', '-', 'D', 'num:1,5', 'J', '14', '2|5', '14|23', '3']
SELF_N = 20
SELF_OPTS = {'6': 'ABCDE', '9': 'ABCDE', '7': 'FGHJ', '16': 'FGHJ', '10': 'ABCDE', '11': 'ABCDE', '17': '12345', '18': '12345', '19': '12345', '20': '12345'}


def selftest(B, site, cc, xd, solve, essay):
    """실제 빌드된 풀기 창(그 나라 resolver)에 합성 회차를 넣어 채점 규칙 전부를 확인. 사이트 폴더는 건드리지 않음(임시 폴더)."""
    import shutil, tempfile
    tmp = tempfile.mkdtemp(prefix='cs_self_')
    try:
        os.symlink(os.path.join(site, 'assets'), os.path.join(tmp, 'assets'))
        base = os.path.join(tmp, cc, xd)
        os.makedirs(os.path.join(base, 'zz-teste', 'data'))
        shutil.copy(os.path.join(site, solve.lstrip('/')), os.path.join(tmp, solve.lstrip('/')))
        df = '/%s/%s/zz-teste/data/t.json' % (cc, xd)
        data = {'exam': 'T', 'slug': 'zz-teste', 'org': '', 'year': 2026, 'part': '', 'options': 'ABCD', 'page': '/', 'list': '/', 'scoring': 'count', 'years': [],
                'rounds': [{'label': 'T', 'date': None, 'min': 10, 'sections': [{'name_local': 'S1', 'from': 1, 'to': 8}, {'name_local': 'S2', 'from': 9, 'to': 20}],
                            'key': SELF_KEY, 'variants': [{'from': 1, 'to': 2, 'name': 'ingles', 'key': ['A', 'num:-0.2']}, {'from': 1, 'to': 2, 'name': 'espanhol', 'key': ['B', 'num:3']}],
                            'files': [], 'essay': [], 'item_opts': SELF_OPTS},
                           {'label': 'T2', 'date': None, 'min': None, 'options': 'ABCDE', 'sections': [{'name_local': 'S', 'from': 1, 'to': 3}],
                            'key': ['E', 'num:2,25', 'A'], 'variants': [], 'files': [], 'essay': []},
                           # 골라 풀기(NEET Section B 꼴): 영역마다 뒤 5문항 중 먼저 답한 3개만, 무효 문항이 그 구간에 있어도
                           {'label': 'T3', 'date': None, 'min': 5, 'sections': [{'name_local': 'P (A 1-5, B 6-10)', 'from': 1, 'to': 10, 'attempt': {'from': 6, 'to': 10, 'n': 3}},
                                                                                {'name_local': 'C (A 11-15, B 16-20)', 'from': 11, 'to': 20, 'attempt': {'from': 16, 'to': 20, 'n': 3}}],
                            'key': list('ABCDABCDAB') + ['C', 'D', 'A', 'B', 'C', 'D', '*', 'A', 'B', 'C'], 'variants': [], 'files': [], 'essay': []}],
                'pts': [4, 1]}
        json.dump(data, open(os.path.join(tmp, df.lstrip('/')), 'w'))
        B2 = B
        old, n0 = B.base, len(B.jserr)
        B.base = B.serve(tmp)
        errs, stats = [], {'solve': 0, 'timer': 0, 'switch': 0, 'essay': 0}
        try:
            check_solve(B2, solve, df, data, errs, stats)
            # 정규화 직접 확인: 같은 값의 다른 적기는 모두 정답
            for v, forms in (('-0.2', ['-.2', '-0,2', '-0.20', ' -0.2 ', '－０．２']), ('040', ['40', '040', '40.0', '０４０']), ('7.00', ['7', '7,0']), ('1,5', ['1.5', '1,50'])):
                q = {'-0.2': 2, '040': 3, '7.00': 5, '1,5': 15}[v]
                for f in forms:
                    r, got, _ = run_solve(B2, solve, df, 0, None, data['rounds'][0], 'ingles', {q: f})
                    if not got or got['rows'][str(q)]['c'] != 'ok':
                        errs.append('[숫자 %s] "%s" 를 정답으로 안 봄' % (v, f))
                    stats['solve'] += 1
            errs += ['화면 오류 %s' % x for x in B.jserr[n0:]]
        finally:
            B.base = old
        return df, data, stats, errs
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ------------------------------------------------------------------ main
def ready_ccs():
    return sorted(k for k in (G.read_json(os.path.join(BUILD, 'exams', 'ready.json')) or {}) if not k.startswith('_'))


def country(site, cc):
    """나라 설정: 데이터 파일(build/redesign/data/<cc>.json)이 없으면 None — 사이트에 시험 페이지가 안 만들어지는 나라"""
    if not os.path.exists(os.path.join(BUILD, 'redesign', 'data', cc + '.json')):
        return None
    D = R.load(cc)
    xd = G.XD(D)
    links = {'solve': '/%s/%s/%s' % (cc, xd, D['exam'].get('solve_slug', 'resolver.html')),
             'essay': '/%s/%s/%s' % (cc, xd, D['exam'].get('essay_slug', 'redacao.html'))}
    cfgp = os.path.join(site, links['solve'].lstrip('/'))
    cfg = {}
    if os.path.exists(cfgp):
        m = re.search(r'<script type="application/json" id="rdx-cfg">(.*?)</script>', open(cfgp, encoding='utf-8').read(), re.S)
        cfg = json.loads(m.group(1).replace('<\\/', '</')) if m else {}
    return D, xd, links, cfg


def source_only(cc):
    """사이트가 없는 나라: 공개 대상 회차의 정답 표기만 확인 (풀기 창에서 찍을 수 있는 형식인지, 원본 칸 반영)"""
    import datetime
    ready = (G.read_json(os.path.join(BUILD, 'exams', 'ready.json')) or {}).get(cc, {})
    yrs = range(datetime.date.today().year - G.YEARS + 1, datetime.date.today().year + 1)
    rows = []
    for e in G.load_exams(cc):
        if not ready.get(e['slug']):
            continue
        errs, nr, nq = [], 0, 0
        fo = (e.get('format') or {})
        for r in e.get('rounds', []):
            if not (G.publishable(r) and (e.get('undated') or r.get('year') in yrs)):
                continue
            k = G.norm_key(r)
            nr += 1
            if not k:
                continue
            nq += len(k)
            q0 = G.qrange(r)[0]
            io = dict(fo.get('options_per_item') or {}, **(r.get('options_per_item') or {}))
            tag = '[%s %s]' % (r.get('year'), r.get('label_local'))
            for i, x in enumerate(k):
                o = str(io.get(str(q0 + i)) or r.get('options') or fo.get('options') or 'ABCDE')
                if not re.match(KEY_RE.format(o=re.escape(o)), x):
                    errs.append('%s %d번 정답 "%s" 를 풀기 창 보기(%s)로 찍을 수 없음' % (tag, q0 + i, x, o))
            for f in DROP_FIELDS:
                for q in r.get(f) or []:
                    if 0 <= int(q) - q0 < len(k) and k[int(q) - q0] != '-':
                        errs.append('%s %s번 %s 인데 정답 %s' % (tag, q, f, k[int(q) - q0]))
        rows.append(('%s/%s (원본만 — 사이트 생성 안 됨)' % (cc, e['slug']), nr, nq, dict(solve=0, timer=0, switch=0, essay=0), errs))
    return rows


_W = {}


def _init(site, browser):
    _W['site'] = site
    _W['B'] = Browser(site) if browser else None
    _W['cc'] = {}
    if _W['B']:
        import multiprocessing.util as mu
        mu.Finalize(None, _W['B'].close, exitpriority=10)  # 일꾼이 끝날 때 chromium 닫기


def _ctx(cc):
    if cc not in _W['cc']:
        c = country(_W['site'], cc)
        _W['cc'][cc] = (c, plan(_W['site'], cc, c[0]) if c else {})
    return _W['cc'][cc]


def _task(t):
    kind, cc, df = t
    site, B = _W['site'], _W['B']
    (D, xd, links, cfg), want = _ctx(cc)
    stats = {'solve': 0, 'timer': 0, 'switch': 0, 'essay': 0}
    try:
        if kind == 'self':
            df, data, stats, errs = selftest(B, site, cc, xd, links['solve'], links['essay'])
            return ('%s (합성 문항 자체 시험)' % cc, len(data['rounds']), sum(len(r['key']) for r in data['rounds']), stats, errs)
        errs = []
        fp = os.path.join(site, df.lstrip('/'))
        data = json.load(open(fp, encoding='utf-8')) if os.path.exists(fp) else None
        if df not in want:
            errs.append('원본에 없는(공개하면 안 되는) 자료 파일 — 지난 빌드가 남긴 것인지 확인')
        if data is None:
            errs.append('공개 자료 파일 없음 — 사이트가 원본보다 오래됨(다시 빌드 필요)')
        else:
            if df in want:
                check_source(want[df][0], want[df][1], want[df][2], data, errs)
            check_page(site, data, df, cfg, links, errs)
            if B:
                n0 = len(B.jserr)
                check_solve(B, links['solve'], df, data, errs, stats)
                check_essay(B, links['essay'], df, data, errs, stats)
                errs += ['화면 오류 %s' % x for x in B.jserr[n0:]]
        nq = sum(len(r.get('key') or []) for r in (data or {}).get('rounds', []))
        return (df, len((data or {}).get('rounds', [])), nq, stats, errs)
    except Exception as ex:  # 한 자료가 멈춰도 나머지는 계속, 이 자료는 어긋남으로
        return (df or cc, 0, 0, stats, ['검사 중 오류: %r' % ex])


def main(argv):
    args = [a for a in argv if not a.startswith('--')]
    flags = [a for a in argv if a.startswith('--')]
    if not args:
        print(__doc__)
        return 2
    site = os.path.abspath(args[0])
    jobs = int(next((f.split('=')[1] for f in flags if f.startswith('--jobs=')), 4))
    browser = '--no-browser' not in flags
    ccs = args[1:] or sorted(set(ready_ccs()) | set(R.countries()))
    rows, tasks = [], []
    for cc in ccs:
        c = country(site, cc)
        if not c:
            rows += source_only(cc)
            continue
        D, xd, links, cfg = c
        want = plan(site, cc, D)
        pub = ['/' + os.path.relpath(p, site).replace(os.sep, '/') for p in glob.glob(os.path.join(site, cc, xd, '*', 'data', '*.json'))]
        if (want or pub) and not cfg:
            rows.append(('/%s 풀기 창' % cc, 0, 0, dict(solve=0, timer=0, switch=0, essay=0), ['풀기 창 %s 없음 — 이 나라 사이트가 빌드 안 됨' % links['solve']]))
            continue
        tasks += [('data', cc, df) for df in sorted(set(want) | set(pub))]
        if browser and cfg and '--no-self' not in flags:
            tasks.append(('self', cc, None))
    if jobs > 1 and len(tasks) > 1:
        import multiprocessing as mp
        pool = mp.get_context('fork').Pool(jobs, _init, (site, browser))
        rows += pool.map(_task, tasks, chunksize=1)
        pool.close()
        pool.join()
    else:
        _init(site, browser)
        try:
            rows += [_task(t) for t in tasks]
        finally:
            if _W['B']:
                _W['B'].close()
    bad = sum(1 for r in rows if r[4])
    print('| 자료 | caderno | 문항 | 풀기 시험 | 시간끝 | 외국어 바꾸기 | 글쓰기 | 결과 |')
    print('|---|---|---|---|---|---|---|---|')
    for df, nr, nq, st, errs in rows:
        print('| %s | %d | %d | %d | %d | %d | %d | %s |' % (df, nr, nq, st['solve'], st['timer'], st['switch'], st['essay'], '일치' if not errs else '어긋남 %d' % len(errs)))
    for df, nr, nq, st, errs in rows:
        for x in errs[:40]:
            print('  ✗ %s %s' % (df, x))
        if len(errs) > 40:
            print('  … %s 외 %d건' % (df, len(errs) - 40))
    tot = {k: sum(r[3][k] for r in rows) for k in ('solve', 'timer', 'switch', 'essay')}
    print('\n자료 %d개, 회차(caderno) %d개, 문항 %d개, 풀기 시험 %d번(시간끝 %d·외국어 바꾸기 %d), 글쓰기 %d번 — %s' % (
        len(rows), sum(r[1] for r in rows), sum(r[2] for r in rows), tot['solve'], tot['timer'], tot['switch'], tot['essay'],
        '모두 일치' if not bad else '어긋난 자료 %d개' % bad))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
