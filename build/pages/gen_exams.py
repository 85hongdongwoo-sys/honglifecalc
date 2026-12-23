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
from rdlib import esc, X, T  # noqa

YEARS = 10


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
    return s.replace('%d–%d' % (y0, y1), str(y0)) if y0 == y1 else s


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


def variants(r):
    out = []
    for rk, v in (r.get('key_variants') or {}).items():
        m = re.match(r'(\d+)-(\d+):(.+)', rk)
        if m:
            out.append({'from': int(m.group(1)), 'to': int(m.group(2)), 'name': m.group(3), 'key': list(v) if isinstance(v, str) else v})
    return out


def publishable(r):
    k = norm_key(r)
    if r.get('essay_parts') and not k:
        return True
    if not k or any(x == '?' for x in k):
        return False
    if not r.get('key_checked'):  # only keys compared with the official source (rounds from _add/ wait for review)
        return False
    if r.get('key_status_local') and re.search(r'provis|prelim|참고', str(r.get('key_status_local')), re.I):
        return False
    return True


def short_sec(n):
    n = (n or '').split(',')[0]
    return re.sub(r'\s+e suas Tecnologias$', '', n).strip()


def split_label(lbl):
    lbl = lbl or ''
    if ' · ' in lbl:
        a, b = lbl.split(' · ', 1)
        return a.strip(), b.strip()
    return '', lbl.strip()


def fmt_date(d):
    try:
        y, m, dd = d.split('-')
        return '%s/%s/%s' % (dd, m, y)
    except Exception:
        return ''


def rehost_file(root, cc, slug, url):
    if not url:
        return None
    name = url.rstrip('/').split('/')[-1]
    rel = '/provas-pdf/%s/%s/%s' % (cc, slug, name)
    if os.path.exists(os.path.join(root, rel.lstrip('/'))):
        return rel
    return None


# ------------------------------------------------------------------ model
def build(root, D, ctx, pages, tpl, footer):
    cc = D['cc']
    ready = (read_json(os.path.join(BUILD, 'exams', 'ready.json')) or {}).get(cc, {})
    exams = load_exams(cc)
    this_year = datetime.date.today().year
    years = list(range(this_year, this_year - YEARS, -1))
    model = []
    for e in exams:
        slug = e['slug']
        status = ready.get(slug)
        e['_status'] = status
        e['_pages'] = []
        if not status:
            model.append(e)
            continue
        rounds = [r for r in e.get('rounds', []) if publishable(r) and r.get('year') in years]
        groups = {}
        for r in rounds:
            part, cad = split_label(r.get('label_local'))
            groups.setdefault((r['year'], part), []).append((cad, r))
        for (y, part), lst in sorted(groups.items(), key=lambda x: (-x[0][0], x[0][1])):
            pid = '%d-%s' % (y, R.slugify(part)) if part else str(y)
            e['_pages'].append({'year': y, 'part': part, 'pid': pid, 'rounds': lst,
                                'url': '/%s/provas/%s/%s.html' % (cc, slug, pid),
                                'data': '/%s/provas/%s/data/%s.json' % (cc, slug, pid)})
        model.append(e)
    published = [e for e in model if e['_pages']]
    n_rounds = sum(len(p['rounds']) for e in published for p in e['_pages'])
    urls = []
    exam_cat = next((c['id'] for c in D['categories'] if c.get('exam')), 'exam')
    for e in published:
        lu = '/%s/provas/%s/' % (cc, e['slug'])
        urls.append(lu)
        y0, y1 = pub_years(e, years)
        nq = sum(qrange(r)[1] - qrange(r)[0] + 1 for _, r in e['_pages'][0]['rounds'][:1]) if e['_pages'] else 0
        pages[lu] = {'url': lu, 'title': one_year(X(D, 'list_title', exam=e['exam'], y0=y0, y1=y1), y0, y1), 'desc': X(D, 'list_desc', exam=e['exam'], org=e.get('org', '')),
                     'h1': e['exam'], 'h1_html': esc(e['exam']), 'hp': X(D, 'list_desc', exam=e['exam'], org=e.get('org', '')),
                     'faqs': [q.replace('{org}', e.get('org', '')) for q, a in D['exam']['faq']][:2], 'noindex': False, 'stub': False,
                     'labels': [], 'file': None, 'cat': exam_cat, 'example': False,
                     'label': '%s — %s' % (e['exam'], one_year(R.strip_tags(X(D, 'list_h1', exam='', y0=y0, y1=y1)).strip(), y0, y1)),
                     'lastmod': datetime.date.today().isoformat(), 'exam_page': True, 'generated': True, 'rank': 50}
        for pg in e['_pages']:
            urls.append(pg['url'])
            lab = '%s %d%s' % (e['exam'], pg['year'], (' · ' + pg['part']) if pg['part'] else '')
            pages[pg['url']] = {'url': pg['url'], 'title': lab, 'desc': '', 'h1': lab, 'h1_html': esc(lab), 'hp': '', 'faqs': [], 'noindex': False,
                                'stub': False, 'labels': [], 'file': None, 'cat': exam_cat, 'example': True, 'label': lab,
                                'lastmod': '', 'exam_page': True, 'generated': True, 'rank': 20000, 'round': True, 'hide': True}
    # card images from the image agent: keys "exam:<cc>/<slug>[-<part>]"
    ci = D.get('card_images', {})
    for e in published:
        lu = '/%s/provas/%s/' % (cc, e['slug'])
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
                dates.append(('%s %d%s' % (e['exam'], pg['year'], (' · ' + pg['part']) if pg['part'] else ''), pg['url'], fmt_date(ds[0])))
    if published:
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
            sol.append('<a href="%s">%s %d%s<em>▶</em></a>' % (pg['url'], esc(e['exam']), pg['year'], (' · ' + esc(pg['part'])) if pg['part'] else ''))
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


