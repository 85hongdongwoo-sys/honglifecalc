"""시험 분야 생성기 (2026-12-23) — 홍라이프 도구 기출(/ipsi/) 구성을 그대로 따른다.
입력: build/exams/<cc>/<slug>.json (+ build/exams/_add/<cc>/<slug>.json 회차 합치기, 읽기만)
      build/exams/ready.json (공개 가능한 시험 목록 — 검토 보고서 REVIEW_1223.md 5장)
      build/redesign/data/<cc>.json 의 "exam" 글자들
출력: 시험 첫 화면  /<cc>/categoria/<시험 분야 slug>.html
      시험별 목록   /<cc>/provas/<slug>/            (최근 10년 표: 회차 있으면 ▶, 없으면 '준비 중')
      회차 페이지   /<cc>/provas/<slug>/<연도>[-<날짜/부>].html (caderno 색마다 앵커 + 그 caderno 정답표)
      풀기 창       /<cc>/provas/resolver.html?f=<data json>&r=<회차>&s=<영역>   (noindex)
      글쓰기 창     /<cc>/provas/redacao.html?f=<data json>&r=<회차>             (noindex)
      회차 데이터   /<cc>/provas/<slug>/data/<page>.json
정답 형식(REVIEW 3-2): 문항마다 문자열 하나 — "C", "CE"(모두), "2|3"(어느 것이든), "2of:ADE", "*"(전원 정답), "-"(채점 제외), "?"(미확인 → 그 회차 비공개)
옛 형식(문자열 key, key_items, key_multi, multi_correct, withdrawn, annulled)은 여기서 바꿔 쓴다.
단독 실행: python3 build/pages/gen_exams.py _site  (patch_redesign.py 가 함께 부름)
"""
import datetime, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(BUILD, 'redesign'))
import rdlib as R  # noqa
sys.path.insert(0, HERE)
import exam_hs as HS  # noqa  문항별 해설 (2026-12-25)
from rdlib import esc, X, T  # noqa

YEARS = 10


def XD(D):
    """시험 폴더 이름 (브라질 'provas', 미국 'exams' — 데이터 파일 "exam_dir")"""
    return D.get('exam_dir', 'provas')


def YL(D, y, part, sep=' '):
    """연도 + 부 이름. 기본 '2025 1º dia'(브라질), exam.part_first 이면 'October 2024'(미국)"""
    if not y:  # 연도 없는 시험(시험 파일 "undated": HSK 급수별 공식 견본 등) — 부(급수) 이름만 (zh 2026-12-26)
        return part
    if not part:
        return str(y)
    if D['exam'].get('part_first'):
        return '%s %d' % (part, y)
    return '%d%s%s' % (y, sep, part)


def L(D, k, default, **kw):
    """시험 화면 글자: 데이터 파일 exam.<k> 가 있으면 그것, 없으면 기본값(브라질 포르투갈어 — 예전 그대로)"""
    s = D['exam'].get(k, default)
    for a, b in kw.items():
        s = s.replace('{%s}' % a, str(b))
    return s


def read_json(p):
    try:
        return json.load(open(p, encoding='utf-8'))
    except Exception:
        return None


def pub_years(e, years):
    """제목·h1의 연도 범위는 실제로 공개한 회차 연도만 (검토 2026-12-23: 2024~2026만 있는데 '2017–2026'으로 나오던 것)."""
    ys = [p['year'] for p in e.get('_pages', [])] or list(years)
    return min(ys), max(ys)


def one_year(s, y0, y1):
    if not y0:
        return re.sub(r'\s*0–0', '', s)
    return s.replace('%d–%d' % (y0, y1), str(y0)) if y0 == y1 else s


def pe_on(D, e):
    """시험마다 다른 화면 글자: 데이터 파일 exam.per_exam.<slug> 를 그 시험 쪽을 만드는 동안만 exam 위에 덮음.
    (중국 NCRE 는 '真题'가 아니라 '样题', 江苏卷은 다선택 문답 — zh 2026-12-24). 돌려준 값을 pe_off 에 넘겨 되돌림"""
    o = (D['exam'].get('per_exam') or {}).get(e.get('slug'))
    if not o:
        return None
    old = D['exam']
    D['exam'] = dict(old, **o)
    return old


def pe_off(D, old):
    if old is not None:
        D['exam'] = old


def load_exams(cc):
    base = os.path.join(BUILD, 'exams', cc)
    out = []
    if not os.path.isdir(base):
        return out
    for f in sorted(os.listdir(base)):
        if not f.endswith('.json'):
            continue
        d = read_json(os.path.join(base, f))
        if not d:
            continue
        add = read_json(os.path.join(BUILD, 'exams', '_add', cc, f))
        if add:
            have = set((r.get('year'), r.get('label_local')) for r in d.get('rounds', []))
            for r in add.get('rounds', []) if isinstance(add, dict) else add:
                if (r.get('year'), r.get('label_local')) not in have:
                    d.setdefault('rounds', []).append(r)
        d.setdefault('slug', f[:-5])
        out.append(d)
    return out


def qrange(r):
    secs = r.get('sections') or []
    if secs:
        return secs[0]['from'], secs[-1]['to']
    k = r.get('key')
    n = len(k) if k else 0
    return 1, n


def nqs(r):
    """화면에 보일 문항 수: 채점하지 않는 문항(withdrawn — 받아쓰기 등)을 뺀 수. D['exam'].count_withdrawn 이 아니라 회차 only_scored 표시가 있을 때만 (zh 2026-12-26)"""
    q0, q1 = qrange(r)
    return q1 - q0 + 1 - (len(r.get('withdrawn') or []) if r.get('only_scored') else 0)


def norm_key(r):
    """returns list of strings (one per question, index 0 = first question) or None"""
    q0, q1 = qrange(r)
    n = q1 - q0 + 1
    k = r.get('key_items') or r.get('key_multi') or r.get('key')
    if not k:
        return None
    if isinstance(k, str):
        k = list(k)
    k = [str(x).upper() if r.get('key_multi') else str(x) for x in k]
    if len(k) < n:
        k = k + ['?'] * (n - len(k))
    k = k[:n]
    mc = r.get('multi_correct') or {}
    for q, v in mc.items():
        i = int(q) - q0
        if 0 <= i < n:
            k[i] = '|'.join(list(str(v))) if '|' not in str(v) else str(v)
    for q in r.get('withdrawn') or []:
        i = int(q) - q0
        if 0 <= i < n:
            k[i] = '-'
    for q in r.get('annulled') or []:
        i = int(q) - q0
        if 0 <= i < n and k[i] != '-':
            k[i] = '*'
    return k


VARIANT_PAIR = {'espanhol': 'ingles', 'ingles': 'espanhol'}


def variants(r):
    out = []
    for rk, v in (r.get('key_variants') or {}).items():
        m = re.match(r'(\d+)-(\d+):(.+)', rk)
        if m:
            out.append({'from': int(m.group(1)), 'to': int(m.group(2)), 'name': m.group(3), 'key': list(v) if isinstance(v, str) else v})
    # 선택이 한쪽만 적힌 회차(ENEM 2017~2023 '1-5:espanhol'만): 기본 정답(key 1~5 = 영어)을 다른 쪽 선택으로 앞에 넣음.
    # 없으면 풀기 창이 처음부터 스페인어 정답으로 채점하고 영어를 고를 수 없었음 (check_solve.py 2026-12-23)
    k = norm_key(r)
    if len(out) == 1 and k and out[0]['name'] in VARIANT_PAIR:
        v = out[0]
        q0 = qrange(r)[0]
        main = k[v['from'] - q0:v['to'] - q0 + 1]
        if list(main) != list(v['key']):
            out.insert(0, {'from': v['from'], 'to': v['to'], 'name': VARIANT_PAIR[v['name']], 'key': list(main)})
    return out


def publishable(r):
    k = norm_key(r)
    if r.get('essay_parts') and not k:
        return True
    if not k or any(x == '?' for x in k):
        return False
    if not r.get('key_checked'):  # only keys compared with the official source (rounds from _add/ wait for review)
        return False
    if r.get('key_status_local') and re.search(r'provis|prelim|참고|參考|参考|暫定|가답안|preliminar|provisório|provisoire|vorläufig', str(r.get('key_status_local')), re.I):
        return False
    return True


def short_sec(n):
    n = (n or '').split(',')[0]
    if n.count('(') > n.count(')'):  # 'Part I (multiple choice, 2 credits each)' → 'Part I' (미국 2026-12-23)
        n = n.split(' (')[0]
    return re.sub(r'\s+e suas Tecnologias$', '', n).strip()


def split_label(lbl):
    lbl = lbl or ''
    if ' · ' in lbl:
        a, b = lbl.split(' · ', 1)
        return a.strip(), b.strip()
    return '', lbl.strip()


MONTHS_RX = r'\b(January|February|March|April|May|June|July|August|September|October|November|December)\b'


def split_part(D, r):
    """(부 이름, caderno 이름). 기본은 split_label('1º dia · caderno azul').
    exam.part_from_label (미국): 회차 이름의 달 이름(exam.part_rx, 기본 영어 달)을 '부'로 → 한 해 여러 번 치는 시험(5월·10월)을 회차마다 따로 페이지로.
    달이 없으면 부 없이 연도 하나 = 페이지 하나."""
    part, cad = split_label(r.get('label_local'))
    if D['exam'].get('part_from_label') and not part:
        m = re.search(D['exam'].get('part_rx') or MONTHS_RX, cad)
        return (m.group(1) if m else ''), ''
    return part, cad


