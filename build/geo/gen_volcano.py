# 화산 지도 9쪽 (us·zh·jp·tr·ph·ca·nz·in·en) — 스미스소니언 GVP 홀로세 화산 목록(_site/geo/volcanoes.json, data-volcano 브랜치)
# 평면 지도 + 「3D 보기」(지진 지도와 같은 지구본 묶음, 누를 때만) + 서버에서 그린 나라별 화산 표(검색·웹지엘 없는 브라우저용)
# 사용: python3 build/geo/gen_volcano.py _site     (자료 파일이 없으면 아무 쪽도 만들지 않고 끝냄)
import hashlib, json, os, re, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
import pagekit
from pagekit import B, E, build_page, faq_ld, app_ld, register


def _tpl_for(site, cc):
    """pagekit.tpl_for 와 같되, 다른 생성기가 만든 쪽(오로라·지진 등 <meta name="hl-new">)은 틀로 쓰지 않는다
    — 영어 공용 폴더에서 오로라 쪽이 틀이 되어 aurora.js·두 번째 leaflet 이 딸려 오던 것 (2026-12-25)"""
    d = os.path.join(site, cc)
    if not os.path.isdir(d):
        return None, None
    first = (None, None)
    for f in sorted(os.listdir(d)):
        if f.endswith('.html') and f != 'index.html':
            h = open(os.path.join(d, f), encoding='utf-8').read()
            if '<header class="hero">' in h and '<footer>' in h and 'name="hl-new"' not in h:
                if pagekit.html_lang(h).split('-')[0].lower() == CUR_LANG[0]:
                    return f, h  # 쪽 언어와 같은 틀(튀르키예: 영어 틀이면 꼬리말이 영어로 남음)
                if first[0] is None:
                    first = (f, h)
    return first


CUR_LANG = ['en']


pagekit.tpl_for = _tpl_for
from enrich_lib import TOP_CSS
import volcano_lang as VL
import volcano_pages as VP

SITE = sys.argv[1] if len(sys.argv) > 1 else '_site'
DP = os.path.join(SITE, 'geo', 'volcanoes.json')
if not os.path.exists(DP):
    print('volcano: no data file', DP, '— no pages made')
    sys.exit(0)
RAW = open(DP, 'rb').read()
try:
    J = json.loads(RAW)
    assert len(J['v']) >= 1000  # gen_quake·gen_aurora 링크 조건과 같음
except Exception as e:
    print('volcano: bad data file', DP, repr(e)[:120], '— no pages made')
    sys.exit(0)
META = J['meta']
DATA_URL = '/geo/volcanoes.json?v=' + hashlib.sha256(RAW).hexdigest()[:10]
Q3D = os.path.join(REPO, 'overlay', 'assets', 'quake3d', 'quake3d.js')
Q3D_URL = '/assets/quake3d/quake3d.js?v=' + hashlib.sha256(open(Q3D, 'rb').read()).hexdigest()[:10]
VJS = os.path.join(REPO, 'overlay', 'assets', 'volcano.js')
VJS_URL = '/assets/volcano.js?v=' + hashlib.sha256(open(VJS, 'rb').read()).hexdigest()[:10]
CITE = ('Global Volcanism Program, {year}. [Database] Volcanoes of the World (v. {ver}; {date}). '
        'Distributed by Smithsonian Institution, compiled by {compiler}{dot} {doi}').format(dot='' if META.get('compiler', '').endswith('.') else '.', **META)

# cc: 언어, 숫자 형식(loc), 쪽 이름, 지진 쪽, 지도 가운데·줌, 이 쪽 나라(GVP 나라 이름에 들어 있으면 그 나라 화산), 피트 함께 보이기
CC = {
 'us': dict(lang='en', loc='en-US', slug='volcano-map.html', quake='earthquake-map.html', center=[45, -140], zoom=3, home=['United States'], ft=True),
 'ca': dict(lang='en', loc='en-CA', slug='volcano-map.html', quake='earthquake-map.html', center=[55, -127], zoom=4, home=['Canada']),
 'ph': dict(lang='en', loc='en-PH', slug='volcano-map.html', quake='earthquake-map.html', center=[12, 122], zoom=5, home=['Philippines']),
 'nz': dict(lang='en', loc='en-NZ', slug='volcano-map.html', quake='earthquake-map.html', center=[-38, 176], zoom=5, home=['New Zealand']),
 'in': dict(lang='en', loc='en-IN', slug='volcano-map.html', quake='earthquake-map.html', center=[13, 92], zoom=4, home=['India']),
 'en': dict(lang='en', loc='en', slug='volcano-map.html', quake='earthquake-map.html', center=[20, 0], zoom=2, home=None),
 'jp': dict(lang='ja', loc='ja-JP', slug='kazan-map.html', quake='jishin-map.html', center=[37, 138], zoom=4, home=['Japan']),
 'zh': dict(lang='zh', loc='zh-CN', slug='huoshan-ditu.html', quake='dizhen-ditu.html', center=[36, 112], zoom=3, home=['China', 'Taiwan']),
 'tr': dict(lang='tr', loc='tr-TR', slug='volkan-haritasi.html', quake='deprem-haritasi.html', center=[39, 37], zoom=5, home=['Turkey', 'Türkiye']),
}
# 지구본(오로라) 쪽 — 화산 지도로 가는 링크를 붙일 곳 (gen_aurora.py 가 이 표를 읽음)
AURORA = {'us', 'ca', 'nz', 'en'}

