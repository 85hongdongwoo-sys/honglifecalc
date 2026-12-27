"""새 디자인 적용 (2026-12-23) — build/redesign/data/<cc>.json 이 있는 나라만.
배포 순서: patch_root_us.py 다음, patch_ads_noindex.py / patch_sitemap_clean.py 앞.
사용: python3 build/redesign/patch_redesign.py _site
하는 일
 1) 그 나라 모든 페이지: 새 머리글·분야 줄·사이드바, 계산기 페이지는 계산기 카드(앱 받기·바로 쓰기·담기·공유) + 3단계 + 다음 단계 + 앱 설치 + 비슷한 계산기 + 저장·공유
 2) 분야 페이지 /<cc>/categoria/<slug>.html (기존 주소는 그대로 둠)
 3) 나라 첫 화면 /<cc>/ 을 카드 위주로 (제목·구조화 데이터·SEO 글은 유지)
 4) 시험 분야(build/pages/gen_exams.py) — 시험 첫 화면·시험별 목록·회차·풀기 창·글쓰기 창
 5) 분야별 앱(PWA) 매니페스트, 사이트맵 추가
"""
import datetime, html, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'pages'))
import rdlib as R  # noqa
from rdlib import esc, T  # noqa

root = sys.argv[1] if len(sys.argv) > 1 else '_site'


class NoExams(Exception):
    """데이터 파일 "no_exams": true — 시험 생성기를 부르지 않음 (ko 2026-12-27)"""


def plural_n(D, key, n):
    """'13 калькуляторов' / '3 калькулятора': 데이터 파일 s.<key>_forms = [1, 2~4, 5~] 이 있으면 슬라브어식 복수형, 없으면 그대로 (ru 2026-12-23)"""
    f = D['s'].get(key + '_forms')
    if not f:
        return T(D, key)
    if len(f) == 2:  # [1개, 그 밖] — 프랑스어 '1 calculateur' / '5 calculateurs' (be 최종 검토 6)
        return f[0] if n == 1 else f[1]
    if len(f) == 4:  # 아랍어 [1, 2, 3~10, 그 밖(0·11~)] — '1 أداة' / '2 أداتان' / '5 أدوات' / '12 أداة' (ar 2026-12-23)
        return f[0] if n == 1 else f[1] if n == 2 else f[2] if 3 <= n % 100 <= 10 else f[3]
    m10, m100 = n % 10, n % 100
    if D.get('lang', '').startswith('pl'):  # 폴란드어: 1 kalkulator / 2–4·22–24 kalkulatory / 0·5–21·25… kalkulatorów (21 은 단수 아님, pl 2026-12-24)
        return f[0] if n == 1 else f[1] if 2 <= m10 <= 4 and not 12 <= m100 <= 14 else f[2]
    return f[0] if m10 == 1 and m100 != 11 else f[1] if 2 <= m10 <= 4 and not 12 <= m100 <= 14 else f[2]


def copy_assets():
    src = os.path.join(HERE, 'assets')
    dst = os.path.join(root, 'assets', 'rd')
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


# ------------------------------------------------------------------ calculator page
def tool_card(D, p, hero_html):
    cat = D['catmap'][p['cat']]
    name, sub, desc, uses, img = R.card_text(D, p)
    cu = R.cat_url(D, cat['id'])
    # 'Atualizado <ano>' = 실제 수정 날짜(lastmod)의 연도. 본문 첫 연도(2004·2011 등)를 쓰면 틀린 값이 나옴 (검토 2026-12-23)
    lm = re.match(r'(20\d\d)', p.get('lastmod') or '')
    chips = '<span>%s</span>' % esc(T(D, 'chip_updated', y=lm.group(1) if lm else D['year']))
    chips += '<span>%s</span>' % esc(T(D, 'chip_offline'))
    note = ''
    if cat['id'] in D.get('medical_cats', []):
        note = '<p class="rd-note">%s</p>' % esc(D['medical_note'])
    if img:
        D['img_shown'].append((p['url'], img))
    pv = ('<div class="rd-pv has-img"><img src="%s" alt="%s" decoding="async"></div>' % (esc(img), esc(R.img_alt(D, img)))) if img else \
         ('<div class="rd-pv"><span class="pc">%s</span><div class="pm"><img src="%s" alt="" width="44" height="44"><b>%s</b><small>%s</small><i><u></u></i></div></div>'
          % (esc(cat['name']), R.icon(cat['id'], D), esc(name), esc(sub)))
    h1 = p['h1_html'] or esc(p['h1'])
    lead = p.get('hp') or p.get('desc') or ''
    if p.get('compact'):  # 계산 칸이 첫 화면에 바로 보이는 쪽: 제목 한 줄 + 한 줄 설명만, 단추는 계산 뒤 (<meta name="hl-compact">, 2026-12-27)
        return ('<section class="rd-tcard rd-cmp" data-cat="%s" data-man="%s"><nav class="rd-bc"><a href="%s">%s</a> › <a href="%s">%s</a> › <span>%s</span></nav><h1>%s</h1><p class="rd-tp">%s</p>'
                '<div class="rd-acts"><button type="button" data-act="fav" data-on="%s" data-off="%s">%s</button><button type="button" data-act="share">%s</button><button type="button" data-act="app">%s</button></div><div class="rd-pop" hidden></div></section>'
                ) % (cat['id'], R.manifest_path(D, cat['id']), D['home'], esc(T(D, 'home')), cu, esc(cat['name']), esc(name), h1, esc(lead),
                     esc(T(D, 'fav_on')), esc(T(D, 'fav_btn')), esc(T(D, 'fav_btn')), esc(T(D, 'share_btn')), esc(T(D, 'app_btn')))
    return ('<form class="rd-srow" action="%s" method="get" role="search"><b><img src="%s" alt="" width="22" height="22">%s</b>'
            '<input name="q" type="search" placeholder="%s" aria-label="%s"><a class="rd-sel" href="%s#subt">%s ▾</a></form>'
            '<section class="rd-tcard" data-cat="%s" data-man="%s"><div>'
            '<nav class="rd-bc"><a href="%s">%s</a> › <a href="%s">%s</a> › <span>%s</span></nav>'
            '<div class="rd-tt"><span class="ti"><img src="%s" alt="" width="40" height="40"></span><h1>%s</h1></div>'
            '<p class="rd-tp"%s>%s</p>'
            '<div class="rd-meta"><span>%s <b>%s</b></span><span>%s <b>%s</b></span><span>%s <b>%s</b></span></div>'
            '<div class="rd-chips">%s</div>%s'
            '<div class="rd-acts"><button type="button" class="a1" data-act="app">%s</button><button type="button" class="a2" data-act="use">%s</button>'
            '<button type="button" data-act="fav" data-on="%s" data-off="%s">%s</button><button type="button" data-act="share">%s</button></div>'
            '<div class="rd-pop" hidden></div></div>%s</section>'
            ) % (cu, R.icon(cat['id'], D), esc(cat['name']), esc(T(D, 'search_cat_ph', ex=cat.get('ex', ''))), esc(T(D, 'search_ph')), cu,
                 esc(T(D, 'see_subcats')), cat['id'], R.manifest_path(D, cat['id']),
                 D['home'], esc(T(D, 'home')), cu, esc(cat['name']), esc(name),
                 R.icon(cat['id'], D), h1, (' id="%s"' % p['lead_id']) if p.get('lead_id') else '', esc(lead),
                 esc(T(D, 'meta_cat')), esc(cat['name']), esc(T(D, 'meta_where')), esc(T(D, 'meta_where_v')),
                 esc(T(D, 'meta_price')), esc(T(D, 'meta_price_v')), chips, note,
                 esc(T(D, 'app_btn')), esc(T(D, 'use_now_btn')), esc(T(D, 'fav_on')), esc(T(D, 'fav_btn')), esc(T(D, 'fav_btn')),
                 esc(T(D, 'share_btn')), pv)