def fmt_date(d, D=None):
    try:
        y, m, dd = d.split('-')
        if D and D.get('lang', '').startswith('ja'):  # 일본은 연/월/일 (2026/02/07) — 최종 검토 2026-12-23
            return '%s/%s/%s' % (y, m, dd)
        if D and D.get('date_iso'):  # 스웨덴 2026-12-23 (데이터 파일 "date_iso": true, se 2026-12-24)
            return d
        if D and D.get('date_order') == 'md':
            return '%s/%s/%s' % (m, dd, y)
        if D and D.get('date_sep'):  # 독일 등 23.12.2026 (데이터 파일 "date_sep": ".")
            return D['date_sep'].join((dd, m, y))
        return '%s/%s/%s' % (dd, m, y)
    except Exception:
        return ''


_PDF_ALLOW = None


def pdf_allow(cc, slug):
    """build/exams/pdf_allow.json 'allow' 항목 (재게시 허용 근거·출처 문구) — 없으면 None (2026-12-25)"""
    global _PDF_ALLOW
    if _PDF_ALLOW is None:
        A = read_json(os.path.join(BUILD, 'exams', 'pdf_allow.json')) or {}
        _PDF_ALLOW = {(x['cc'], x['slug']): x for x in A.get('allow', [])}
    return _PDF_ALLOW.get((cc, slug))


def rehost_file(root, cc, slug, url):
    # 허용 목록(pdf_allow.json)에 있는 시험만, 파일 이름은 fetch_pdfs.local_name 과 같게(%20 풀고 ? 뒤 버림), 주소는 다시 %-부호화 (2026-12-25)
    if not url or not pdf_allow(cc, slug):
        return None
    import urllib.parse
    name = urllib.parse.unquote(urllib.parse.urlsplit(url).path.rstrip('/').rsplit('/', 1)[-1])
    if not name:
        return None
    if os.path.exists(os.path.join(root, 'provas-pdf', cc, slug, name)):
        return '/provas-pdf/%s/%s/%s' % (cc, slug, urllib.parse.quote(name))
    return None


# ------------------------------------------------------------------ model
def build(root, D, ctx, pages, tpl, footer):
    cc = D['cc']
    ready = (read_json(os.path.join(BUILD, 'exams', 'ready.json')) or {}).get(cc, {})
    exams = load_exams(cc)
    this_year = datetime.date.today().year
    top_y = max([this_year] + [r['year'] for e_ in exams for r in e_.get('rounds', []) if isinstance(r.get('year'), int) and r['year'] <= this_year + 1 and publishable(r)])  # 칠레 PAES 는 입학 연도로 적어 내년 회차가 있음 (2026-12-26)
    years = list(range(top_y, this_year - YEARS, -1))
    if D['exam'].get('year_min'):  # 시험이 생긴 해부터만 연도 줄·표 (칠레 PAES 는 2023년부터 — 그 앞은 PSU·PDT, exam.year_min) (cl 2026-12-23)
        years = [y for y in years if y >= D['exam']['year_min']]
    model = []
    for e in exams:
        slug = e['slug']
        # 화면용 짧은 시험 이름·기관·설명 (데이터 파일 exam.names / exam.orgs / exam.notes — 없으면 시험 파일 그대로)
        e['_name0'] = e['exam']  # 시험 파일 원래 이름 (회차 제목 줄일 때 부 이름에서 겹치는 낱말 빼기용, 2026-12-23)
        for k_, f_ in (('names', 'exam'), ('orgs', 'org')):
            if (D['exam'].get(k_) or {}).get(slug):
                e[f_] = D['exam'][k_][slug]
        if (D['exam'].get('notes') or {}).get(slug):
            e['format'] = dict(e.get('format') or {}, notes_local=D['exam']['notes'][slug])
        # 흔히 검색하는 줄임말(데이터 파일 exam.abbr 또는 시험 파일 "abbr")이 화면 이름에 없으면 붙임 — 제목·h1·첫 줄·사이드바·카드에 다 나옴.
        # 정식 이름(exam.full 또는 시험 파일 "full_local")은 제목을 길게 하지 않도록 목록 h1·설명과 회차 첫 줄에만 (회차 첫 줄은 exam.full_round=false 면 뺌) (2026-12-23)
        ab_ = (D['exam'].get('abbr') or {}).get(slug) or e.get('abbr')
        if ab_ and ab_.lower() not in e['exam'].lower():
            e['exam'] = L(D, 'abbr_fmt', '{ab} ({name})', ab=ab_, name=e['exam'])
        fu_ = (D['exam'].get('full') or {}).get(slug) or e.get('full_local')
        e['_hn'] = (e['exam'] + L(D, 'full_fmt', ' ({full})', full=fu_)) if fu_ and fu_.lower() not in e['exam'].lower() else e['exam']
        status = ready.get(slug)
        e['_status'] = status
        e['_pages'] = []
        if not status:
            model.append(e)
            continue
        rounds = [r for r in e.get('rounds', []) if publishable(r) and (e.get('undated') or r.get('year') in years)]
        groups = {}
        for r in rounds:
            part, cad = split_part(D, r)
            if D['exam'].get('part_strip_year') and part and r.get('year'):
                # 독일 'März 2026 · Gruppe A' → 부 'März' (연도는 따로 붙으므로 겹치지 않게)
                part = re.sub(r'\s*\b%d\b\s*' % r['year'], ' ', part).strip()
            for a_, b_ in D['exam'].get('part_sub') or []:
                # 인도 'NEET (UG) 2025 · Test Booklet Code 45': '부' 자리에 시험 이름·연도가 들어 있어 데이터 규칙으로 지움 → '' (재시험은 'Re-exam') (in 2026-12-23)
                part = re.sub(a_, b_, part).strip()
            groups.setdefault((0 if e.get('undated') else r['year'], part), []).append((cad, r))
        ord_ = {k_: i_ for i_, k_ in enumerate(e.get('part_slug') or {})}  # part_slug 를 적은 차례대로
        mon = re.findall(r'\w+', MONTHS_RX.split('(')[1])
        for (y, part), lst in sorted(groups.items(), key=lambda x: (-x[0][0], ord_.get(x[0][1], 0), -mon.index(x[0][1]) if D['exam'].get('part_from_label') and x[0][1] in mon else 0, x[0][1])):
            pid = '%d-%s' % (y, R.slugify(part)) if part else str(y)
            ps_ = (e.get('part_slug') or {}).get(part)  # 부 이름 → 주소 (시험 파일 part_slug, 예 {'一级': 'level-1'})
            if ps_:
                pid = '%d-%s' % (y, ps_) if y else ps_
            if part and not ps_ and D['exam'].get('part_slug_rx'):
                # 한자 '부' 이름은 slugify 하면 비거나 숫자만 남음(일본 '令和元年度秋期' → '') → 데이터 파일 규칙으로 바꾼 뒤 slug (jp 2026-12-23)
                ps = part
                for a_, b_ in D['exam']['part_slug_rx']:
                    ps = re.sub(a_, b_, ps)
                pid = '%d-%s' % (y, R.slugify(ps) or 'p')
                while any(p_['pid'] == pid for p_ in e['_pages']):
                    pid += '-2'
            e['_pages'].append({'year': y, 'part': part, 'pid': pid, 'rounds': lst,
                                'url': '/%s/%s/%s/%s.html' % (cc, XD(D), slug, pid),
                                'data': '/%s/%s/%s/data/%s.json' % (cc, XD(D), slug, pid)})
        model.append(e)
    published = [e for e in model if e['_pages']]
    n_rounds = sum(len(p['rounds']) for e in published for p in e['_pages'])
    urls = []
    exam_cat = next((c['id'] for c in D['categories'] if c.get('exam')), 'exam')
    for e in published:
        _pe = pe_on(D, e)  # exam.per_exam (zh 2026-12-24)
        lu = '/%s/%s/%s/' % (cc, XD(D), e['slug'])
        urls.append(lu)
        y0, y1 = pub_years(e, years)
        nq = sum(nqs(r) for _, r in e['_pages'][0]['rounds'][:1]) if e['_pages'] else 0
        pages[lu] = {'url': lu, 'title': one_year(X(D, 'list_title', exam=e['exam'], y0=y0, y1=y1), y0, y1), 'desc': X(D, 'list_desc', exam=e.get('_hn', e['exam']), org=e.get('org', '')),
                     'h1': e['exam'], 'h1_html': esc(e['exam']), 'hp': X(D, 'list_desc', exam=e.get('_hn', e['exam']), org=e.get('org', '')),
                     'faqs': [q.replace('{org}', e.get('org', '')) for q, a in D['exam']['faq']][:2], 'noindex': False, 'stub': False,
                     'labels': [], 'file': None, 'cat': exam_cat, 'example': False,
                     'label': '%s — %s' % (e['exam'], one_year(R.strip_tags(X(D, 'list_h1', exam='', y0=y0, y1=y1)).strip(), y0, y1)),
                     'lastmod': datetime.date.today().isoformat(), 'exam_page': True, 'generated': True, 'rank': 50}
        for pg in e['_pages']:
            urls.append(pg['url'])
            lab = '%s %s' % (e['exam'], YL(D, pg['year'], pg['part'], ' · '))
            pages[pg['url']] = {'url': pg['url'], 'title': lab, 'desc': '', 'h1': lab, 'h1_html': esc(lab), 'hp': '', 'faqs': [], 'noindex': False,
                                'stub': False, 'labels': [], 'file': None, 'cat': exam_cat, 'example': True, 'label': lab,
                                'lastmod': '', 'exam_page': True, 'generated': True, 'rank': 20000, 'round': True, 'hide': True}
        pe_off(D, _pe)
    # card images from the image agent: keys "exam:<cc>/<slug>[-<part>]"
    ci = D.get('card_images', {})
    for e in published:
        lu = '/%s/%s/%s/' % (cc, XD(D), e['slug'])
        parts = [p['part'] for p in e['_pages']]
        k0 = 'exam:%s/%s' % (cc, e['slug'])
        cand = [k0] + ['%s-%s' % (k0, R.slugify(pt)) for pt in parts if pt]
        hit = next((ci[k] for k in cand if k in ci), None)
        if hit and lu not in ci:
            ci[lu] = hit
        for pg in e['_pages']:
            kk = '%s-%s' % (k0, R.slugify(pg['part'])) if pg['part'] else k0
            if kk in ci and pg['url'] not in ci:
                ci[pg['url']] = ci[kk]
        e['_img'] = hit
        e['_img_essay'] = ci.get(k0 + '-redacao')
    # side + dates
    dates = []
    for e in published:
        for pg in e['_pages']:
            ds = [r.get('date') for _, r in pg['rounds'] if r.get('date')]
            if ds:
                dates.append(('%s %s' % (e['exam'], YL(D, pg['year'], pg['part'], ' · ')), pg['url'], fmt_date(ds[0], D)))
    if published or (ctx.get('by_cat') or {}).get(exam_cat):  # 공개 시험이 아직 없어도 점수 계산기가 있으면 시험 첫 화면을 사이트맵에 (fr 2026-12-23)
        urls.append(R.cat_url(D, exam_cat))
    info = {'n_rounds': n_rounds, 'urls': urls, 'model': model, 'published': published, 'years': years, 'dates': dates[:6], 'exam_cat': exam_cat}
    info['side'] = exam_side(D, info)
    return info