MISSING = set()


def cname(c, lang):
    s = VL.country(c, lang)
    if s is None:
        MISSING.add((lang, c))
        return c
    return s


def in_home(c, home):
    if home is None:
        return True
    parts = [c] + ([c.split(' - ')[0]] if ' - ' in c else []) + (c.split('-') if ' - ' not in c else [])
    return any(p.strip() in home for p in parts)


def fmt_int(x, lang):
    s = f'{int(round(x)):,}'
    return s.replace(',', '.') if lang == 'tr' else s


def rows(cfg):
    lang = cfg['lang']
    out = []
    for vn, name, ci, ti, lat, lon, el, ly in J['v']:
        c = J['c'][ci]
        ty, g = VL.type_of(J['t'][ti], lang)
        out.append(dict(vn=vn, n=name, c=c, cl=cname(c, lang), ty=ty, g=g, key=J['t'][ti], lat=lat, lon=lon, el=el, ly=ly))
    return out


def el_txt(el, cfg):
    lang, ui = cfg['lang'], VL.UI[cfg['lang']]
    if el is None:
        return ui['elUnknown']
    s = ui['m'].replace('{m}', fmt_int(el, lang))
    if cfg.get('ft'):
        s += ' (' + ui['ft'].replace('{f}', fmt_int(el * 3.28084, lang)) + ')'
    return s


def ly_txt(y, lang):
    ui = VL.UI[lang]
    if y is None:
        return ui['unknown']
    return (ui['bce'] if y < 0 else ui['ce'] if y >= 1000 else ui['ceSmall']).replace('{y}', str(abs(y)))


def stats(cfg, R):
    lang = cfg['lang']
    mine = [r for r in R if in_home(r['c'], cfg['home'])]
    tall = sorted([r for r in mine if r['el'] is not None], key=lambda r: -r['el'])
    recent = sorted([r for r in mine if r['ly'] is not None], key=lambda r: -r['ly'])
    tcount = {}
    for r in mine:
        tcount[r['ty']] = tcount.get(r['ty'], 0) + 1
    S = dict(n=len(mine), nw=len(R), n1900=sum(1 for r in mine if r['ly'] is not None and r['ly'] >= 1900),
             n2000=sum(1 for r in mine if r['ly'] is not None and r['ly'] >= 2000),
             nsub=sum(1 for r in mine if r['g'] == 4), types=sorted(tcount.items(), key=lambda x: -x[1]),
             tall=tall, recent=recent, mine=mine, ver=META['ver'], date=META['date'], fetched=META['fetched'],
             E=lambda x: el_txt(x, cfg), Y=lambda y: ly_txt(y, lang), N=lambda x: fmt_int(x, lang), lang=lang)
    # 나라별 개수 (국경 화산은 양쪽 나라에 셈) — 영어 공용 쪽 표, 다른 쪽 글에도 씀
    per = {}
    for r in R:
        c = r['c']
        parts = [c.split(' - ')[0]] if ' - ' in c else c.split('-')
        for p in parts:
            p = p.strip()
            d = per.setdefault(p, [0, None])
            d[0] += 1
            if r['el'] is not None and (d[1] is None or r['el'] > d[1]['el']):
                d[1] = r
    S['per'] = sorted(per.items(), key=lambda x: -x[1][0])
    S['rank'] = {p: i + 1 for i, (p, _) in enumerate(S['per'])}
    return S