def strip(s):
    return R.strip_tags(s)


def after_block(D, p, pages, ctx):
    cat = D['catmap'][p['cat']]
    labs = p.get('labels') or []
    if D.get('step_label_fix'):
        # 입력 칸 이름: 화면 틀 글자('${L}')·'（选填）' 같은 빈 이름은 빼고, 전각 괄호 뒤 설명은 자름 (데이터 파일 "step_label_fix", zh 2026-12-23)
        labs = [re.split(r'\s*[（(]', l)[0].strip(' ：:') for l in labs if '${' not in l]
        labs = [l for i, l in enumerate(labs) if l and l not in labs[:i]]
    fields = D['s'].get('step_sep', ', ').join(labs)
    s1 = T(D, 'step1', fields=fields) if fields else T(D, 'step1_default')
    steps = [s1, T(D, 'step2'), T(D, 'step3')]
    out = ['<section class="rd-sec"><h2>%s</h2><div class="rd-steps3">%s</div></section>' % (
        esc(T(D, 'how_h')), ''.join('<div><small>%s</small><span>%s</span></div>' % (esc(T(D, 'step_lbl', n='%02d' % (i + 1))), esc(s))
                                    for i, s in enumerate(steps)))]
    fl = None
    for f in D.get('flows', []):
        if p['url'] in f['items']:
            fl = f
            break
    if fl:
        items = [u for u in fl['items'] if u in pages or u == p['url']]
        title = fl['title']
    else:
        sib = [q['url'] for q in sorted(ctx['by_cat'].get(p['cat'], []), key=lambda x: x['rank']) if not q['example'] and q['url'] != p['url']][:3]
        items = [p['url']] + sib
        title = cat['name']
    if len(items) >= 2:
        a = []
        for u in items:
            lab = pages[u]['label'] if u in pages else u
            if u == p['url']:
                a.append('<a class="now" href="%s" aria-current="page">%s %s</a>' % (esc(u), esc(lab), esc(T(D, 'flow_now'))))
            else:
                a.append('<a href="%s">%s</a>' % (esc(u), esc(lab)))
        out.append('<section class="rd-sec"><h2>%s · %s</h2><div class="rd-flow">%s</div></section>' % (
            esc(title), esc(T(D, 'flow_h').lower() if title else T(D, 'flow_h')), '<i>→</i>'.join(a)))
    tabs = D['s']['inst_tabs']
    lists = [D['s']['inst_android'], D['s']['inst_iphone'], D['s']['inst_pc']]
    panes = ''.join('<ol data-p="%d"%s>%s</ol>' % (i, '' if i == 0 else ' hidden', ''.join('<li>%s</li>' % esc(x.replace('{cat}', cat['name'])) for x in l))
                    for i, l in enumerate(lists))
    out.append('<section class="rd-sec rd-inst" id="rd-inst"><h2>%s</h2><div class="rd-card rd-tabs" data-tabs><div class="rd-tb">%s</div>%s<p class="rd-mut">%s</p></div></section>' % (
        esc(T(D, 'inst_h')), ''.join('<button type="button" data-t="%d"%s>%s</button>' % (i, ' class="on"' if i == 0 else '', esc(t)) for i, t in enumerate(tabs)),
        panes, esc(T(D, 'app_note').replace('{cat}', cat['name']))))
    return '<div class="rd-after">%s</div>' % ''.join(out)


def similar(D, p, ctx):
    sib = [q for q in sorted(ctx['by_cat'].get(p['cat'], []), key=lambda x: (x['example'], x['rank'])) if q['url'] != p['url']][:4]
    if not sib:
        return ''
    return '<section class="rd-sec"><h2>%s</h2><div class="rd-list rd-list-s">%s</div></section>' % (
        esc(T(D, 'similar_h')), ''.join(R.card(D, q) for q in sib))