def exam_side(D, info):
    E = D['exam']
    out = []
    today = datetime.date.today().isoformat()
    up = [u for u in E.get('upcoming', []) if u.get('date', '') >= today and u.get('src')]
    if up:
        rows = []
        for u in up[:4]:
            dd = (datetime.date.fromisoformat(u['date']) - datetime.date.today()).days
            rows.append('<div><i>D-%d</i><span>%s<br><small>%s</small></span></div>' % (dd, esc(u['name']), esc(u.get('what', ''))))
        out.append('<div class="rd-card"><h3>%s <small>%s</small></h3><div class="rd-dday">%s</div></div>' % (esc(E['side_upcoming']), esc(E['side_upcoming_sm']), ''.join(rows)))
    sol = []
    for e in sorted(info['published'], key=lambda e: -len(e.get('rounds', []))):
        for pg in e['_pages'][:4]:
            sol.append('<a href="%s">%s %s<em>▶</em></a>' % (pg['url'], esc(e['exam']), esc(YL(D, pg['year'], pg['part'], ' · '))))
    if sol:
        out.append('<div class="rd-card"><h3>%s</h3><div class="rd-solvel">%s</div></div>' % (esc(E['side_solve']), ''.join(sol[:6])))
    out.append('<div class="rd-card"><h3>%s</h3><div class="rd-xsaved" data-empty="%s"><p class="rd-mut">%s</p></div></div>' % (
        esc(E['side_saved']), esc(E['saved_empty']), esc(E['saved_empty'])))
    return ''.join(out)


# ------------------------------------------------------------------ pages
def ld_faq(items):
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}


def write(root, url, html_):
    fp = os.path.join(root, url.lstrip('/'))
    if fp.endswith('/'):
        fp += 'index.html'
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(html_)


def save_btn(D, url, title):
    E = D['exam']
    return '<button type="button" class="rd-xsave" data-u="%s" data-t="%s" data-on="%s" data-off="%s">%s</button>' % (
        esc(url), esc(title), esc(E['saved']), esc(E['save']), esc(E['save']))


def part_minutes(r, sec=None):
    d = r.get('duration_min')
    if not d:
        return None
    q0, q1 = qrange(r)
    if sec is None:
        return d
    return round(d * (sec['to'] - sec['from'] + 1) / (q1 - q0 + 1))