CSS = ('<style id="vo-css">#vo-map{height:440px;border-radius:14px;border:1px solid #E3E7EE;margin:10px 0;z-index:0;position:relative}'
       '.qk-tools{display:flex;flex-wrap:wrap;gap:6px;align-items:center}.qk-tools button{font:inherit;font-size:13.5px;padding:8px 11px;border-radius:10px;border:1px solid #CBD3DF;background:#fff;cursor:pointer}'
       '.qk-tools button[aria-pressed=true]{background:#E7F0FF;border-color:#1971C2;color:#12305C;font-weight:700}.qk-tools .vo-lb{font-size:13px;color:#5B6B82;margin-right:2px}'
       '.qk-note{font-size:13px;color:#5B6B82;line-height:1.55;margin:6px 0}.qk-leg{display:flex;gap:6px 12px;flex-wrap:wrap;font-size:12.5px;color:#5B6B82}.qk-leg i{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:4px;vertical-align:-1px}'
       '.vo-top{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 2px}.vo-top button{font:inherit;font-size:13px;padding:6px 10px;border-radius:999px;border:1px solid #CBD3DF;background:#fff;cursor:pointer;max-width:100%;text-align:left}'
       '.vo-top button small{color:#5B6B82;font-size:12px;margin-left:4px}.vo-pop{font-size:13px;line-height:1.5;max-width:240px}.vo-pop b{font-size:15px}'
       '.qk-tbl{width:100%;border-collapse:collapse;font-size:13.5px}.qk-tbl th,.qk-tbl td{padding:7px 5px;border-bottom:1px solid #E3E7EE;text-align:left;vertical-align:top}'
       '.qk-tbl td:first-child{overflow-wrap:anywhere}.qk-tbl td.n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}.qk-tbl th.n{text-align:right}.qk-tbl thead th{font-size:12px;color:#5B6B82}'
       '.vo-cite{font-size:12.5px;color:#5B6B82;line-height:1.55;overflow-wrap:anywhere}'
       # 휴대폰: 표를 줄마다 카드처럼 (이름 한 줄 + 「칸 이름: 값」) — 오른쪽 칸이 잘리던 것
       '@media (max-width:560px){.qk-tbl thead{display:none}.qk-tbl,.qk-tbl tbody,.qk-tbl tr,.qk-tbl td{display:block;width:auto}'
       '.qk-tbl tr{padding:8px 2px;border-bottom:1px solid #E3E7EE}.qk-tbl td,.qk-tbl td.n{border:0;padding:1px 0;text-align:left;white-space:normal}'
       '.qk-tbl td:first-child{font-weight:600;color:#12305C}.qk-tbl td[data-l]{font-size:12.5px;color:#5B6B82}.qk-tbl td[data-l]:before{content:attr(data-l)}}</style>')