TAGRX = re.compile(r'<(/?)(div|main|section|article|header|nav|aside|form)\b[^>]*>', re.I)


def balanced_cut(s, pos):
    """move pos forward until the block nesting (div/main/section…) is back at the top level"""
    depth = 0
    passed = False
    for m in TAGRX.finditer(s):
        if m.start() >= pos and not passed:
            passed = True
            if depth <= 0:
                return pos
        depth += -1 if m.group(1) else 1
        if passed and depth <= 0:
            return m.end()
    return pos


EXPL = re.compile(r'<(?:article\b|section class="(?:card )?(?:help|guide|seo|faq|explain)|section class="card help|div class="seo|section class="guide)')


def decorate(D, p, ctx, pages):
    fp = p['file']
    h = open(fp, encoding='utf-8', errors='ignore').read()
    if 'data-rd-cc=' in h:
        return False
    m = re.search(r'<div class="brand(?:bar)?"><div class="in">.*?</div></div>\s*', h, re.S)
    if not m:
        return False
    lf = (D.get('lang_fix') or {}).get(p['url'])  # 본문은 그 나라 말인데 원래 페이지 언어 표시가 틀린 쪽 (데이터 파일 "lang_fix", dk 최종 검토 6)
    if lf:
        h = re.sub(r'<html lang="[^"]*"', '<html lang="%s"' % lf, h, count=1)
    # head
    h = re.sub(r'<link rel="manifest" href="[^"]*">', '<link rel="manifest" href="%s">' % R.manifest_path(D, p['cat']), h, count=1)
    if 'rel="manifest"' not in h:
        h = h.replace('</head>', '<link rel="manifest" href="%s">' % R.manifest_path(D, p['cat']), 1)
    h = h.replace('</head>', R.assets_head(D) + '</head>', 1)
    h = h.replace('<meta name="theme-color" content="#244419">', '<meta name="theme-color" content="#4f46e5">')
    m = re.search(r'<div class="brand(?:bar)?"><div class="in">.*?</div></div>\s*', h, re.S)
    bstart = h.rfind('<body', 0, m.start())
    bend = h.find('>', bstart)
    tag = h[bstart:bend]
    if 'class="' in tag:
        ntag = tag.replace('class="', 'class="rd ', 1)
    else:
        ntag = tag + ' class="rd"'
    ntag += ' data-rd-cc="%s"' % D['cc']
    pre = h[:bstart] + ntag + h[bend:m.start()]
    rest = h[m.end():]
    fi = rest.find('<footer')
    if fi < 0:
        fi = rest.find('<script')
        if fi < 0:
            fi = len(rest)
    fi = balanced_cut(rest, fi)
    content, tail = rest[:fi], rest[fi:]
    if p.get('plain'):  # 글·안내·목록 쪽: 원래 머리글·본문 그대로 + 사이드바·공유 (데이터 파일 "plain_rx", ko 2026-12-27)
        cat = D['catmap'][p['cat']]
        bc = '' if p.get('nolist') or 'class="crumb"' in content else '<nav class="rd-bc"><a href="%s">%s</a> › <a href="%s">%s</a> › <span>%s</span></nav>' % (
            D['home'], esc(T(D, 'home')), R.cat_url(D, cat['id']), esc(cat['name']), esc(p['label']))
        content = re.sub(r'<!--hl:related-->.*?<!--/hl:related-->', '', content, flags=re.S)
        tail = re.sub(r'<!--hl:related-->.*?<!--/hl:related-->', '', tail, flags=re.S)
        more = '' if p.get('nolist') else similar(D, p, ctx) + R.share_block(D)
        act = None if p.get('nolist') else p['cat']
        out = pre + R.header(D, act) + '\n<div class="rd-page"><div class="rd-main" id="rd-main"><div class="rd-plain">' + bc + content + '</div>' + more + '</div>' + R.sidebar(D, ctx, act) + '</div>\n' + tail
        open(fp, 'w', encoding='utf-8').write(out)
        return True
    # hero → tool card
    hm = re.search(r'<header class="(?:hero|top)"[^>]*>.*?</header>\s*', content, re.S)
    hero = hm.group(0) if hm else ''
    card = tool_card(D, p, hero)
    if hm:
        content = content[:hm.start()] + content[hm.end():]
        ins = hm.start()
    else:
        ins = 0
        # drop the h1 we are moving into the card
        content = re.sub(r'<h1[^>]*>.*?</h1>', '', content, count=1, flags=re.S)
    content = content[:ins] + card + '<div class="rd-calc" id="rd-calc">' + content[ins:]
    # related ring → removed (similar cards below)
    content = re.sub(r'<!--hl:related-->.*?<!--/hl:related-->', '', content, flags=re.S)
    tail = re.sub(r'<!--hl:related-->.*?<!--/hl:related-->', '', tail, flags=re.S)
    if D.get('rel_unclosed'):  # 닫는 표시(<!--/hl:related-->)가 없는 '함께 보기' 묶음(포르투갈 옛 쪽 — 브라질 포르투갈어 쪽 링크): <nav|section class="hl-rel"> 하나만 지움 (데이터 파일 "rel_unclosed", pt 2026-12-24)
        content = re.sub(r'<!--hl:related-->\s*<(nav|section) class="hl-rel"[^>]*>.*?</\1>', '', content, flags=re.S)
        tail = re.sub(r'<!--hl:related-->\s*<(nav|section) class="hl-rel"[^>]*>.*?</\1>', '', tail, flags=re.S)
    if D.get('footer_sub'):  # 기존 페이지 꼬리말에도 같은 글자 바꾸기 (대만 40쪽 「홍라이프 (한국어)」 — 최종 검토 5)
        fm = re.search(r'<footer>.*?</footer>', tail, re.S)
        if fm:
            f2 = fm.group(0)
            for a_, b_ in D['footer_sub']:
                f2 = f2.replace(a_, b_)
            tail = tail[:fm.start()] + f2 + tail[fm.end():]
    ab = after_block(D, p, pages, ctx)
    cstart = content.find('<div class="rd-calc" id="rd-calc">') + len('<div class="rd-calc" id="rd-calc">')
    em = EXPL.search(content, cstart)
    if em:
        content = content[:em.start()] + ab + content[em.start():]
    else:
        content = content + ab
    content += '</div>'  # rd-calc
    legal = ''
    if p['cat'] in D.get('legal_cats', []):
        legal = '<p class="rd-note">%s</p>' % esc(D['legal_note'])
    content += legal + similar(D, p, ctx) + R.share_block(D)
    side = R.sidebar(D, ctx, p['cat'], near=p if p.get('compact') else None)
    out = pre + R.header(D, p['cat']) + '\n<div class="rd-page"><div class="rd-main" id="rd-main">' + content + '</div>' + side + '</div>\n' + tail
    for a_, b_ in (D.get('page_sub') or {}).get(p['url'], []):  # 그 쪽에만 남은 영어 틀 글자 → 나라 말 (데이터 파일 "page_sub", dk 전기 요금 쪽, 최종 검토 6)
        out = out.replace(a_, b_)
    open(fp, 'w', encoding='utf-8').write(out)
    return True