def hm(m, D=None):
    if not m:
        return ''
    E = (D or {}).get('exam') or {}
    if E.get('t_h') and m >= 60 and not m % 60:  # 딱 맞는 시간은 분 없이 ('6 h', it 2026-12-23)
        return E['t_h'].replace('{h}', str(m // 60))
    if E.get('t_hm'):  # 나라 말 시간 표기 (터키 '1 sa 20 dk' / '75 dk' — 데이터 파일 exam.t_hm·t_m, tr 2026-12-23)
        return E['t_hm'].replace('{h}', str(m // 60)).replace('{m}', str(m % 60)) if m >= 60 else E.get('t_m', '{m} min').replace('{m}', str(m))
    return '%dh%02d' % (m // 60, m % 60) if m >= 60 else '%d min' % m


def resolver_url(D, pg, ri, si=None):
    u = '/%s/%s/%s?f=%s&r=%d' % (D['cc'], XD(D), D['exam'].get('solve_slug', 'resolver.html'), pg['data'], ri)
    if si is not None:
        u += '&s=%d' % si
    return u


def essay_url(D, pg, ri):
    return '/%s/%s/%s?f=%s&r=%d' % (D['cc'], XD(D), D['exam'].get('essay_slug', 'redacao.html'), pg['data'], ri)


def page_data(root, D, e, pg):
    out = {'exam': e['exam'], 'slug': e['slug'], 'org': e.get('org', ''), 'year': pg['year'] or '', 'part': pg['part'],
           'options': (e.get('format') or {}).get('options', 'ABCDE'), 'page': pg['url'], 'list': '/%s/%s/%s/' % (D['cc'], XD(D), e['slug']),
           'scoring': (e.get('format') or {}).get('scoring', 'count'), 'rounds': [],
           'years': [[p['year'] or p['part'], p['url']] for p in e['_pages'] if p['part'] == pg['part'] or not p['year']]}
    if e.get('undated') or e.get('only_pub'):  # 입시가 아닌 자격·등급 시험: 결과의 '내 석차 어림' 링크 숨김 (zh)
        out['sisu'] = 0
    fm = e.get('format') or {}
    if fm.get('correct_marks'):
        # 점수(+맞음 / −틀림)를 보여 줄 시험만 (인도 NEET +4/−1). 영역의 "attempt": {"from","to","n"} = 그 구간은 먼저 답한 n개만 채점 (NEET 2022~2024 Section B, in 2026-12-23)
        out['pts'] = [fm['correct_marks'], fm.get('wrong_penalty') or 0]
    for cad, r in pg['rounds']:
        files = []
        for f in r.get('files') or []:
            loc = rehost_file(root, D['cc'], e['slug'], f.get('url')) if e['_status'] == 'rehost' else None
            files.append({'kind': f.get('kind'), 'url': f.get('url'), 'local': loc, 'label': f.get('label_local') or ''})
        out['rounds'].append({'label': cad or r.get('label_local', ''), 'date': r.get('date'), 'min': r.get('duration_min'),
                              'sections': r.get('sections') or [{'name_local': '', 'from': qrange(r)[0], 'to': qrange(r)[1]}],
                              'key': norm_key(r), 'variants': variants(r), 'files': files, 'essay': r.get('essay_parts') or []})
        if HS.nums(D, e, r):  # 해설 있는 문항 번호 — 풀기 창 결과에서 해설로 잇기 (2026-12-25)
            out['rounds'][-1]['hs'] = HS.nums(D, e, r)
        _pa = pdf_allow(D['cc'], e['slug']) if any(x['local'] for x in files) else None
        if _pa:  # 우리 서버 PDF 를 쓸 때 풀기 창 아래 출처·이용 조건 줄 (그 나라 말 문구는 pdf_allow.json attrib, 2026-12-25)
            out['rounds'][-1]['pdf_src'] = {'t': _pa['attrib'].replace('{label}', r.get('label_local') or cad or '').replace('{year}', str(r.get('year') or '')).replace('{org}', e.get('org', '')),
                                            'u': next((x['url'] for x in files if x['local']), ''), 'lic': _pa.get('lic_name', ''), 'lu': _pa.get('lic_url', '')}
        # 보기 수가 시험 기본값과 다를 때: 회차 options, 문항별 options_per_item(시험 format 의 것 위에 회차 것) (2026-12-23)
        io = dict((e.get('format') or {}).get('options_per_item') or {}, **(r.get('options_per_item') or {}))
        if r.get('options'):
            out['rounds'][-1]['options'] = r['options']
        if io:
            out['rounds'][-1]['item_opts'] = {str(q): v for q, v in io.items()}
    return out


def write_pages(root, D, ctx, pages, tpl, footer, info):
    E = D['exam']
    cc = D['cc']
    side = R.sidebar(D, ctx, info['exam_cat'], exam=True)
    for e in info['published']:
        _pe = pe_on(D, e)  # exam.per_exam (zh 2026-12-24)
        for pg in e['_pages']:
            data = page_data(root, D, e, pg)
            write(root, pg['data'], json.dumps(data, ensure_ascii=False, separators=(',', ':')))
            write(root, pg['url'], round_page(D, e, pg, data, info, tpl, footer, side))
        write(root, '/%s/%s/%s/' % (cc, XD(D), e['slug']), list_page(D, e, info, tpl, footer, side))
        for old_, new_ in (e.get('moved') or {}).items():  # 주소를 바꾼 회차 쪽: 새 주소로 넘김 (zh NCRE 2026-12-26)
            nu = '/%s/%s/%s/%s' % (cc, XD(D), e['slug'], new_)
            write(root, '/%s/%s/%s/%s' % (cc, XD(D), e['slug'], old_), '<!DOCTYPE html><html lang="%s"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>%s</title><link rel="canonical" href="%s"><meta http-equiv="refresh" content="0;url=%s"></head><body><a href="%s">%s</a></body></html>' % (D['lang'], esc(e['exam']), R.SITE + nu, nu, nu, esc(e['exam'])))
        pe_off(D, _pe)
    write(root, R.cat_url(D, info['exam_cat']), exam_home(D, ctx, pages, info, tpl, footer, side))
    write(root, '/%s/%s/%s' % (cc, XD(D), D['exam'].get('solve_slug', 'resolver.html')), solve_window(D, tpl, footer, 'resolver'))
    write(root, '/%s/%s/%s' % (cc, XD(D), D['exam'].get('essay_slug', 'redacao.html')), solve_window(D, tpl, footer, 'redacao'))


def crumbs(D, items):
    return '<nav class="rd-bc">%s</nav>' % ' › '.join(('<a href="%s">%s</a>' % (esc(u), esc(n))) if u else '<span>%s</span>' % esc(n) for n, u in items)


def short_part(D, e, p):
    """회차 제목용 짧은 부 이름: 부 이름에서 연도와 시험 이름에 이미 있는 낱말을 뺌 ('Encceja Nacional 2024' → 'Nacional', 'XXXI Exame de Ordem Unificado' → 'XXXI')"""
    part = p['part'] or ''
    if not part:
        return ''
    full = (D['exam'].get('full') or {}).get(e['slug']) or e.get('full_local') or ''
    toks = set(w.lower() for w in re.findall(r'\w+', ' '.join([e['exam'], e.get('_name0', ''), full])))
    q = re.sub(r'(?<!\S)%d(?!\S)' % p['year'], ' ', part)
    q = ' '.join(w for w in q.split() if not (re.sub(r'\W', '', w) and re.sub(r'\W', '', w).lower() in toks))
    return re.sub(r'^[\s\W]+|[\s\W]+$', '', q) if re.search(r'\w', q) else ''


def short_title(D, e, pg, title):
    """회차 제목이 너무 길면(기본 70자 넘음, exam.title_max) 짧은 틀로: 과목·책 이름 빼기 → 부 이름 줄이기 → 짧은 꼬리말(exam.t_title_s).
    목표 65자 이하, 안 되면 가장 짧은 것. 짧은 부 이름이 같은 시험의 다른 회차와 겹치면 쓰지 않음 (2026-12-23)"""
    E = D['exam']
    if len(title) <= E.get('title_max', 70):
        return title
    y, part = pg['year'], pg['part']
    sp = short_part(D, e, pg)
    sib = [(q['year'], short_part(D, e, q)) for q in e['_pages'] if q['pid'] != pg['pid']]
    yls = [YL(D, y, part)]
    if (y, sp) not in sib and YL(D, y, sp) != yls[0]:
        yls.insert(0, YL(D, y, sp))  # 겹치는 낱말을 뺀 짧은 부 이름을 먼저
    tails = E.get('t_title_s', [] if 't_title_0' in E else ['{ex} {y}: gabarito oficial'])  # 기본(포르투갈어)은 틀이 없는 브라질만
    tails = [tails] if isinstance(tails, str) else tails
    cands = [L(D, 't_title_0', '{ex} {y}{secs}: corrigir com gabarito oficial', ex=e['exam'], y=yy, secs='') for yy in yls]
    for t in tails:
        for yy in yls:
            s = t
            for a, b in (('ex', e['exam']), ('y', yy)):
                s = s.replace('{%s}' % a, b)
            cands.append(s)
    cands = [c for c in cands if c and len(c) < len(title)]
    ok = [c for c in cands if len(c) <= 65]
    return ok[0] if ok else (min(cands, key=len) if cands else title)


def round_page(D, e, pg, data, info, tpl, footer, side):
    E = D['exam']
    cc = D['cc']
    ex, y, part, org = e['exam'], pg['year'], pg['part'], e.get('org', '')
    cads = [c for c, _ in pg['rounds']]
    colors = [re.sub(E.get('cad_rx', r'^Caderno\s+\d+\s*'), '', c).strip() for c in cads]  # 독일 'Gruppe A' → 'A' (cad_rx, cad_lower=false)
    colors = [x.lower() for x in colors] if E.get('cad_lower', True) else colors
    _cu = (lambda xs: list(dict.fromkeys(xs))) if E.get('cad_uniq') else (lambda xs: xs)  # 같은 이름 묶음('Inglés · Examen 1/2' → 'Inglés')은 제목·설명에 한 번만 (exam.cad_uniq, co 2026-12-24)
    _ls = E.get('t_list_sep', ', ')  # 목록 사이 기호 (중국어 '、', zh 2026-12-24)
    colors_txt = _ls.join(x for x in _cu(colors) if x)
    first = pg['rounds'][0][1]
    secs = data['rounds'][0]['sections']
    sec_txt = L(D, 't_and', ' e ').join(short_sec(s['name_local']).replace(' e suas Tecnologias', '') for s in secs if s.get('name_local'))
    pl = (' ' + part) if part else ''
    cl = [x for x in _cu(colors) if x]
    if len(cl) > 1:
        title = L(D, 't_title_n', '{ex} {y}: corrigir pelo caderno {a} ou {b}', ex=ex, y=YL(D, y, part), a=_ls.join(cl[:-1]), b=cl[-1])
    elif cl:
        title = L(D, 't_title_1', '{ex} {y} caderno {a}: corrigir com gabarito oficial', ex=ex, y=YL(D, y, part), a=cl[0])
    else:
        title = L(D, 't_title_0', '{ex} {y}{secs}: corrigir com gabarito oficial', ex=ex, y=YL(D, y, part), secs=(' (' + sec_txt + ')') if sec_txt else '')
    title = short_title(D, e, pg, title)
    desc = L(D, 't_desc', '{ex} {y} — {what}. Gabarito oficial do {org}{cads}; marque no cartão-resposta online e veja os acertos por área na hora.',
             ex=ex, y=YL(D, y, part), what=sec_txt or L(D, 't_nq', '{n} questões', n=qrange(first)[1] - qrange(first)[0] + 1), org=org,
             cads=L(D, 't_desc_cads', ' para os cadernos {c}', c=colors_txt) if colors_txt else '')
    date = next((r.get('date') for _, r in pg['rounds'] if r.get('date')), None)
    nq = qrange(first)[1] - qrange(first)[0] + 1
    dur = first.get('duration_min')
    # day tabs (sibling parts)
    sib = [p for p in e['_pages'] if p['year'] == y]
    tabs = ''
    if len(sib) > 1:
        tabs = '<div class="rd-rks">%s</div>' % ''.join('<a class="rk%s" href="%s">%s</a>' % (' on' if p['pid'] == pg['pid'] else '', p['url'], esc(p['part'] or str(y))) for p in sib)
    blocks = []
    faq_extra = []
    for ri, (cad, r) in enumerate(pg['rounds']):
        rd = data['rounds'][ri]
        aid = R.slugify(cad) or 'r%d' % ri
        k = rd['key']
        ann = [str(qrange(r)[0] + i) for i, x in enumerate(k or []) if x == '*']
        files = []
        covered, essay_done = set(), False  # ▶ 단추가 붙은 영역 / 글쓰기 단추
        for f in rd['files']:
            href = f['local'] or f['url']
            if f['kind'] == 'prova':
                sis = list(enumerate(rd['sections']))
                provas = [x for x in rd['files'] if x['kind'] == 'prova']
                if len(provas) > 1:
                    # 영역마다 시험지가 따로(일본 医師 A問題~F問題 + 別冊, 看護師 午前 問題·午後 問題): 그 영역 이름과 같은(없으면 그 이름으로 시작하는) 첫 파일 줄에만 ▶.
                    # 어느 영역도 안 맞으면 예전처럼 첫 시험지에 모두. 풀기 창(rd-exam.js pdfFile)도 같은 규칙으로 시험지를 고른다 (jp 2026-12-23)
                    def _pf(nm):
                        nm = nm or ''
                        hit = [i for i, x in enumerate(provas) if nm and (x['label'] or '') == nm] or [i for i, x in enumerate(provas) if nm and (x['label'] or '').startswith(nm)]
                        return hit[0] if hit else 0
                    me = provas.index(f)
                    sis = [(si, s) for si, s in sis if _pf(s.get('name_local')) == me]
                if not k:
                    sis = []  # 정답이 없는 회차(글쓰기만, 미국 Regents 2026 August 등)는 ▶ 풀기 단추 없이 ✎ 글쓰기만 — 최종 검토 2026-12-23
                btn = ''.join('<a class="gomr" href="%s" target="_blank" rel="noopener">▶ %s</a>' % (resolver_url(D, pg, ri, si), esc(short_sec(s['name_local']) or E['resolve'])) for si, s in sis)
                covered |= set(si for si, _ in sis)
                if rd['essay']:
                    essay_done = True
                    btn += '<a class="gomr es" href="%s" target="_blank" rel="noopener">%s</a>' % (essay_url(D, pg, ri), esc(E['write']))
                files.append('<div class="gf"><div class="gfl"><span class="pdf">PDF</span><a class="nm" href="%s" target="_blank" rel="noopener">%s</a>%s</div><p>%s</p></div>' % (
                    esc(href), esc(f['label'] if (f['label'] and not cad and E.get('t_file_label_only')) else '%s — %s' % (E['file_prova'], f['label'] or cad)), btn, esc(E['official'])))
            elif f['kind'] in ('gabarito', 'loesung'):
                files.append('<div class="gf"><div class="gfl"><span class="pdf">PDF</span><a class="nm" href="%s" target="_blank" rel="noopener">%s</a></div><p>%s</p></div>' % (
                    esc(href), esc(f['label'] if (f['label'] and not cad and E.get('t_file_label_only')) else '%s — %s' % (E['file_gab'], cad)), esc(E['official'])))
        miss = [(si, s) for si, s in enumerate(rd['sections']) if k and si not in covered]
        if miss or (rd['essay'] and not essay_done):
            # 시험지 파일이 없거나(독일 Heilpraktiker·브라질 OAB 정답표만 등) 영역 이름과 맞는 시험지 줄이 없는 영역 — 답안 카드만으로 채점하는 ▶ 단추
            # (검사 check_solve.py 2026-12-23: 이 단추가 없어 풀기 창을 열 수 없던 회차가 br·jp·us 에 있었음)
            files.insert(0, '<div class="gf"><div class="gfl"><span class="pdf">✓</span><span class="nm">%s</span>%s</div><p>%s</p></div>' % (
                esc(L(D, 't_card_only', E['r_card'])),
                ''.join('<a class="gomr" href="%s" target="_blank" rel="noopener">▶ %s</a>' % (resolver_url(D, pg, ri, si), esc(short_sec(s['name_local']) or E['resolve']))
                        for si, s in miss)
                + (('<a class="gomr es" href="%s" target="_blank" rel="noopener">%s</a>' % (essay_url(D, pg, ri), esc(E['write']))) if rd['essay'] and not essay_done else ''),  # 글쓰기 문항도 (미국 Regents 2026-12-23)
                esc(L(D, 't_card_only_note', ''))))
        whole = ''
        if k and len(rd['sections']) > 1:
            whole = '<a class="gfull" href="%s" target="_blank" rel="noopener">%s</a>' % (
                resolver_url(D, pg, ri), esc(X(D, 'whole', part=part or cad, n=nqs(r), t=(' · ' + hm(dur, D)) if dur else '')))  # cad_nq: 묶음마다 자기 문항 수 (zh 2026-12-24, 江苏卷 '整套物理 · 70 题' 고침)
        grid = ''
        if k:
            stabs = ''.join('<button type="button" class="st%s" data-s="%d">%s</button>' % (' on' if si == 0 else '', si, esc(short_sec(s['name_local']))) for si, s in enumerate(rd['sections']))
            if len(rd['sections']) == 1 and not rd['sections'][0].get('name_local'):
                stabs = ''  # 이름 없는 영역 하나(宅建 50문항): 빈 탭 단추를 만들지 않음 (jp)
            hsn = set(HS.nums(D, e, r))
            cells = []
            for si, s in enumerate(rd['sections']):
                for q in range(s['from'], s['to'] + 1):
                    v = k[q - qrange(r)[0]]
                    lab = E['annulled'] if v == '*' else (E['open_item'] if v == '-' else (v[4:] if v.startswith('num:') else v.replace('|', '/')))
                    if v.startswith('num:'):
                        lab = v[4:]  # 숫자 입력 문항 (jp 医師 A074 "num:040")
                    m_of = re.match(r'^(?:([A-Z]+)\+)?(\d+)of:([A-Z0-9]+)$', v)
                    if m_of:  # '2of:ADE' 원문 대신 '2 aus ADE' (최종 검토 2026-12-23, de Heilpraktiker)
                        fm = L(D, 'k_nof', {'de': '{n} aus {o}', 'ja': '{o}から{n}つ', 'pt': '{n} de {o}'}.get(D['lang'][:2], '{n} of {o}'), n=m_of.group(2), o=m_of.group(3))
                        lab = (m_of.group(1) + ' + ' + fm) if m_of.group(1) else fm
                    cells.append('<button type="button" class="gc2%s" data-s="%d" data-q="%d"%s><b>%d</b><span>%s %s</span></button>' % (
                        ' hs' if q in hsn else '', si, q, '' if si == 0 else ' hidden', q, esc(E['gab']), esc(lab)))
            grid = (('<details class="gb gmap" data-ri="' + str(ri) + '" data-ex="%s" data-y="%d"' + ((' data-vq="%s"' % esc(E['map_video_q'])) if E.get('map_video_q') else '') + '%s><summary class="bh"><h3>%s</h3><span>%s</span></summary><div class="stabs">%s</div>'
                    '<div class="ggrid">%s</div><p class="ginfo">%s</p></details>') % (esc(ex if y else '%s %s' % (ex, part)), y, ' open' if ri == 0 else '', esc('%s — %s' % (E['map_h'], cad) if cad else E['map_h']), esc(HS.tx(D)['hint'] if hsn else E['map_hint']), stabs, ''.join(cells), esc(E['map_info'])))
        ann_txt = (' · %s: %s' % (E['annulled'], ', '.join(ann))) if ann else ''
        vt = ''
        if rd['variants']:
            vt = ' · ' + ', '.join('%d–%d: %s' % (v['from'], v['to'], E['lang_opts'].get(v['name'], v['name'])) for v in rd['variants'])
        blocks.append(('<section class="gt rd-cad %s" id="%s"><h2>%s%s%s%s' + esc(L(D, 't_cad_h', ': gabarito e correção')) + '</h2><p class="subs">%s <span>· %d %s%s%s</span></p>'
                      '<div class="gb gfiles">%s</div>%s%s</section>') % (
                          HS.tone(e), aid, esc(ex), ' ' + esc(YL(D, y, part)), '' if (not cad and E.get('cad_trim')) else ' ', esc(cad[:1].lower() + cad[1:] if cad.lower().startswith('caderno') else cad),
                          ' · '.join('%s (%d–%d)' % (esc(short_sec(s['name_local'])), s['from'], s['to']) for s in rd['sections']),
                          nqs(r), esc(L(D, 't_q', 'questões')), esc(ann_txt), esc(vt), ''.join(files), whole, grid))  # exam.cad_nq: 묶음마다 자기 문항 수 (cl 2026-12-23)
        if data.get('options') is None:  # 글쓰기만 있는 시험(보기·문항 없음, 이탈리아 Maturità 1차): '(1–0) · 0 문항' 줄을 빼기 (it 2026-12-23)
            blocks[-1] = re.sub(r'<p class="subs">.*?</p>', '', blocks[-1], count=1, flags=re.S)
        if cad and E.get('t_cad_faq_q'):
            # 나라 말 '이 묶음(Gruppe·caderno)으로 채점하는 법' 문답 (독일 등)
            faq_extra.append((L(D, 't_cad_faq_q', '', ex=ex, y=YL(D, y, part), cad=cad),
                              L(D, 't_cad_faq_a', '', cad=cad, ann=L(D, 't_cad_faq_ann', '', q=', '.join(ann)) if ann else '')))
        elif cad and not D['exam'].get('t_no_cad_faq'):
            faq_extra.append(('Como corrigir o %s %d%s pelo %s?' % (ex, y, pl, cad.lower() if cad.lower().startswith('caderno') else 'caderno ' + cad),
                              'Abra a seção “%s” nesta página e toque em ▶ ao lado da área. O cartão-resposta já vem com o gabarito oficial desse caderno%s.' % (
                                  cad, (' e as questões anuladas (%s) contam como acerto' % ', '.join(ann)) if ann else '')))
    facts = []
    if date:
        facts.append(X(D, 'applied', d=fmt_date(date, D)))
    opts = data['options']
    if nq or opts:  # 글쓰기만 있는 시험(보기 없음, 문항 0 — 이탈리아 Maturità 1차 시험)은 문항 수·보기 수를 안 보임 (it 2026-12-23)
        facts.append(L(D, 't_nq', '{n} questões', n=nq))
    if dur:
        facts.append(hm(dur, D))
    if opts:
        facts.append(L(D, 't_nopt', '{n} alternativas ({a}–{b})', n=len(opts), a=opts[0], b=opts[-1]))
    faq = [(q.replace('{org}', org), a.replace('{org}', org)) for q, a in E['faq']]
    faq = faq_extra[:2] + faq
    faq.append((L(D, 't_faq_tri_q', 'Quantos acertos preciso no {ex} {y} para uma boa nota?', ex=ex, y=y),
                L(D, 't_faq_tri_a', 'Não existe um número fixo: {tri} Use a calculadora de nota estimada depois de corrigir os seus acertos.', tri=E['tri'])) if (e.get('format') or {}).get('scoring') == 'scaled_table' else
               (L(D, 't_faq_score_q', 'Como é a pontuação do {ex}?', ex=ex), (e.get('format') or {}).get('notes_local') or ''))
    faq = [x for x in faq if x[1]]
    other = ''.join('<a class="%s" href="%s">%s %s</a>' % ('on' if p['year'] == y and p['part'] == part else '', p['url'], esc(ex),
                                                       esc(YL(D, p['year'], p['part'])) if D['exam'].get('part_from_label') or not y else p['year'])
                    for p in e['_pages'] if p['part'] == part or D['exam'].get('part_from_label') or not y)
    see = ''.join('<li><a href="%s"><b>%s</b><span>%s</span></a></li>' % (esc(u), esc(n), esc(s)) for n, u, s in
                  [(n, u, '') for n, u in E['links']] + [(ex + ' — ' + E['tab_all'], '/%s/%s/%s/' % (cc, XD(D), e['slug']), '')])
    vote = '<div class="vt" data-vote="%s"><p>%s <span>· %s</span></p><div class="vs">%s</div></div>' % (
        esc(pg['url']), esc(E['vote_h']), esc(E['vote_note']), ''.join('<button type="button" class="vv" data-v="%d"><b>%s</b></button>' % (i, esc(v)) for i, v in enumerate(E['votes'])))
    howfacts = '%s %s: %s. %s' % (ex, YL(D, y, part), ', '.join(facts), (e.get('format') or {}).get('notes_local') or '')
    secs_desc = '; '.join(L(D, 't_secs', '{s}: questões {a} a {b}', s=s['name_local'], a=s['from'], b=s['to']) for s in secs)
    if data.get('options') is None:  # 글쓰기만 있는 시험: 문항 구간 글 없음 (it 2026-12-23)
        secs_desc = ''
    if E.get('cad_nq'):
        # 한 쪽에 문항 수·보기 수·날짜가 다른 묶음 여러 개(칠레 PAES: CL 65·M1 65·M2 55문항, M2 는 A–E): 첫 묶음 값 대신 묶음마다 (cl 2026-12-23)
        cf = []
        for ri, (cad, r) in enumerate(pg['rounds']):
            ro = data['rounds'][ri].get('options') or data['options'] or ''
            f_ = ([X(D, 'applied', d=fmt_date(r['date'], D))] if r.get('date') else []) + [L(D, 't_nq', '{n} questões', n=nqs(r))]
            io_ = {len(v) for v in (data['rounds'][ri].get('item_opts') or {}).values() if v != 'num'}
            if io_ and (io_ | {len(ro)}) != {len(ro)}:  # 문항마다 보기 수가 다른 회차: '2–6 个选项' (검토 10번 보고, zh 2026-12-26)
                nio = len(data['rounds'][ri]['item_opts'])
                al_ = io_ if nio >= qrange(r)[1] - qrange(r)[0] + 1 else io_ | {len(ro)}
                if len(al_) > 1:
                    f_.append(X(D, 'chips_opt', n='%d–%d' % (min(al_), max(al_))))
                else:
                    f_.append(X(D, 'chips_opt', n=min(al_)))
            elif ro:
                f_.append(L(D, 't_nopt', '{n} alternativas ({a}–{b})', n=len(ro), a=ro[0], b=ro[-1]))
            cf.append(L(D, 't_cf', '{c}: {f}', c=colors[ri] or cad, f=L(D, 't_fact_sep', ', ').join(f_)))  # 중국어 '英语：70 题，…' (exam.t_cf·t_fact_sep, zh 2026-12-24 검토)
        howfacts = L(D, 't_howfacts_n', '{ex} {y} — {f}. {n}', ex=ex, y=YL(D, y, part), f=L(D, 't_secs_join', '; ').join(cf), n=(e.get('format') or {}).get('notes_local') or '')
        secs_desc = '; '.join(L(D, 't_secs', '{s}: questões {a} a {b}', s=s['name_local'], a=s['from'], b=s['to']) for rd_ in data['rounds'] for s in rd_['sections'])
        if E.get('t_secs_cad'):
            # 묶음 이름을 앞에 (중국 NCRE '单项选择题：第 1–30 题' 이 세 번 이름 없이 나오던 것 → 'Python（单项选择题：第 1–30 题）', zh 2026-12-24 검토)
            secs_desc = L(D, 't_secs_join', '; ').join(L(D, 't_secs_cad', '{c} ({l})', c=colors[ri] or pg['rounds'][ri][0], l=_ls.join(
                L(D, 't_secs', '{s}: questões {a} a {b}', s=s['name_local'], a=s['from'], b=s['to']) for s in rd_['sections'])) for ri, rd_ in enumerate(data['rounds']))
    rimg = D['card_images'].get(pg['url'])
    if rimg:
        D['img_shown'].append((pg['url'], rimg))  # 그림 사이트맵용 (2026-12-23)
    main = (crumbs(D, [(T(D, 'home'), D['home']), (D['catmap'][info['exam_cat']]['name'], R.cat_url(D, info['exam_cat'])), (ex, '/%s/%s/%s/' % (cc, XD(D), e['slug'])), (YL(D, y, part), None)])
            + '<div class="rd-ph"><img src="%s" alt="" width="58" height="58"><h1>%s</h1>%s</div>' % (R.icon(info['exam_cat'], D), X(D, 'round_h1', exam=esc(ex), year=esc(YL(D, y, part))),
                ('<img class="rd-phimg" src="%s" alt="%s" width="240" height="135">' % (esc(rimg), esc(R.img_alt(D, rimg)))) if rimg else '')
            + '<p class="rd-lead2">%s</p>' % esc(X(D, 'round_lead', exam=e.get('_hn', ex) if E.get('full_round', True) else ex, year=YL(D, y, part), org=org))
            + '<div class="rd-xtools">%s</div>' % save_btn(D, pg['url'], '%s %s' % (ex, YL(D, y, part)))
            + tabs
            + ('<nav class="rd-cadnav">%s</nav>' % ''.join('<a href="#%s">%s</a>' % (R.slugify(c) or 'r%d' % i, esc(c)) for i, c in enumerate(cads)) if len(cads) > 1 else '')
            + '<p class="rd-mut">%s</p>' % esc(E['pick_part'])
            + ''.join(blocks)
            + HS.section(D, e, pg)
            + vote
            + '<section class="cardx"><h2>%s</h2><p>%s</p><p>%s</p><h2>%s</h2><p>%s</p>%s</section>' % (
                esc(X(D, 'how_h', exam=ex, year=YL(D, y, part))), esc(howfacts), esc(secs_desc), esc(E['how_resolver_h']), esc(E['how_resolver']),
                ('<h2>%s</h2><p>%s</p>' % (esc(E['tri_h']), esc(E['tri']))) if (e.get('format') or {}).get('scoring') == 'scaled_table' else '')
            + '<section class="cardx faq2"><h2>%s</h2>%s</section>' % (esc(T(D, 'faq_h1')), ''.join('<details%s><summary>%s</summary><p>%s</p></details>' % (' open' if i == 0 else '', esc(q), esc(a)) for i, (q, a) in enumerate(faq)))
            + '<section class="cardx"><h2>%s</h2><div class="rd-yrs">%s</div></section>' % (esc(X(D, 'other_years', exam=ex)), other)
            + '<section class="cardx"><h2>%s</h2><ul class="rel2">%s</ul></section>' % (esc(E['see_also']), see)
            + '<p class="rd-src">%s</p>' % esc(X(D, 'src', org=org, lic=(e.get('license') or {}).get('text', '')))
            + R.share_block(D, lead=False))
    ld = [R.crumb_ld([(T(D, 'home'), D['home']), (D['catmap'][info['exam_cat']]['name'], R.cat_url(D, info['exam_cat'])), (ex, '/%s/%s/%s/' % (cc, XD(D), e['slug'])), (YL(D, y, part), pg['url'])]),
          ld_faq(faq),
          {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': title, 'description': desc, 'url': R.SITE + pg['url'], 'inLanguage': D['lang'],
           'learningResourceType': 'Practice exam', 'educationalUse': 'assessment', 'isAccessibleForFree': True,
           'provider': {'@type': 'Organization', 'name': D['site_name'], 'url': R.SITE + '/'},
           'about': {'@type': 'Thing', 'name': ex}, 'datePublished': date or None}]
    ld[2] = {k: v for k, v in ld[2].items() if v is not None}
    head = R.new_head(D, tpl, title, desc, pg['url'], ld, manifest=R.manifest_path(D, info['exam_cat']))
    return R.page(D, head, main, side, info['exam_cat'], footer)


def exam_guide(url):
    fp = os.path.join(BUILD, 'guides', url.strip('/'), 'index.html')
    if not os.path.isfile(fp):
        return '', {}
    g = '<link rel="stylesheet" href="/assets/hl-guide.css?v=2" id="hl-guide-css"><!--hl:guide-->' + open(fp, encoding='utf-8').read().strip()
    return g, (read_json(os.path.join(BUILD, 'kw', 'titles_guides.json')) or {}).get(url + 'index.html', {})


def guide_faq(g):
    tx = lambda s: ' '.join(re.sub(r'<[^>]+>', ' ', s).split())
    return [(tx(q), tx(a)) for q, a in re.findall(r'<details class="g-q"><summary>(.*?)</summary><div>(.*?)</div></details>', g, re.S)]


def list_page(D, e, info, tpl, footer, side):
    E = D['exam']
    cc = D['cc']
    ex, org = e['exam'], e.get('org', '')
    years = info['years']
    y0, y1 = pub_years(e, years)
    url = '/%s/%s/%s/' % (cc, XD(D), e['slug'])
    parts = []
    for p in e['_pages']:
        if p['part'] not in parts:
            parts.append(p['part'])
    has_essay = any(r.get('essay_parts') for p in e['_pages'] for _, r in p['rounds'])
    tabs = ['<button type="button" class="on" data-t="all">%s</button>' % esc(E['tab_all'])]
    tabs += ['<button type="button" data-t="%s">%s</button>' % (esc(R.slugify(pt)), esc(pt)) for pt in parts if pt]
    if has_essay:
        tabs.append('<button type="button" data-t="essay">%s</button>' % esc(E['essay_tab']))
    rows = []
    if e.get('undated'):  # 연도 대신 급수 줄
        rows = ['<tr><td class="y">%s</td><td><a class="gomr" data-t="%s" href="%s">%s</a></td></tr>' % (esc(p['part']), esc(R.slugify(p['part'])), p['url'], esc(X(D, 'resolve') + ' · ' + L(D, 't_ncad', '{n} cadernos', n=len(p['rounds'])))) for p in e['_pages']]
        tabs, years = tabs[:1], []
    for y in years:
        ps = [p for p in e['_pages'] if p['year'] == y]
        if not ps and e.get('only_pub'):  # 실린 연도만 (매년 회차가 있는 시험이 아니거나 앞 연도 근거가 없는 시험)
            continue
        if not ps:
            rows.append('<tr id="y%d"><td class="y">%d</td><td><span class="prep">%s</span></td></tr>' % (y, y, esc(E['prep'])))
            continue
        btns = []
        for p in ps:
            btns.append('<a class="gomr" data-t="%s" href="%s">▶ %s</a>' % (esc(R.slugify(p['part'])), p['url'], esc(p['part'] or E['resolve'].replace('▶ ', ''))))
            for ri, (cad, r) in enumerate(p['rounds']):
                if r.get('essay_parts'):
                    btns.append('<a class="gomr es" data-t="essay" href="%s#%s">%s</a>' % (p['url'], R.slugify(cad) or 'r%d' % ri, esc(E['write'])))
                    break
        rows.append('<tr id="y%d"><td class="y">%d</td><td>%s</td></tr>' % (y, y, ''.join(btns)))
    r0 = e['_pages'][0]['rounds'][0][1]
    nq_total = sum(nqs(r) for p in e['_pages'] if p['year'] == e['_pages'][0]['year'] for _, r in p['rounds'][:1])
    if (e.get('format') or {}).get('options', 'ABCDE') is None:  # 글쓰기만 있는 시험(보기 없음 — 이탈리아 Maturità 1차): 문항·보기 수 칩 없음 (it 2026-12-23)
        chips = [X(D, 'chips_org', org=org)]
    else:
        chips = [X(D, 'chips_org', org=org), X(D, 'chips_q', n=nq_total), X(D, 'chips_opt', n=len((e.get('format') or {}).get('options', 'ABCDE')))]
    if E.get('cad_nq'):  # 묶음마다 문항·보기 수가 다른 시험(칠레 PAES CL·M1 65, M2 55문항, M2 일부 A–E): 첫 묶음 값 대신 범위 '55–65', '4–5' (검토 10, 2026-12-24)
        rr = [r for p in e['_pages'] for _, r in p['rounds']]
        qs = sorted({nqs(r) for r in rr})
        os_ = sorted({len(r.get('options') or (e.get('format') or {}).get('options') or 'ABCDE') for r in rr}
                     | {len(v) for r in rr for v in (r.get('options_per_item') or {}).values() if v != 'num'})  # 문항마다 보기 수가 다른 회차(콜롬비아 영어 A–G) — 범위에 넣음 (검토 11)
        rng = lambda v: '%d–%d' % (v[0], v[-1]) if len(v) > 1 else str(v[0])
        chips[1:3] = [X(D, 'chips_q', n=rng(qs)), X(D, 'chips_opt', n=rng(os_))]
    if len(parts) > 1:
        chips.append(X(D, 'chips_days', n=len(parts)))
    if has_essay:
        chips.append(E['chips_essay'])
    notes = (e.get('format') or {}).get('notes_local') or ''
    faq = [(L(D, 't_years_q', 'Quais anos do {ex} estão disponíveis?', ex=ex), L(D, 't_years_a', 'Os anos com prova e gabarito oficiais conferidos têm o botão ▶. Os outros aparecem como “{prep}” até conferirmos o gabarito oficial.', prep=E['prep']))]
    faq += [(q.replace('{org}', org), a.replace('{org}', org)) for q, a in E['faq'][:2]]
    title = one_year(X(D, 'list_title', exam=ex, y0=y0, y1=y1), y0, y1)
    desc = X(D, 'list_desc', exam=e.get('_hn', ex), org=org)  # 정식 이름까지 (2026-12-23)
    if e.get('_img'):
        D['img_shown'].append((url, e['_img']))  # 그림 사이트맵용 (2026-12-23)
    guide, g_t = exam_guide(url)  # 실제 검색어로 쓴 안내 글·제목 (build/guides/<시험 목록 쪽>/index.html, 2026-12-26)
    title, desc = g_t.get('title') and g_t['title'] + ' | Hong Life' or title, g_t.get('desc') or desc
    main = (crumbs(D, [(T(D, 'home'), D['home']), (D['catmap'][info['exam_cat']]['name'], R.cat_url(D, info['exam_cat'])), (ex, None)])
            + '<div class="rd-ph"><img src="%s" alt="" width="58" height="58"><h1>%s</h1>%s</div>' % (R.icon(info['exam_cat'], D), esc(g_t['h1']) if g_t.get('h1') else one_year(X(D, 'list_h1', exam=esc(e.get('_hn', ex)), y0=y0, y1=y1), y0, y1),
                ('<img class="rd-phimg" src="%s" alt="%s" width="240" height="135">' % (esc(e['_img']), esc(R.img_alt(D, e['_img'])))) if e.get('_img') else '')
            + '<div class="chips2">%s</div>' % ''.join('<span>%s</span>' % esc(c) for c in chips)
            + '<div class="rd-xtools">%s</div>' % save_btn(D, url, ex)
            + '<section class="xs rd-ylist"><div class="xtabs">%s</div><table class="ytab"><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></section>' % (
                ''.join(tabs), esc(E['year_col']), esc(E['files_col']), ''.join(rows))
            + '<section class="xs"><h2>%s</h2><p class="rd-p">%s %s</p></section>' % (esc(L(D, 't_about_ex', 'Sobre o {ex}', ex=ex)), esc(desc), esc(notes))
            + '<section class="xs faq2"><h2>%s</h2>%s</section>' % (esc(T(D, 'faq_h1')), ''.join('<details%s><summary>%s</summary><p>%s</p></details>' % (' open' if i == 0 else '', esc(q), esc(a)) for i, (q, a) in enumerate(faq)))
            + guide
            + '<section class="xs"><h2>%s</h2><div class="rd-xsaved" data-empty="%s"><p class="rd-mut">%s</p></div></section>' % (esc(E['saved_h']), esc(E['saved_empty']), esc(E['saved_empty']))
            + R.share_block(D, lead=False))
    ld = [R.crumb_ld([(T(D, 'home'), D['home']), (D['catmap'][info['exam_cat']]['name'], R.cat_url(D, info['exam_cat'])), (ex, url)]), ld_faq(faq + guide_faq(guide))]
    head = R.new_head(D, tpl, title, desc, url, ld, manifest=R.manifest_path(D, info['exam_cat']))
    return R.page(D, head, main, side, info['exam_cat'], footer)


def exam_home(D, ctx, pages, info, tpl, footer, side):
    E = D['exam']
    cc = D['cc']
    c = D['catmap'][info['exam_cat']]
    url = R.cat_url(D, c['id'])
    pub = info['published']
    # classification rows
    rows = []
    for name, kind in E['rows']:
        links = []
        if kind == 'years':
            have = set(p['year'] for e in pub for p in e['_pages'])
            for y in info['years']:
                links.append(('<a href="#" data-y="%d">%d</a>' % (y, y)) if y in have else '<span class="off">%d</span>' % y)
        elif kind.startswith('group:'):
            gs = kind[6:].split(',')
            for e in info['model']:
                if e.get('group') in gs:
                    links.append(('<a href="/%s/%s/%s/">%s</a>' % (cc, XD(D), e['slug'], esc(e['exam']))) if e['_pages'] else
                                 '<span class="off" title="%s">%s</span>' % (esc(E['prep']), esc(e['exam'])))
        elif kind == 'subjects':
            for n, rx in E['subjects']:
                links.append('<a href="#" data-sub="%s">%s</a>' % (esc(rx), esc(n)))
        elif kind == 'links':
            for n, u in E['links']:
                links.append('<a href="%s">%s</a>' % (esc(u), esc(n)))
        if links:
            rows.append('<div class="xrow"><b>%s</b><div>%s</div></div>' % (esc(name), ''.join(links)))
    ban = ''
    newest = sorted([(p['year'], e, p) for e in pub for p in e['_pages']], key=lambda x: (-x[0], -len(x[1].get('rounds', [])), x[2]['part']))
    if newest:
        y, e, p = newest[0]
        ncad = sum(len(pp['rounds']) for pp in e['_pages'] if pp['year'] == y)
        ban = '<div class="xban"><img src="%s" alt="%s" width="64" height="64" style="object-fit:cover"><div><h3>%s</h3><p>%s</p></div><a href="%s">%s</a></div>' % (
            e.get('_img') or R.icon(c['id'], D), esc(R.img_alt(D, e.get('_img'))), esc(X(D, 'ban_new', exam=e['exam'], year=y)), esc(X(D, 'ban_sub', n=ncad)), p['url'], esc(D['s']['pick_btn']))
    items = []
    for y, e, p in newest:
        g = E['groups'].get(e.get('group'), E['tabs'][0])
        _rr = p['rounds'] if E.get('list_all_cads') else p['rounds'][:1]  # 한 연도 쪽에 과목이 다른 묶음이 여럿(콜롬비아 2026 수학·독해): 목록 줄·과목 거르기에 모두 (exam.list_all_cads, co 2026-12-24)
        secn = [short_sec(s['name_local']) for _, r in _rr for s in (r.get('sections') or [])]
        secn = ' · '.join(list(dict.fromkeys(secn)) if E.get('list_all_cads') else secn)
        subj = ' '.join(s['name_local'] for _, r in _rr for s in (r.get('sections') or [])) + (' essay' if any(r.get('essay_parts') for _, r in p['rounds']) else '')
        items.append('<div class="xli" data-g="%s" data-y="%d" data-sub="%s" data-n="%s"><span class="yb">%s</span><span class="tx"><b>%s %s</b><span>%s · %s</span></span><a class="go" href="%s">%s</a></div>' % (
            esc(g), y, esc(subj), esc(('%s %d %s %s' % (e['exam'], y, p['part'], secn)).lower()), y or '★', esc(e['exam']), esc(YL(D, y, p['part'], ' · ')),
            esc(secn), esc(L(D, 't_ncad_1' if len(p['rounds']) == 1 and 't_ncad_1' in E else 't_ncad', '{n} cadernos', n=len(p['rounds']))), p['url'], esc(E['resolve'])))
    for e in info['model']:
        if not e['_pages']:
            g = E['groups'].get(e.get('group'), E['tabs'][0])
            items.append('<div class="xli" data-g="%s" data-n="%s"><span class="yb off">—</span><span class="tx"><b>%s</b><span>%s</span></span><span class="go off">%s</span></div>' % (
                esc(g), esc(e['exam'].lower()), esc(e['exam']), esc(e.get('org', '')), esc(E['prep'])))
    tabs = ''.join('<button type="button"%s data-g="%s">%s</button>' % (' class="on"' if i == 0 else '', '*' if (i == 3 or t == E.get('tabs_all')) else esc(t), esc(t)) for i, t in enumerate(E['tabs'][:4]))  # tabs_all = 전체 탭 이름 (탭 3개인 나라, jp)
    latest = ''.join('<a href="%s"><b>%s %s</b><span>%s</span><em>%s</em></a>' % (p['url'], esc(e['exam']), esc(YL(D, y, p['part'], ' · ')),
                                                                                 esc(' · '.join(dict.fromkeys(short_sec(s['name_local']) for _, r in p['rounds'] for s in (r.get('sections') or []))) if E.get('list_all_cads') else
                                                                                     ' · '.join(short_sec(s['name_local']) for s in (p['rounds'][0][1].get('sections') or []))),
                                                                                 esc(E['resolve'])) for y, e, p in newest[:4])
    calcs = [q for q in ctx['by_cat'].get(c['id'], []) if not q.get('generated')]
    calc_html = ''
    if calcs:
        calc_html = '<section class="xs"><h2>%s</h2><div class="rd-list">%s</div></section>' % (esc(T(D, 'tab_calc')), ''.join(R.card(D, q) for q in sorted(calcs, key=lambda x: x['rank'])))
    main = (crumbs(D, [(T(D, 'home'), D['home']), (c['name'], None)])
            + '<div class="rd-ph"><img src="%s" alt="" width="58" height="58"><h1>%s</h1></div>' % (R.icon(c['id'], D), E['home_h1_html'])
            + '<p class="rd-lead2">%s</p>' % esc(E['home_lead'])
            + '<form class="xsearch" onsubmit="return false" role="search"><span aria-hidden="true">🔍</span><input type="search" class="rd-xq" placeholder="%s" aria-label="%s"><button type="submit">%s</button></form>' % (
                esc(E['search_ph']), esc(E['search_ph']), esc(T(D, 'search_btn')))
            + '<div class="xrows">%s</div>' % ''.join(rows)
            + ban
            + '<section class="xs rd-xhome"><h2>%s</h2><p class="sd">%s</p><div class="xtabs">%s</div><div class="xlist">%s</div><p class="rd-empty rd-mut" hidden>%s</p></section>' % (
                esc(E['solve_h']), esc(E['solve_sd']), tabs, ''.join(items), esc(T(D, 'no_result')))
            + ('<section class="xs"><h2>%s</h2><div class="xgrid">%s</div></section>' % (esc(E['latest_h']), latest) if latest else '')
            + calc_html
            + '<section class="xs"><h2>%s</h2><p class="rd-p">%s</p></section>' % (esc(E['about_h']), esc(E['about']))
            + R.share_block(D, lead=False))
    title = L(D, 't_home_title', '{cat}: provas anteriores com gabarito para corrigir | {site}', cat=c['name'], site=D['site_name'])
    ld = [R.crumb_ld([(T(D, 'home'), D['home']), (c['name'], url)]),
          {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': c['name'], 'url': R.SITE + url, 'inLanguage': D['lang'], 'description': E['home_lead']}]
    # 공개 회차도 점수 계산기도 없는 시험 첫 화면('준비 중' 줄만)은 얇은 쪽 → 검색 제외 (사이트맵에도 build() 규칙대로 안 들어감, 최종 검토 6)
    head = R.new_head(D, tpl, title, E['home_lead'], url, ld, noindex=not (pub or calcs), manifest=R.manifest_path(D, c['id']))
    return R.page(D, head, main, side, c['id'], footer)


def solve_window(D, tpl, footer, kind):
    E = D['exam']
    cc = D['cc']
    cfg = {k: E[k] for k in E if k.startswith('r_') or k.startswith('e_') or k in ('lang_opts', 'annulled', 'open_item', 'gab', 'votes', 'vote_h', 'vote_note', 'prep')}
    cfg['home'] = D['home']
    cfg['sisu'] = E['links'][0][1] if E.get('links') else ''
    if 'result_link' in E:  # 결과 화면 '점수 계산기' 단추 주소 ('' = 숨김, 독일 Heilpraktiker 처럼 맞는 계산기가 없을 때)
        cfg['sisu'] = E['result_link']
    url = '/%s/%s/%s' % (cc, XD(D), D['exam'].get('solve_slug', 'resolver.html') if kind == 'resolver' else D['exam'].get('essay_slug', 'redacao.html'))
    title = ('%s — %s' % (E['r_card'], D['site_name'])) if kind == 'resolver' else ('%s — %s' % (E['e_sheet'], D['site_name']))
    head = R.new_head(D, tpl, title, E['home_lead'], url, [], noindex=True)
    head = head.replace('</head>', '<link rel="stylesheet" href="/assets/rd/rd-exam.css?v=%s"><script src="/assets/rd/rd-exam.js?v=%s" defer></script></head>' % (R.ASSET_V, R.ASSET_V))
    main = '<div id="rdx" class="rdx-%s" data-kind="%s"><noscript>JavaScript</noscript></div><script type="application/json" id="rdx-cfg">%s</script>' % (
        kind, kind, json.dumps(cfg, ensure_ascii=False).replace('</', '<\\/'))
    return ('%s\n<body class="rd rd-solve" data-rd-cc="%s">\n%s\n%s\n%s\n</body>\n</html>\n' % (head, cc, R.header(D, next((c['id'] for c in D['categories'] if c.get('exam')), None)), main, footer))


if __name__ == '__main__':
    root = sys.argv[1] if len(sys.argv) > 1 else '_site'
    print('gen_exams: run through build/redesign/patch_redesign.py (needs the page index and sidebar).')