def hm(m):
    if not m:
        return ''
    return '%dh%02d' % (m // 60, m % 60) if m >= 60 else '%d min' % m


def resolver_url(D, pg, ri, si=None):
    u = '/%s/provas/resolver.html?f=%s&r=%d' % (D['cc'], pg['data'], ri)
    if si is not None:
        u += '&s=%d' % si
    return u


def essay_url(D, pg, ri):
    return '/%s/provas/redacao.html?f=%s&r=%d' % (D['cc'], pg['data'], ri)


def page_data(root, D, e, pg):
    out = {'exam': e['exam'], 'slug': e['slug'], 'org': e.get('org', ''), 'year': pg['year'], 'part': pg['part'],
           'options': (e.get('format') or {}).get('options', 'ABCDE'), 'page': pg['url'], 'list': '/%s/provas/%s/' % (D['cc'], e['slug']),
           'scoring': (e.get('format') or {}).get('scoring', 'count'), 'rounds': [],
           'years': [[p['year'], p['url']] for p in e['_pages'] if p['part'] == pg['part']]}
    for cad, r in pg['rounds']:
        files = []
        for f in r.get('files') or []:
            loc = rehost_file(root, D['cc'], e['slug'], f.get('url')) if e['_status'] == 'rehost' else None
            files.append({'kind': f.get('kind'), 'url': f.get('url'), 'local': loc, 'label': f.get('label_local') or ''})
        out['rounds'].append({'label': cad or r.get('label_local', ''), 'date': r.get('date'), 'min': r.get('duration_min'),
                              'sections': r.get('sections') or [{'name_local': '', 'from': qrange(r)[0], 'to': qrange(r)[1]}],
                              'key': norm_key(r), 'variants': variants(r), 'files': files, 'essay': r.get('essay_parts') or []})
    return out


def write_pages(root, D, ctx, pages, tpl, footer, info):
    E = D['exam']
    cc = D['cc']
    side = R.sidebar(D, ctx, info['exam_cat'], exam=True)
    for e in info['published']:
        for pg in e['_pages']:
            data = page_data(root, D, e, pg)
            write(root, pg['data'], json.dumps(data, ensure_ascii=False, separators=(',', ':')))
            write(root, pg['url'], round_page(D, e, pg, data, info, tpl, footer, side))
        write(root, '/%s/provas/%s/' % (cc, e['slug']), list_page(D, e, info, tpl, footer, side))
    write(root, R.cat_url(D, info['exam_cat']), exam_home(D, ctx, pages, info, tpl, footer, side))
    write(root, '/%s/provas/resolver.html' % cc, solve_window(D, tpl, footer, 'resolver'))
    write(root, '/%s/provas/redacao.html' % cc, solve_window(D, tpl, footer, 'redacao'))


def crumbs(D, items):
    return '<nav class="rd-bc">%s</nav>' % ' › '.join(('<a href="%s">%s</a>' % (esc(u), esc(n))) if u else '<span>%s</span>' % esc(n) for n, u in items)


def round_page(D, e, pg, data, info, tpl, footer, side):
    E = D['exam']
    cc = D['cc']
    ex, y, part, org = e['exam'], pg['year'], pg['part'], e.get('org', '')
    cads = [c for c, _ in pg['rounds']]
    colors = [re.sub(r'^Caderno\s+\d+\s*', '', c).strip().lower() for c in cads]
    colors_txt = ', '.join(x for x in colors if x)
    first = pg['rounds'][0][1]
    secs = data['rounds'][0]['sections']
    sec_txt = ' e '.join(short_sec(s['name_local']).replace(' e suas Tecnologias', '') for s in secs if s.get('name_local'))
    pl = (' ' + part) if part else ''
    cl = [x for x in colors if x]
    if len(cl) > 1:
        title = '%s %d%s: corrigir pelo caderno %s ou %s' % (ex, y, pl, ', '.join(cl[:-1]), cl[-1])
    elif cl:
        title = '%s %d%s caderno %s: corrigir com gabarito oficial' % (ex, y, pl, cl[0])
    else:
        title = '%s %d%s%s: corrigir com gabarito oficial' % (ex, y, pl, (' (' + sec_txt + ')') if sec_txt else '')
    desc = '%s %d%s — %s. Gabarito oficial do %s%s; marque no cartão-resposta online e veja os acertos por área na hora.' % (
        ex, y, pl, sec_txt or ('%d questões' % (qrange(first)[1] - qrange(first)[0] + 1)), org,
        (' para os cadernos ' + colors_txt) if colors_txt else '')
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
        for f in rd['files']:
            href = f['local'] or f['url']
            if f['kind'] == 'prova':
                btn = ''.join('<a class="gomr" href="%s" target="_blank" rel="noopener">▶ %s</a>' % (resolver_url(D, pg, ri, si), esc(short_sec(s['name_local']) or E['resolve'])) for si, s in enumerate(rd['sections']))
                if rd['essay']:
                    btn += '<a class="gomr es" href="%s" target="_blank" rel="noopener">%s</a>' % (essay_url(D, pg, ri), esc(E['write']))
                files.append('<div class="gf"><div class="gfl"><span class="pdf">PDF</span><a class="nm" href="%s" target="_blank" rel="noopener">%s — %s</a>%s</div><p>%s</p></div>' % (
                    esc(href), esc(E['file_prova']), esc(f['label'] or cad), btn, esc(E['official'])))
            elif f['kind'] == 'gabarito':
                files.append('<div class="gf"><div class="gfl"><span class="pdf">PDF</span><a class="nm" href="%s" target="_blank" rel="noopener">%s — %s</a></div><p>%s</p></div>' % (
                    esc(href), esc(E['file_gab']), esc(cad), esc(E['official'])))
        whole = ''
        if k and len(rd['sections']) > 1:
            whole = '<a class="gfull" href="%s" target="_blank" rel="noopener">%s</a>' % (
                resolver_url(D, pg, ri), esc(X(D, 'whole', part=part or cad, n=nq, t=(' · ' + hm(dur)) if dur else '')))
        grid = ''
        if k:
            stabs = ''.join('<button type="button" class="st%s" data-s="%d">%s</button>' % (' on' if si == 0 else '', si, esc(short_sec(s['name_local']))) for si, s in enumerate(rd['sections']))
            cells = []
            for si, s in enumerate(rd['sections']):
                for q in range(s['from'], s['to'] + 1):
                    v = k[q - qrange(r)[0]]
                    lab = E['annulled'] if v == '*' else (E['open_item'] if v == '-' else v.replace('|', '/'))
                    cells.append('<button type="button" class="gc2" data-s="%d" data-q="%d"%s><b>%d</b><span>%s %s</span></button>' % (
                        si, q, '' if si == 0 else ' hidden', q, esc(E['gab']), esc(lab)))
            grid = ('<details class="gb gmap" data-ex="%s" data-y="%d"%s><summary class="bh"><h3>%s — %s</h3><span>%s</span></summary><div class="stabs">%s</div>'
                    '<div class="ggrid">%s</div><p class="ginfo">%s</p></details>') % (esc(ex), y, ' open' if ri == 0 else '', esc(E['map_h']), esc(cad), esc(E['map_hint']), stabs, ''.join(cells), esc(E['map_info']))
        ann_txt = (' · %s: %s' % (E['annulled'], ', '.join(ann))) if ann else ''
        vt = ''
        if rd['variants']:
            vt = ' · ' + ', '.join('%d–%d: %s' % (v['from'], v['to'], E['lang_opts'].get(v['name'], v['name'])) for v in rd['variants'])
        blocks.append('<section class="gt rd-cad" id="%s"><h2>%s%s %s: gabarito e correção</h2><p class="subs">%s <span>· %d %s%s%s</span></p>'
                      '<div class="gb gfiles">%s</div>%s%s</section>' % (
                          aid, esc(ex), (' %d%s' % (y, pl)), esc(cad[:1].lower() + cad[1:] if cad.lower().startswith('caderno') else cad),
                          ' · '.join('%s (%d–%d)' % (esc(short_sec(s['name_local'])), s['from'], s['to']) for s in rd['sections']),
                          nq, 'questões', esc(ann_txt), esc(vt), ''.join(files), whole, grid))
        if cad:
            faq_extra.append(('Como corrigir o %s %d%s pelo %s?' % (ex, y, pl, cad.lower() if cad.lower().startswith('caderno') else 'caderno ' + cad),
                              'Abra a seção “%s” nesta página e toque em ▶ ao lado da área. O cartão-resposta já vem com o gabarito oficial desse caderno%s.' % (
                                  cad, (' e as questões anuladas (%s) contam como acerto' % ', '.join(ann)) if ann else '')))
    facts = []
    if date:
        facts.append(X(D, 'applied', d=fmt_date(date)))
    facts.append('%d questões' % nq)
    if dur:
        facts.append(hm(dur))
    opts = data['options']
    facts.append('%d alternativas (%s–%s)' % (len(opts), opts[0], opts[-1]))
    faq = [(q.replace('{org}', org), a.replace('{org}', org)) for q, a in E['faq']]
    faq = faq_extra[:2] + faq
    faq.append(('Quantos acertos preciso no %s %d para uma boa nota?' % (ex, y),
                'Não existe um número fixo: %s Use a calculadora de nota estimada depois de corrigir os seus acertos.' % E['tri']) if (e.get('format') or {}).get('scoring') == 'scaled_table' else
               ('Como é a pontuação do %s?' % ex, (e.get('format') or {}).get('notes_local') or ''))
    faq = [x for x in faq if x[1]]
    other = ''.join('<a class="%s" href="%s">%s %d</a>' % ('on' if p['year'] == y else '', p['url'], esc(ex), p['year'])
                    for p in e['_pages'] if p['part'] == part)
    see = ''.join('<li><a href="%s"><b>%s</b><span>%s</span></a></li>' % (esc(u), esc(n), esc(s)) for n, u, s in
                  [(n, u, '') for n, u in E['links']] + [(ex + ' — ' + E['tab_all'], '/%s/provas/%s/' % (cc, e['slug']), '')])
    vote = '<div class="vt" data-vote="%s"><p>%s <span>· %s</span></p><div class="vs">%s</div></div>' % (
        esc(pg['url']), esc(E['vote_h']), esc(E['vote_note']), ''.join('<button type="button" class="vv" data-v="%d"><b>%s</b></button>' % (i, esc(v)) for i, v in enumerate(E['votes'])))
    howfacts = '%s %d%s: %s. %s' % (ex, y, pl, ', '.join(facts), (e.get('format') or {}).get('notes_local') or '')
    secs_desc = '; '.join('%s: questões %d a %d' % (s['name_local'], s['from'], s['to']) for s in secs)
    main = (crumbs(D, [(T(D, 'home'), '/%s/' % cc), (D['catmap'][info['exam_cat']]['name'], R.cat_url(D, info['exam_cat'])), (ex, '/%s/provas/%s/' % (cc, e['slug'])), (('%d%s' % (y, pl)), None)])
            + '<div class="rd-ph"><img src="%s" alt="" width="58" height="58"><h1>%s</h1>%s</div>' % (R.icon(info['exam_cat'], D), X(D, 'round_h1', exam=esc(ex), year='%d%s' % (y, esc(pl))),
                ('<img class="rd-phimg" src="%s" alt="" width="240" height="135">' % esc(D['card_images'][pg['url']])) if pg['url'] in D['card_images'] else '')
            + '<p class="rd-lead2">%s</p>' % esc(X(D, 'round_lead', exam=ex, year='%d%s' % (y, pl), org=org))
            + '<div class="rd-xtools">%s</div>' % save_btn(D, pg['url'], '%s %d%s' % (ex, y, pl))
            + tabs
            + ('<nav class="rd-cadnav">%s</nav>' % ''.join('<a href="#%s">%s</a>' % (R.slugify(c) or 'r%d' % i, esc(c)) for i, c in enumerate(cads)) if len(cads) > 1 else '')
            + '<p class="rd-mut">%s</p>' % esc(E['pick_part'])
            + ''.join(blocks)
            + vote
            + '<section class="cardx"><h2>%s</h2><p>%s</p><p>%s</p><h2>%s</h2><p>%s</p>%s</section>' % (
                esc(X(D, 'how_h', exam=ex, year='%d%s' % (y, pl))), esc(howfacts), esc(secs_desc), esc(E['how_resolver_h']), esc(E['how_resolver']),
                ('<h2>%s</h2><p>%s</p>' % (esc(E['tri_h']), esc(E['tri']))) if (e.get('format') or {}).get('scoring') == 'scaled_table' else '')
            + '<section class="cardx faq2"><h2>%s</h2>%s</section>' % (esc(T(D, 'faq_h1')), ''.join('<details%s><summary>%s</summary><p>%s</p></details>' % (' open' if i == 0 else '', esc(q), esc(a)) for i, (q, a) in enumerate(faq)))
            + '<section class="cardx"><h2>%s</h2><div class="rd-yrs">%s</div></section>' % (esc(X(D, 'other_years', exam=ex)), other)
            + '<section class="cardx"><h2>%s</h2><ul class="rel2">%s</ul></section>' % (esc(E['see_also']), see)
            + '<p class="rd-src">%s</p>' % esc(X(D, 'src', org=org, lic=(e.get('license') or {}).get('text', '')))
            + R.share_block(D, lead=False))
    ld = [R.crumb_ld([(T(D, 'home'), '/%s/' % cc), (D['catmap'][info['exam_cat']]['name'], R.cat_url(D, info['exam_cat'])), (ex, '/%s/provas/%s/' % (cc, e['slug'])), ('%d%s' % (y, pl), pg['url'])]),
          ld_faq(faq),
          {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': title, 'description': desc, 'url': R.SITE + pg['url'], 'inLanguage': D['lang'],
           'learningResourceType': 'Practice exam', 'educationalUse': 'assessment', 'isAccessibleForFree': True,
           'provider': {'@type': 'Organization', 'name': D['site_name'], 'url': R.SITE + '/'},
           'about': {'@type': 'Thing', 'name': ex}, 'datePublished': date or None}]
    ld[2] = {k: v for k, v in ld[2].items() if v is not None}
    head = R.new_head(D, tpl, title, desc, pg['url'], ld, manifest=R.manifest_path(D, info['exam_cat']))
    return R.page(D, head, main, side, info['exam_cat'], footer)


def list_page(D, e, info, tpl, footer, side):
    E = D['exam']
    cc = D['cc']
    ex, org = e['exam'], e.get('org', '')
    years = info['years']
    y0, y1 = pub_years(e, years)
    url = '/%s/provas/%s/' % (cc, e['slug'])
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
    for y in years:
        ps = [p for p in e['_pages'] if p['year'] == y]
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
    nq_total = sum(qrange(r)[1] - qrange(r)[0] + 1 for p in e['_pages'] if p['year'] == e['_pages'][0]['year'] for _, r in p['rounds'][:1])
    chips = [X(D, 'chips_org', org=org), X(D, 'chips_q', n=nq_total), X(D, 'chips_opt', n=len((e.get('format') or {}).get('options', 'ABCDE')))]
    if len(parts) > 1:
        chips.append(X(D, 'chips_days', n=len(parts)))
    if has_essay:
        chips.append(E['chips_essay'])
    notes = (e.get('format') or {}).get('notes_local') or ''
    faq = [('Quais anos do %s estão disponíveis?' % ex, 'Os anos com prova e gabarito oficiais conferidos têm o botão ▶. Os outros aparecem como “%s” até conferirmos o gabarito oficial.' % E['prep'])]
    faq += [(q.replace('{org}', org), a.replace('{org}', org)) for q, a in E['faq'][:2]]
    title = one_year(X(D, 'list_title', exam=ex, y0=y0, y1=y1), y0, y1)
    desc = X(D, 'list_desc', exam=ex, org=org)
    main = (crumbs(D, [(T(D, 'home'), '/%s/' % cc), (D['catmap'][info['exam_cat']]['name'], R.cat_url(D, info['exam_cat'])), (ex, None)])
            + '<div class="rd-ph"><img src="%s" alt="" width="58" height="58"><h1>%s</h1>%s</div>' % (R.icon(info['exam_cat'], D), one_year(X(D, 'list_h1', exam=esc(ex), y0=y0, y1=y1), y0, y1),
                ('<img class="rd-phimg" src="%s" alt="" width="240" height="135">' % esc(e['_img'])) if e.get('_img') else '')
            + '<div class="chips2">%s</div>' % ''.join('<span>%s</span>' % esc(c) for c in chips)
            + '<div class="rd-xtools">%s</div>' % save_btn(D, url, ex)
            + '<section class="xs rd-ylist"><div class="xtabs">%s</div><table class="ytab"><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></section>' % (
                ''.join(tabs), esc(E['year_col']), esc(E['files_col']), ''.join(rows))
            + '<section class="xs"><h2>Sobre o %s</h2><p class="rd-p">%s %s</p></section>' % (esc(ex), esc(desc), esc(notes))
            + '<section class="xs faq2"><h2>%s</h2>%s</section>' % (esc(T(D, 'faq_h1')), ''.join('<details%s><summary>%s</summary><p>%s</p></details>' % (' open' if i == 0 else '', esc(q), esc(a)) for i, (q, a) in enumerate(faq)))
            + '<section class="xs"><h2>%s</h2><div class="rd-xsaved" data-empty="%s"><p class="rd-mut">%s</p></div></section>' % (esc(E['saved_h']), esc(E['saved_empty']), esc(E['saved_empty']))
            + R.share_block(D, lead=False))
    ld = [R.crumb_ld([(T(D, 'home'), '/%s/' % cc), (D['catmap'][info['exam_cat']]['name'], R.cat_url(D, info['exam_cat'])), (ex, url)]), ld_faq(faq)]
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
                    links.append(('<a href="/%s/provas/%s/">%s</a>' % (cc, e['slug'], esc(e['exam']))) if e['_pages'] else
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
        ban = '<div class="xban"><img src="%s" alt="" width="64" height="64" style="object-fit:cover"><div><h3>%s</h3><p>%s</p></div><a href="%s">%s</a></div>' % (
            e.get('_img') or R.icon(c['id'], D), esc(X(D, 'ban_new', exam=e['exam'], year=y)), esc(X(D, 'ban_sub', n=ncad)), p['url'], esc(D['s']['pick_btn']))
    items = []
    for y, e, p in newest:
        g = E['groups'].get(e.get('group'), E['tabs'][0])
        secn = ' · '.join(short_sec(s['name_local']) for s in (p['rounds'][0][1].get('sections') or []))
        subj = ' '.join(s['name_local'] for _, r in p['rounds'][:1] for s in (r.get('sections') or [])) + (' essay' if any(r.get('essay_parts') for _, r in p['rounds']) else '')
        items.append('<div class="xli" data-g="%s" data-y="%d" data-sub="%s" data-n="%s"><span class="yb">%d</span><span class="tx"><b>%s %d%s</b><span>%s · %d cadernos</span></span><a class="go" href="%s">%s</a></div>' % (
            esc(g), y, esc(subj), esc(('%s %d %s %s' % (e['exam'], y, p['part'], secn)).lower()), y, esc(e['exam']), y, (' · ' + esc(p['part'])) if p['part'] else '',
            esc(secn), len(p['rounds']), p['url'], esc(E['resolve'])))
    for e in info['model']:
        if not e['_pages']:
            g = E['groups'].get(e.get('group'), E['tabs'][0])
            items.append('<div class="xli" data-g="%s" data-n="%s"><span class="yb off">—</span><span class="tx"><b>%s</b><span>%s</span></span><span class="go off">%s</span></div>' % (
                esc(g), esc(e['exam'].lower()), esc(e['exam']), esc(e.get('org', '')), esc(E['prep'])))
    tabs = ''.join('<button type="button"%s data-g="%s">%s</button>' % (' class="on"' if i == 0 else '', esc(t) if i < 3 else '*', esc(t)) for i, t in enumerate(E['tabs'][:4]))
    latest = ''.join('<a href="%s"><b>%s %d%s</b><span>%s</span><em>%s</em></a>' % (p['url'], esc(e['exam']), y, (' · ' + esc(p['part'])) if p['part'] else '',
                                                                                 esc(' · '.join(short_sec(s['name_local']) for s in (p['rounds'][0][1].get('sections') or []))),
                                                                                 esc(E['resolve'])) for y, e, p in newest[:4])
    calcs = [q for q in ctx['by_cat'].get(c['id'], []) if not q.get('generated')]
    calc_html = ''
    if calcs:
        calc_html = '<section class="xs"><h2>%s</h2><div class="rd-list">%s</div></section>' % (esc(T(D, 'tab_calc')), ''.join(R.card(D, q) for q in sorted(calcs, key=lambda x: x['rank'])))
    main = (crumbs(D, [(T(D, 'home'), '/%s/' % cc), (c['name'], None)])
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
    title = '%s: provas anteriores com gabarito para corrigir | %s' % (c['name'], D['site_name'])
    ld = [R.crumb_ld([(T(D, 'home'), '/%s/' % cc), (c['name'], url)]),
          {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': c['name'], 'url': R.SITE + url, 'inLanguage': D['lang'], 'description': E['home_lead']}]
    head = R.new_head(D, tpl, title, E['home_lead'], url, ld, manifest=R.manifest_path(D, c['id']))
    return R.page(D, head, main, side, c['id'], footer)


def solve_window(D, tpl, footer, kind):
    E = D['exam']
    cc = D['cc']
    cfg = {k: E[k] for k in E if k.startswith('r_') or k.startswith('e_') or k in ('lang_opts', 'annulled', 'open_item', 'gab', 'votes', 'vote_h', 'vote_note', 'prep')}
    cfg['home'] = '/%s/' % cc
    cfg['sisu'] = E['links'][0][1] if E.get('links') else ''
    url = '/%s/provas/%s.html' % (cc, kind)
    title = ('%s — %s' % (E['r_card'], D['site_name'])) if kind == 'resolver' else ('%s — %s' % (E['e_sheet'], D['site_name']))
    head = R.new_head(D, tpl, title, E['home_lead'], url, [], noindex=True)
    head = head.replace('</head>', '<link rel="stylesheet" href="/assets/rd/rd-exam.css?v=%s"><script src="/assets/rd/rd-exam.js?v=%s" defer></script></head>' % (R.ASSET_V, R.ASSET_V))
    main = '<div id="rdx" class="rdx-%s" data-kind="%s"><noscript>JavaScript</noscript></div><script type="application/json" id="rdx-cfg">%s</script>' % (
        kind, kind, json.dumps(cfg, ensure_ascii=False).replace('</', '<\\/'))
    return ('%s\n<body class="rd rd-solve" data-rd-cc="%s">\n%s\n%s\n%s\n</body>\n</html>\n' % (head, cc, R.header(D, next((c['id'] for c in D['categories'] if c.get('exam')), None)), main, footer))


if __name__ == '__main__':
    root = sys.argv[1] if len(sys.argv) > 1 else '_site'
    print('gen_exams: run through build/redesign/patch_redesign.py (needs the page index and sidebar).')