# ------------------------------------------------------------------ category page
def build_category(D, c, ctx, pages, tpl, footer):
    cc = D['cc']
    cid = c['id']
    url = R.cat_url(D, cid)
    items = sorted(ctx['by_cat'].get(cid, []), key=lambda x: (x['example'], x['rank']))
    n = len(items)
    top_urls = set(q['url'] for q in sorted(items, key=lambda x: x['rank'])[:1] if q['rank'] < 10000)
    lite = bool(D.get('lite_over')) and n > D['lite_over']
    cards = ''.join(R.card(D, q, top=q['url'] in top_urls, lite=lite) for q in items) if lite else ''.join(R.card(D, q, top=q['url'] in top_urls) for q in items)
    # subcategory table
    def chips(defs):
        out = []
        for name, rx in defs:
            hit = [q for q in items if re.search(rx, (q['url'] + ' ' + q['label']).lower(), re.I)]
            if hit:
                out.append('<a href="#" data-rx="%s">%s</a>' % (esc(rx), esc(name)))
        return ''.join(out)
    rows = ''
    st = chips(c.get('subcats', []))
    se = chips(c.get('examples', []))
    if st:
        rows += '<div><b>%s</b><span>%s</span></div>' % (esc(T(D, 'sub_type')), st)
    if se:
        rows += '<div><b>%s</b><span>%s</span></div>' % (esc(T(D, 'sub_ex')), se)
    subt = ('<div class="rd-subt" id="subt">%s</div>' % rows) if rows else '<div id="subt"></div>'
    letters = sorted(set(R.letter_of(D, R.card_text(D, q)[0]) for q in items))
    az = '<div class="rd-az">%s</div>' % ''.join('<button type="button" data-l="%s">%s</button>' % (esc(l), esc(l)) for l in letters) if len(items) > 8 else ''
    has_ex = any(q['example'] for q in items)
    tabs = ('<div class="rd-tb rd-ltab"><button type="button" class="on" data-f="all">%s</button><button type="button" data-f="calc">%s</button><button type="button" data-f="ex">%s</button></div>'
            % (esc(T(D, 'tab_all')), esc(T(D, 'tab_calc')), esc(T(D, 'tab_ex')))) if has_ex else '<div></div>'
    sort = '<select class="rd-sort" aria-label="%s"><option value="r">%s</option><option value="d">%s</option><option value="a">%s</option></select>' % (
        esc(T(D, 'sort_top')), esc(T(D, 'sort_top')), esc(T(D, 'sort_new')), esc(T(D, 'sort_az')))
    en = ''
    if not n and D.get('en_hubs', {}).get(cid):
        en = '<div class="rd-card rd-mut">%s <a href="%s" hreflang="en">%s →</a></div>' % (esc(T(D, 'en_only')), D['en_hubs'][cid], esc(c['name']))
    elif D.get('en_hubs', {}).get(cid) and c['scope'] == 'common':
        en = '<p class="rd-mut"><a href="%s" hreflang="en">%s</a></p>' % (D['en_hubs'][cid], esc(T(D, 'en_more', n='').replace('  ', ' ')))
    others = ''.join('<a href="%s"><img src="%s" alt="" width="22" height="22" loading="lazy">%s</a>' % (R.cat_url(D, o['id']), R.icon(o['id'], D), esc(o['name']))
                     for o in D['categories'] if o['id'] != cid and (o['id'] in D['bar'] or ctx['by_cat'].get(o['id'])))
    note = ''
    if cid in D.get('medical_cats', []):
        note = '<p class="rd-note">%s</p>' % esc(D['medical_note'])
    elif cid in D.get('legal_cats', []):
        note = '<p class="rd-note">%s</p>' % esc(D['legal_note'])
    main = (
        '<section class="rd-chero"><div><div class="rd-cic"><img src="%s" alt="" width="56" height="56"></div>'
        '<nav class="rd-bc"><a href="%s">%s</a> › <span>%s</span></nav><h1>%s</h1><p>%s</p></div>'
        '<div class="rd-ig" aria-hidden="true"><div class="nums"><div><b data-to="%d">%d</b><small>%s</small></div><div><b>%s</b><small>%s</small></div><div><b>0</b><small>%s</small></div></div>%s</div></section>'
        '<form class="rd-srow" onsubmit="return false" role="search"><b><img src="%s" alt="" width="22" height="22">%s</b><input type="search" class="rd-cq" placeholder="%s" aria-label="%s">'
        '<a class="rd-sel" href="#subt">%s ▾</a></form>%s%s'
        '<div class="rd-lhead">%s%s</div>%s<div class="rd-list%s" id="rd-list" data-per="%d"%s>%s</div><p class="rd-empty rd-mut" hidden>%s</p><div class="rd-pg"></div>%s%s'
        '<section class="rd-sec"><h2>%s</h2><div class="rd-card rd-saved" data-empty="%s"><p class="rd-mut">%s</p></div></section>'
        '<section class="rd-sec"><h2>%s</h2><div class="rd-ocat">%s</div></section>'
        '<section class="rd-sec"><h2>%s</h2><div class="rd-card">%s</div></section>%s'
    ) % (R.icon(cid, D), D['home'], esc(T(D, 'home')), esc(c['name']), esc(c['name']), esc(c['desc']),
         n, n, esc(plural_n(D, 'cat_n', n)), D['next_year'], esc(T(D, 'cat_year')), esc(T(D, 'cat_zero')),
         ''.join('<div class="st"><i>%d</i>%s</div>' % (i + 1, esc(s)) for i, s in enumerate(D['s']['cat_steps'])),
         R.icon(cid, D), esc(c['name']), esc(T(D, 'search_cat_ph', ex=c.get('ex', ''))), esc(T(D, 'search_ph')),
         esc(T(D, 'see_subcats')), subt, az, tabs, sort, en if not n else '', ' rd-llist' if lite else '', D.get('lite_per', 24) if lite else 8, ' data-pgw="1"' if D.get('lite_over') else '', cards, esc(T(D, 'no_result')), en if n else '', note,
         esc(T(D, 'saved_h')), esc(T(D, 'saved_empty')), esc(T(D, 'saved_empty')),
         esc(T(D, 'other_cats')), others, esc(T(D, 'about_cat')), esc(c.get('about') or c['desc']), R.share_block(D))
    title = '%s: %s %s | %s' % (c['name'], D['s'].get('cat_title_n') or T(D, 'cat_n'), D['year'], D['site_name'])  # cat_title_n = 제목용 낱말(러시아어는 숫자 옆 복수형과 달라서, ru 2026-12-23)
    ld = [R.crumb_ld([(T(D, 'home'), D['home']), (c['name'], url)]),
          {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': c['name'], 'description': c['desc'], 'url': R.SITE + url,
           'inLanguage': D['lang'], 'mainEntity': {'@type': 'ItemList', 'numberOfItems': n, 'itemListElement': [
               {'@type': 'ListItem', 'position': i + 1, 'url': R.SITE + q['url'], 'name': q['label']} for i, q in enumerate(items[:50])]}}]
    head = R.new_head(D, tpl, title, c['desc'], url, ld, noindex=(n == 0), manifest=R.manifest_path(D, cid))
    side = R.sidebar(D, ctx, cid)
    out = R.page(D, head, main, side, cid, footer)
    fp = os.path.join(root, url.lstrip('/'))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(out)
    return url, n