def table(head, body_rows, num_cols=(), sep=': '):
    th = ''.join(f'<th{" class=n" if i in num_cols else ""}>{E(h)}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join(f'<td{" class=n" if i in num_cols else ""}{"" if i == 0 else " data-l=" + chr(34) + E(head[i] + sep) + chr(34)}>{E(c)}</td>' for i, c in enumerate(r)) + '</tr>' for r in body_rows)
    return f'<div style="overflow-x:auto"><table class="qk-tbl"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def crumbs(cc, cfg, title, url):
    """BreadcrumbList: 나라 첫 화면 → (새 디자인 나라면) 생활 도구 분야 → 이 쪽"""
    items = []
    try:
        D = json.load(open(os.path.join(REPO, 'build', 'redesign', 'data', cc + '.json'), encoding='utf-8'))
        home = D.get('home') or f'/{cc}/'
        items.append((D['s'].get('home') or D.get('site_name', 'Home'), B + home))
        cat = next((c for c in D['categories'] if c['id'] == 'tools'), None)
        if cat:
            items.append((cat['name'], f'{B}/{cc}/{D.get("cat_dir", "categoria")}/{cat["slug"]}.html'))
    except Exception:
        items.append((VP.PAGES[cc].get('home_name', 'Home'), f'{B}/{cc}/'))
    items.append((title, url))
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList',
            'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(items)]}


TR_MON = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']


def loc_date(d, lang):
    """GVP 판 날짜 '15 Nov 2026' → 쪽 언어 (일·중: 2026年11月15日, 튀르키예: 15 Kasım 2026). 인용 문구 안은 원문 그대로 둠"""
    try:
        t = time.strptime(d, '%d %b %Y')
    except (ValueError, TypeError):
        return d
    if lang in ('ja', 'zh'):
        return f'{t.tm_year}年{t.tm_mon}月{t.tm_mday}日'
    if lang == 'tr':
        return f'{t.tm_mday} {TR_MON[t.tm_mon - 1]} {t.tm_year}'
    return d


def build(cc):
    cfg = CC[cc]
    lang, P = cfg['lang'], VP.PAGES[cc]
    CUR_LANG[0] = lang
    R = rows(cfg)
    S = stats(cfg, R)
    S['cname'] = lambda c: cname(c, lang)
    url = f'{B}/{cc}/{cfg["slug"]}'
    ui = VL.UI[lang]
    groups = VL.GROUPS[lang]
    # 범례·인용 문구·거르기 이름표는 쪽마다 같은 틀 글자라 유사도 검사에서 빼는 'note' 이름을 붙임(build/sim/similarity.py SKIPCLASS)
    # 화면 위쪽: 거르기 단추 · 지도 · 범례 · 가장 높은 화산 단추
    tall = S['tall'][:6]
    tools = (f'<div class="qk-tools" role="group" aria-label="{E(P["filter_lb"])}"><span class="vo-lb lb-note">{E(P["filter_lb"])}</span>'
             f'<button type="button" data-vg="-1" aria-pressed="true">{E(VL.ALL[lang])}</button>'
             + ''.join(f'<button type="button" data-vg="{i}" aria-pressed="false">{E(g)}</button>' for i, g in enumerate(groups)) + '</div>')
    leg = ('<div class="qk-leg leg-note">' + ''.join(f'<span><i style="background:{VL.GROUP_COL[i]}"></i>{E(g)}</span>' for i, g in enumerate(groups))
           + f'<span>· {E(P["dot_note"])}</span></div>')
    topb = (f'<h2 style="margin-top:14px">{E(P["tall_h"])}</h2><div class="vo-top">'
            + ''.join(f'<button type="button" data-vn="{r["vn"]}">{E(r["n"])}<small>{E(S["E"](r["el"]))}</small></button>' for r in tall) + '</div>'
            f'<p class="qk-note">{E(P["tall_note"])} <span id="vo-shown"></span></p>')
    # 서버에서 그린 표 (검색·웹지엘 없는 브라우저)
    th = P['th']
    SEPC = '：' if lang in ('ja', 'zh') else ': '
    own = cname(cfg['home'][0], lang) if cfg['home'] else None
    nm = lambda r: r['n'] + ('' if r['cl'] == own else (f'（{r["cl"]}）' if lang in ('ja', 'zh') else f' ({r["cl"]})'))  # 이 쪽 나라가 아닌(국경·다른 나라 이름) 화산만 나라를 붙임
    t1 = table(th, [(nm(r), r['ty'], S['E'](r['el']), S['Y'](r['ly'])) for r in S['tall'][:P.get('n_tall', 15)]], (2,), SEPC)
    t2 = table(th, [(nm(r), r['ty'], S['E'](r['el']), S['Y'](r['ly'])) for r in S['recent'][:P.get('n_recent', 12)]], (2,), SEPC)
    extra = P['extra'](S, table) if P.get('extra') else ''
    src = P['src'].format(n=S['N'](S['nw']), ver=META['ver'], date=loc_date(META['date'], lang), fetched=META['fetched'])
    cite = (f'<p class="vo-cite cite-note">{E(P["cite_lb"])} <cite lang="en">{E(CITE)}</cite> — '
            f'<a href="https://volcano.si.edu/" target="_blank" rel="noopener">Global Volcanism Program, Smithsonian Institution</a>. {E(P["cc0"])}</p>')
    faq = P['faq'](S)
    toc = P['toc']
    links = P['links']()
    body = (f'<header class="hero"><div class="in"><span class="year">Smithsonian GVP · {E(META["ver"])}</span><h1>{P["h1"]}</h1><p>{E(P["sub"])}</p></div></header>\n<main class="wrap">\n'
            '<!--hl:deep--><div class="hl-by">' + ''.join(f'<span>{E(a)} <b>{E(b)}</b></span>' for a, b in P['by'](S)) + '</div>'
            f'<details class="card hl-toc" open><summary>{E(P["toc_h"])}</summary><ol>' + ''.join(f'<li><a href="#{i}">{E(n)}</a></li>' for i, n in toc) + '</ol></details>\n'
            f'<section class="card">{tools}<div id="vo-map" role="region" aria-label="{E(ui["mapAria"])}"></div>{leg}{topb}</section>\n'
            f'<section class="card" id="{toc[0][0]}"><h2>{E(P["t1_h"])}</h2><p>{E(P["t1_p"](S))}</p>{t1}</section>\n'
            f'<section class="card" id="{toc[1][0]}"><h2>{E(P["t2_h"])}</h2><p>{E(P["t2_p"](S))}</p>{t2}</section>\n'
            + extra +
            '<article class="card help">' + P['art'](S) + f'<h2 id="faq" style="margin-top:22px">{E(P["faq_h"])}</h2>'
            + ''.join(f'<h3>{E(q)}</h3><p>{E(a)}</p>' for q, a in faq) + '</article>\n'
            f'<section class="card"><p class="qk-note">{E(src)}</p>{cite}<p class="qk-note">{links}</p></section>\n</main>')
    # 화면 글자·자료 설정 (지도·3D)
    cn = {}
    for c in J['c']:
        cn[c] = cname(c, lang)
    tyd = {k: VL.type_of(k, lang) for k in J['t']}
    vcfg = {'cc': cc, 'lang': lang, 'loc': cfg['loc'], 'center': cfg['center'], 'zoom': cfg['zoom'], 'ft': bool(cfg.get('ft')),
            'data': DATA_URL, 'q3d': Q3D_URL, 'tex': '/assets/quake3d/', 't': ui, 'cn': cn, 'ty': tyd,
            'groups': [{'name': g, 'col': VL.GROUP_COL[i]} for i, g in enumerate(groups)]}
    title, desc = P['title'], P['desc']
    ds = {'@context': 'https://schema.org', '@type': 'Dataset', 'name': P['ds_name'], 'description': P['ds_desc'](S), 'url': url,
          'inLanguage': cfg['loc'] if lang != 'en' else cfg['loc'],
          'creator': {'@type': 'Organization', 'name': 'Global Volcanism Program, Smithsonian Institution', 'url': 'https://volcano.si.edu/'},
          'license': 'https://creativecommons.org/publicdomain/zero/1.0/', 'isAccessibleForFree': True,
          'isBasedOn': META['doi'], 'citation': CITE, 'version': META['ver'], 'dateModified': META['fetched'],
          'spatialCoverage': P['ds_space'], 'variableMeasured': P['ds_vars'], 'keywords': P['ds_kw']}
    made = build_page(SITE, cc, cfg['slug'], title, desc, body,
                      ld=[app_ld(P['app_name'], url, 'ReferenceApplication', {'dateModified': time.strftime('%Y-%m-%d'), 'inLanguage': cfg['loc']}),
                          ds, faq_ld(faq), crumbs(cc, cfg, P['app_name'], url)],
                      head_extra='<link rel="stylesheet" href="/assets/leaflet/leaflet.css">' + CSS + TOP_CSS,
                      tail_extra=f'<script>window.VOCFG={json.dumps(vcfg, ensure_ascii=False, separators=(",", ":"))};</script>'
                                 f'<script src="/assets/leaflet/leaflet.js"></script><script src="{VJS_URL}" defer></script>',
                      marker='data-hl-volcano')
    if made:
        out = os.path.join(SITE, cc, cfg['slug'])
        h = open(out, encoding='utf-8').read()
        m = re.search(r'<html lang="([^"]+)"', h)
        if m and m.group(1).split('-')[0].lower() != lang:  # 튀르키예: 영어 틀(en-TR) → tr-TR (지진 쪽과 같은 처리)
            h = h.replace(m.group(0), f'<html lang="{lang}-{cc.upper()}"', 1)
            open(out, 'w', encoding='utf-8').write(h)
        # 옛 나라 첫 화면의 지진 지도 링크는 분야가 섞인 칸(예: 필리핀·뉴질랜드·인도는 '저축' 칸)에 있어, 그 뒤에 붙이면 새 디자인이 화산 지도를
        # 저축 분야로 넣었음 → 옛 첫 화면에는 붙이지 않고(없는 주소), 새 디자인이 주소 규칙대로 '생활 도구' 분야에 넣게 함. 지진 쪽 ↔ 화산 쪽 링크는 본문에 있음
        made['after'] = f'/{cc}/__none__'
        made['label'] = P['label']
    return made


if __name__ == '__main__':
    made = [build(cc) for cc in CC]
    register(SITE, made)
    if MISSING:
        print('volcano: country names without translation (shown as in GVP):', sorted(MISSING))
    print('volcano pages:', sum(1 for m in made if m), 'volcanoes', len(J['v']), 'GVP', META['ver'], META['date'], 'data', len(RAW), 'bytes')