# ------------------------------------------------------------------ main page
def build_main(D, ctx, pages, hub_html, n_exam_rounds):
    cc = D['cc']
    fp = hub_file(D)
    h = hub_html
    if 'data-rd-cc=' in h:
        return
    head = h[:h.find('</head>')]
    head += R.assets_head(D) + '</head>'
    head = head.replace('<meta name="theme-color" content="#244419">', '<meta name="theme-color" content="#4f46e5">')
    footer = re.search(r'<footer>.*?</footer>', h, re.S).group(0)
    for a_, b_ in D.get('footer_sub', []):  # 꼬리말 링크 글자 바꾸기 (데이터 파일 "footer_sub", 없으면 그대로 — tw 2026-12-23)
        footer = footer.replace(a_, b_)
    tail_scripts = ''.join(re.findall(r'<script src="/assets/(?:share)[^"]*"[^>]*></script>', h))
    allsec = re.search(r'<section class="hlu-all".*?</section>', h, re.S)
    allsec = allsec.group(0) if allsec else ''
    # 루트(/) 첫 화면(미국)의 '나라별 계산기' 목록 + 찾기 스크립트는 그대로 둔다 (patch_root_us.py)
    ctys = re.search(r'<section class="card" id="countries">.*?</section>(?:\s*<script>(?:(?!</script>).)*getElementById\("cq"\)(?:(?!</script>).)*</script>)?', h, re.S)
    ctys = ctys.group(0) if ctys else ''
    h1 = re.search(r'<h1>(.*?)</h1>', h, re.S)
    calcs = [p for p in pages.values() if not p['example'] and not p.get('exam_page') and not p.get('nolist')]
    S = D['s']
    month = datetime.date.today().month
    season = next((s for s in D.get('seasons', []) if month in s['months']), None)
    secs = []
    hero = ('<section class="rd-mhero"><div class="mtxt"><h1>%s</h1><p>%s</p>'
            '<div class="rd-msrch" role="search"><span aria-hidden="true">🔍</span><input type="search" class="rd-mq" placeholder="%s" aria-label="%s"><ul class="rd-mres" hidden></ul></div>'
            '<div class="rd-cnt"><div><b data-to="%d">%d</b><small>%s</small></div>%s<div><b data-to="%d">%d</b><small>%s</small></div></div></div>'
            '<div class="rd-mo" aria-label="%s"><div class="moh">%s</div>'
            '<div class="mop on"><small>%s</small><div class="mf">%s<b data-ty="%d">%s</b></div><div class="mf">%s<b>%d</b></div></div>'
            '<div class="mop"><small>%s</small><div class="mbars"><span style="--h:42%%"></span><span style="--h:58%%"></span><span class="a" style="--h:92%%"></span><span style="--h:50%%"></span></div><div class="mf">%s</div></div>'
            '<div class="mop"><small>%s</small><div class="mf">%s<b>%s</b></div><div class="mf">%s<b>%s</b></div></div></div></section>'
            ) % (S['main_h1_html'] if not h1 else h1.group(1).replace('<b>', '<em>').replace('</b>', '</em>'), esc(S['main_lead']),
                 esc(S['search_main_ph']), esc(S['search_ph']), len(calcs), len(calcs), esc(plural_n(D, 'cnt_calcs', len(calcs))),
                 ('<div><b data-to="%d">%d</b><small>%s</small></div>' % (n_exam_rounds, n_exam_rounds, esc(plural_n(D, 'cnt_exams', n_exam_rounds)))) if n_exam_rounds else '',
                 D['next_year'], D['next_year'], esc(S['cnt_year']), esc(S['mo_aria']),
                 ''.join('<span%s>%s</span>' % (' class="on"' if i == 0 else '', esc(x)) for i, x in enumerate(S['mo_steps'])),
                 esc(S['mo_t1']), esc(S['mo_f1a']), S['mo_f1a_v'], '{:,}'.format(S['mo_f1a_v']).replace(',', D.get('thousands_sep', '.')), esc(S['mo_f1b']), D['year'],
                 esc(S['mo_t2']), esc(S['mo_f2']), esc(S['mo_t3']), esc(S['mo_f3a']), esc(S['mo_f3a_v']), esc(S['mo_f3b']), esc(S['mo_f3b_v']))
    secs.append(hero)
    if season:
        its = [pages[u] for u in season['items'] if u in pages][:4]
        if its:
            secs.append('<section class="rd-msec"><h2>%s</h2><p class="sd">%s</p><div class="rd-list rd-c4">%s</div></section>' % (
                esc(season['title']), esc(season['sd']), ''.join(R.card(D, q) for q in its)))
    pk = D.get('pick')
    if pk and (pk['href'] in pages or os.path.exists(os.path.join(root, pk['href'].lstrip('/'), 'index.html'))):
        secs.append('<section class="rd-msec"><h2>%s</h2><p class="sd">%s</p><div class="rd-pick"><div><span class="tg">%s</span><h3>%s</h3><p>%s</p><a class="bt" href="%s">%s</a></div>'
                    '<div class="om" aria-hidden="true"><b>%s</b><div>1 <i>A</i><i class="on">B</i><i>C</i><i>D</i><i>E</i></div><div>2 <i>A</i><i>B</i><i>C</i><i class="on">D</i><i>E</i></div>'
                    '<div>3 <i class="on">A</i><i>B</i><i>C</i><i>D</i><i>E</i></div></div></div></section>' % (
                        esc(pk['sec']), esc(pk['sd']), esc(S['pick_tag']), esc(pk['title']), esc(pk['text']), esc(pk['href']), esc(S['pick_btn']), esc(pk['omr_title'])))
        for a_, b_ in zip('ABCDE', pk.get('opts') or ()):  # 답안지 그림의 보기 글자 (데이터 파일 pick.opts, ko ①~⑤ 2026-12-27)
            secs[-1] = secs[-1].replace('<i>%s</i>' % a_, '<i>%s</i>' % b_).replace('<i class="on">%s</i>' % a_, '<i class="on">%s</i>' % b_)
    new = ''.join('<a href="%s"><img src="%s" alt="" width="36" height="36" loading="lazy"><span>%s<small>%s</small></span></a>' % (
        esc(p['url']), R.icon(p['cat'], D), esc(p['label']), R.fmt_d(p['lastmod'], D)) for p in ctx['new'][:8])
    secs.append('<section class="rd-msec"><h2>%s</h2><p class="sd">%s</p><div class="rd-newr">%s</div></section>' % (esc(S['sec_new']), esc(S['sec_new_sd']), new))
    top = ctx['pop'][:8]
    if D.get('pop_skip_season') and season:  # 바로 위 시즌 묶음에 나온 것은 빼고 (ko 2026-12-27)
        top = [q for q in ctx['pop'] if q['url'] not in season['items']][:8]
    secs.append('<section class="rd-msec"><h2>%s</h2><p class="sd">%s</p><div class="rd-list rd-c4">%s</div></section>' % (
        esc(S['sec_top']), esc(S['sec_top_sd']), ''.join(R.card(D, q, top=i < 3) for i, q in enumerate(top))))
    tts, tls = [], []
    for i, t in enumerate(D.get('topics', [])):
        its = [u for u in t['items'] if u in pages]
        if not its:
            continue
        tts.append('<button type="button" data-t="%d"%s><img src="/assets/art/%s" alt="" width="20" height="20">%s</button>' % (
            len(tts), ' class="on"' if not tts else '', t['icon'], esc(t['name'])))
        tls.append('<div class="rd-newr" data-p="%d"%s>%s</div>' % (len(tls), '' if not tls else ' hidden', ''.join(
            '<a href="%s"><img src="%s" alt="" width="36" height="36" loading="lazy"><span>%s</span></a>' % (esc(u), R.icon(pages[u]['cat'], D), esc(pages[u]['label'])) for u in its)))
    if tts:
        secs.append('<section class="rd-msec rd-tabs" data-tabs><h2>%s</h2><p class="sd">%s</p><div class="rd-topt">%s</div>%s</section>' % (
            esc(S['sec_topic']), esc(S['sec_topic_sd']), ''.join(tts), ''.join(tls)))
    cg = ''.join('<a href="%s"><img src="%s" alt="" width="40" height="40" loading="lazy"><span>%s</span><small>%s</small></a>' % (
        R.cat_url(D, c['id']), R.icon(c['id'], D), esc(c['name']), len(ctx['by_cat'].get(c['id'], [])) or esc(T(D, 'en_lbl')))
        for c in D['categories'])
    secs.append('<section class="rd-msec"><h2>%s</h2><p class="sd">%s</p><div class="rd-cgrid">%s</div></section>' % (esc(S['sec_cat']), esc(S['sec_cat_sd']), cg))
    secs.append('<section class="rd-msec"><h2>%s</h2><div class="rd-card">%s</div></section>' % (esc(S['sec_about']), esc(S['about'])))
    if allsec:
        secs.append(allsec.replace('<section class="hlu-all"', '<section class="hlu-all rd-msec"'))
    if D.get('hub_keep'):  # 앞 단계(prep)가 원래 첫 화면에서 남긴 묶음 (ko 2026-12-27)
        secs.append(D['hub_keep'])
    if ctys:
        secs.append(ctys.replace('<section class="card" id="countries">', '<section class="card rd-msec" id="countries">', 1))
    secs.append(R.share_block(D))
    body = ('<body class="rd rd-home" data-page="hub" data-rd-cc="%s">\n%s\n<div class="rd-page rd-wide"><main class="rd-main" id="rd-main">%s</main></div>\n%s\n%s</body>\n</html>\n'
            % (cc, R.header(D, None), ''.join(secs), footer, tail_scripts + (D.get('hub_hash') or '')))
    open(fp, 'w', encoding='utf-8').write(head + '\n' + body)


def simple_page(D, ctx, tpl, footer, slug, title, lead, inner):
    url = '/%s/%s' % (D['cc'], slug)
    head = R.new_head(D, tpl, '%s | %s' % (title, D['site_name']), lead, url, [R.crumb_ld([(T(D, 'home'), D['home']), (title, url)])])
    main = '<section class="rd-chero rd-chero-s"><div><nav class="rd-bc"><a href="%s">%s</a> › <span>%s</span></nav><h1>%s</h1><p>%s</p></div></section>%s%s' % (
        D['home'], esc(T(D, 'home')), esc(title), esc(title), esc(lead), inner, R.share_block(D))
    out = R.page(D, head, main, R.sidebar(D, ctx, None), None, footer)
    open(os.path.join(root, slug), 'w', encoding='utf-8').write(out) if False else open(os.path.join(root, D['cc'], slug), 'w', encoding='utf-8').write(out)
    return url


# ------------------------------------------------------------------ run
def hub_file(D):
    """나라 첫 화면 파일. 미국은 데이터 파일 "hub_file": "index.html" (루트 / 가 미국 첫 화면)"""
    return os.path.join(root, D.get('hub_file') or os.path.join(D['cc'], 'index.html'))


def run(cc):
    D = R.load(cc)
    hubp = hub_file(D)
    if not os.path.exists(hubp):
        return
    hub_html = open(hubp, encoding='utf-8').read()
    if 'data-rd-cc=' in hub_html:
        print('redesign: %s already applied' % cc)
        return
    if D.get('prep'):  # 틀이 다른 나라를 엔진 모양으로 맞추는 앞 단계 모듈 (데이터 파일 "prep", ko 2026-12-27)
        import importlib
        importlib.import_module(D['prep']).prep(root, D)
        hub_html = open(hubp, encoding='utf-8').read()
    # 원래 쪽에 남은 다른 나라 말투·낱말 → 그 나라 말 (데이터 파일 "src_sub": {주소: [[전, 후], ...]}, 아르헨티나 vos·멕시코 Costo·스페인 첫 화면 제목 2026-12-23).
    # 쪽 목록을 읽기 전에 원본 파일에 적용 → 제목·h1·입력 칸·카드 이름·사이드바·검색 목록까지 같은 말
    for u_, subs_ in (D.get('src_sub') or {}).items():
        fp_ = hubp if u_ == '/%s/' % cc else os.path.join(root, u_.lstrip('/') + ('index.html' if u_.endswith('/') else ''))
        if not os.path.exists(fp_):
            continue
        s0_ = hub_html if fp_ == hubp else open(fp_, encoding='utf-8').read()
        s_ = s0_
        for a_, b_ in subs_:
            s_ = s_.replace(a_, b_)
        if s_ != s0_:
            open(fp_, 'w', encoding='utf-8').write(s_)
        if fp_ == hubp:
            hub_html = s_
    tpl = hub_html[hub_html.find('<head>') + 6:hub_html.find('<meta charset')]
    if D.get('tpl_from'):
        # 인도: 나라 첫 화면이 검색 제외(noindex·광고 코드 빠짐)라 그 머리 부분을 새 페이지에 쓰면 새 페이지까지 검색 제외가 됨 →
        # 데이터 파일 "tpl_from" 페이지(검색에 열린 계산기)의 분석·광고 머리를 쓰고, 검색 제외 표시는 뺀다 (in 2026-12-23)
        th = open(os.path.join(root, D['tpl_from'].lstrip('/')), encoding='utf-8').read()
        tpl = re.sub(r'<meta name="(?:robots|googlebot)"[^>]*>\s*', '', th[th.find('<head>') + 6:th.find('<meta charset')])
    # 첫 화면이 유사도 보류면 그 표시(robots·hl-sim-hold)가 새 쪽에 복사돼 검색 제외 표시가 두 번 들어가고, 다음 유사도 단계가 새 쪽을 다시 재지 않음 →
    # 머리 복사본에서는 늘 빼고, 새 쪽의 검색 제외는 new_head(noindex=…)와 새 디자인 뒤 유사도 단계가 정함 (최종 검토 8, 2026-12-23)
    tpl = re.sub(r'<meta name="(?:robots|googlebot|hl-sim-hold)"[^>]*>\s*', '', tpl)
    footer = re.search(r'<footer>.*?</footer>', hub_html, re.S).group(0).replace('<a href="./">', '<a href="%s">' % D['home'])
    # 나라 첫 화면(/cc/) 기준 '../en/'·'../in/' 링크는 분야·시험 쪽(/cc/categoria/…)에서 /cc/en/ 처럼 없는 주소가 됨 → 사이트 기준 주소로 (2026-12-23)
    footer = footer.replace('href="../', 'href="/')
    for a_, b_ in D.get('footer_sub', []):  # 대만 꼬리말의 한국어·영어 링크 글자 → 나라 말 (데이터 파일 "footer_sub", tw 2026-12-23)
        footer = footer.replace(a_, b_)
    pages = R.index_pages(root, D, hub_html)
    ctx = make_ctx(D, pages)
    # exams first (adds exam pages to the index)
    n_rounds, exam_urls, exam_info = 0, [], None
    try:
        if D.get('no_exams'):  # 기출 시험이 없는 나라: 시험 분야도 보통 분야 쪽으로 (ko 2026-12-27)
            raise NoExams
        import gen_exams
        exam_info = gen_exams.build(root, D, ctx, pages, tpl, footer)
        n_rounds = exam_info['n_rounds']
        exam_urls = exam_info['urls']
        ctx = make_ctx(D, pages)
        ctx['exam_side'] = exam_info.get('side', '')
        ctx['dates'] = exam_info.get('dates', [])
    except NoExams:
        pass
    except Exception as e:  # keep the rest working
        import traceback
        traceback.print_exc()
        print('redesign: exams failed for', cc, e)
    if exam_info:
        gen_exams.write_pages(root, D, ctx, pages, tpl, footer, exam_info)
    R.write_manifests(root, D, ctx['by_cat'])
    new_urls = list(exam_urls)
    cats = 0
    for c in D['categories']:
        if c.get('exam') and exam_info:
            continue
        u, n = build_category(D, c, ctx, pages, tpl, footer)
        if n:
            new_urls.append(u)
        cats += 1
    deco = 0
    for p in pages.values():
        if p.get('generated'):
            continue
        if decorate(D, p, ctx, pages):
            deco += 1
    build_main(D, ctx, pages, hub_html, n_rounds)
    # notices / FAQ pages
    rows = ''.join('<div class="rd-li"><a href="%s">%s</a><span>%s</span></div>' % (esc(p['url']), esc(p['label']), esc(R.fmt_d(p['lastmod'], D) if D.get('notices_date_local') else p['lastmod'])) for p in ctx['new'][:30])  # 공지 날짜를 나라 꼴로 (데이터 파일 "notices_date_local", ch 24.12.2026)
    new_urls.append(simple_page(D, ctx, tpl, footer, D.get('notices_slug', 'avisos.html'), T(D, 'notices_h1'), T(D, 'notices_lead'), '<section class="rd-sec"><div class="rd-card">%s</div></section>' % rows))
    fq = ''.join('<details class="rd-fq"><summary>%s</summary><p>%s</p></details>' % (esc(q), esc(a)) for q, a in D['s']['faq'])
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in D['s']['faq']]}
    new_urls.append(simple_page(D, ctx, tpl, footer, D.get('faq_slug', 'duvidas.html'), T(D, 'faq_h1'), T(D, 'faq_lead'), '<section class="rd-sec">%s</section><script type="application/ld+json">%s</script>' % (fq, json.dumps(ld, ensure_ascii=False))))
    added = R.add_sitemap(root, new_urls)
    R.add_image_sitemap(root, D)
    add_search(D, pages, new_urls)
    print('redesign %s: pages decorated %d, categories %d, exam rounds %d, new urls %d (sitemap +%d)' % (cc, deco, cats, n_rounds, len(new_urls), added))


def classify_url(D, u):
    return R.classify(D, re.sub(r'index\.html$', '', u), D.get('hub_map_extra') or {})


def add_search(D, pages, urls):
    p = os.path.join(root, 'assets', 'search', D['cc'] + '.json')
    if not os.path.exists(p):
        return
    j = json.load(open(p, encoding='utf-8'))
    for r in j.get('i', []):  # "src_sub" 로 이름이 바뀐 쪽은 검색 목록 이름도 새 이름으로 (2026-12-23)
        if r[1] in (D.get('src_sub') or {}) and pages.get(r[1]):
            r[0] = pages[r[1]]['label']
    if D.get('search_fix'):
        # 검색 목록의 분야 이름·순서를 새 분야로, '2 연말정산 환급 저축·연금'(옛 인기 목록 글자가 섞인 것) 같은 이름을 바로잡음 (데이터 파일 "search_fix", ko 2026-12-27)
        j['c'] = [c['name'] for c in D['categories']]
        for r in j.get('i', []):
            pg = pages.get(r[1]) or pages.get(re.sub(r'index\.html$', '', r[1]))
            old = r[0]
            if pg:
                r[2] = j['c'].index(D['catmap'][pg['cat']]['name'])
                if re.match(r'^[1-9] ', old):
                    r[0] = pg['label']
            else:
                r[2] = j['c'].index(D['catmap'][classify_url(D, r[1])]['name'])
    have = set(r[1] for r in j.get('i', []))
    cats = j.get('c', [])
    for u in urls:
        if u in have:
            continue
        pg = pages.get(u)
        if pg:
            name, cid = pg['label'], pg['cat']
        else:
            c = next((c for c in D['categories'] if R.cat_url(D, c['id']) == u), None)
            if not c:
                continue
            name, cid = c['name'], c['id']
        cn = D['catmap'][cid]['name']
        if cn not in cats:
            cats.append(cn)
        j.setdefault('i', []).append([name, u, cats.index(cn)])
    j['c'] = cats
    json.dump(j, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))


def make_ctx(D, pages):
    by_cat = {}
    for p in pages.values():
        if p.get('hide') or p.get('nolist') or (p['noindex'] and p['example']):
            continue
        by_cat.setdefault(p['cat'], []).append(p)
    calcs = [p for p in pages.values() if not p['example'] and not p['noindex'] and not p.get('round') and not p.get('nolist')]
    pop = sorted(calcs, key=lambda x: x['rank'])
    new = sorted([p for p in calcs if p.get('lastmod')], key=lambda x: x['lastmod'], reverse=True)
    notices = [(p['label'], p['url'], R.fmt_d(p['lastmod'], D)) for p in new[:6]]
    return {'by_cat': by_cat, 'pop': pop, 'new': new, 'notices': notices, 'dates': [], 'news': [(n['t'], n['u'], n.get('d', '')) for n in D.get('news', [])]}


if __name__ == '__main__':
    copy_assets()
    for cc in R.countries():
        run(cc)
