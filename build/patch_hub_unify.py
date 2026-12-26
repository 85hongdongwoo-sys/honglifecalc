"""나라별 메인(/us/, /de/, /jp/ …)을 한국어 메인(/ko/)과 같은 디자인으로 맞춘다 — 배포 때 실행 (2026-12-18).
1) 분야 타일: 한국어 메인처럼 정사각형(그림 위, 이름 아래) — patch_ko_hub.py 의 타일 CSS 와 같음
2) 머리글: 로고 밑줄 없애기, 로고 옆 '🇩🇪 Stand 2026' 줄은 숨김(나라 선택 버튼에 국기·이름이 있음) → 휴대폰에서 머리글이 두 줄로 안 깨짐
3) '다른 나라' 작은 타일 그림을 Q&A 그림 → 지구본 그림(/assets/art/ic-globe.svg)
4) 소개 글의 낡은 계산기 개수("Seven free calculators", "Fünf kostenlose Rechner" 등) → 개수 없는 문장
5) 한국에서만 쓰는 영어 계산기(삼성·SK하이닉스 성과급, 쿠팡·네이버 멤버십, 원화 AI 요금 등 KR_ONLY)는 다른 나라 메인 목록에서 뺀다
6) 영어가 아닌 나라 메인: 분야마다 붙은 영어 계산기 목록(수십~수백 개 링크)을 '(Englisch) · N →' 링크 한 줄(/en/)로 줄인다
   (그 나라 말 메인에 영어 링크 약 2,500개가 있어 '링크 모음'처럼 보이던 문제, 2026-12-18)
8) 지난 행사 배너 교체: 미국 메인 첫 배너 'Black Friday' → 세금 환급 예상(2027년 신고 시즌)
7) 분야 타일 숫자(예: '23 · +19 (Englisch)')는 그 나라 말 계산기 수만 남기고, 실제 목록 개수로 다시 센다
Usage: python3 build/patch_hub_unify.py _site"""
import os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else '_site'
HUBS = ('us uk ca au nz ie sg za ng ph in ae en de at ch fr be es mx arg cl co pe it pt br nl se dk no pl ru tr '
        'vn id my jp tw zh hi ar eg').split()
CSS = ('<style id="hl-hub-unify">'
       'html body .hl-home .hlh-tiles{display:grid!important;grid-template-columns:repeat(auto-fill,minmax(92px,1fr))!important;gap:8px!important}'
       'html body .hl-home .hlh-tiles .hlh-tile{display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:center!important;gap:4px!important;min-height:104px!important;padding:10px 4px!important;text-align:center!important;box-sizing:border-box}'
       'html body .hl-home .hlh-tiles .hlh-tile img{width:42px!important;height:42px!important;margin:0 0 2px!important;grid-row:auto!important}'
       'html body .hl-home .hlh-tiles .hlh-tile b{font-size:13px!important;line-height:1.45!important;padding:1px 0 2px;text-align:center!important;word-break:keep-all;overflow-wrap:anywhere;display:block;overflow:visible;max-width:100%;align-self:center!important}'
       'html body .hl-home .hlh-tiles .hlh-tile span{font-size:11.5px!important;line-height:1.35!important;align-self:center!important;text-align:center!important}'
       '@media (max-width:420px){html body .hl-home .hlh-tiles{grid-template-columns:repeat(3,minmax(0,1fr))!important}}'
       'html body .brand .in .logo,html body .brandbar .in .logo{text-decoration:none!important}'
       'html body .brand .in .flag{display:none!important}'
       '</style>')
FIX = [('Seven free calculators built on', 'Free calculators built on'),
       ('Six free calculators built on', 'Free calculators built on'),
       ('Four free calculators built on', 'Free calculators built on'),
       ('Fünf kostenlose Rechner mit', 'Kostenlose Rechner mit')]
KR_ONLY = '''money/company-average-salary-comparison-calculator money/sk-hynix-bonus-calculator money/samsung-electronics-bonus-calculator
money/bonus-tax-calculator money/civil-servant-vs-company-lifetime-pay-calculator money/samsung-electronics-dividend-calculator
money/us-stock-dividend-won-calculator money/quarterly-dividend-calculator money/wage-agreement-raise-calculator
money/dividend-record-date-buy-deadline-calculator ai/chatgpt-vs-claude-plan-cost-calculator ai/ai-subscription-krw-cost-calculator
ai/team-ai-plan-cost-calculator convert/korean-book-size-chart convert/rebar-size-chart home/telecom-bundle-ott-value-calculator
home/concert-trip-abroad-calculator home/coupang-wow-membership-calculator home/naver-plus-membership-calculator
home/ev-subsidy-price-calculator home/ott-subscription-total-calculator home/iphone-installment-calculator home/netflix-plan-calculator
home/galaxy-s26-installment-calculator biz/korean-marketplace-seller-margin-calculator biz/delivery-app-order-settlement-calculator'''.split()
KR_RE = re.compile(r'<li><a href="/en/(?:%s)\.html"[^>]*>[^<]*</a></li>' % '|'.join(re.escape(x) for x in KR_ONLY))
EN_RE = re.compile(r'<p class="hlu-enh">([^<]*?)(?:\s*·\s*\d+)?</p>\s*<ul class="hlu-chips en"[^>]*>(.*?)</ul>', re.S)
TILE_I = re.compile(r'(<button type="button" class="hlh-tile[^"]*" data-g="([a-z]+)"[^>]*>.*?<span>)\d*(?:<i>[^<]*</i>)?(</span>)', re.S)


def en_line(m):
    k = m.group(2).count('<li')
    if not k:
        return ''
    return '<p class="hlu-enh"><a href="/en/" hreflang="en">%s · %d →</a></p>' % (m.group(1).strip(), k)


def recount(h):
    cnt = {}
    for m in re.finditer(r'<section class="hlu-p" id="hlu-p-([a-z]+)"', h):
        e = h.find('</section>', m.end())
        seg = h[m.end():e]
        cnt[m.group(1)] = len(re.findall(r'<li><a href="(?!/en/)', seg))
        cnt[m.group(1) + '#all'] = seg.count('<li')
    return cnt


BANNER = {'us': ('/us/black-friday-discount-calculator.html', '/us/tax-refund/', 'ic-tools.svg', 'ic-tax.svg',
                  'Black Friday Discount &amp; Sales Tax Calculator', 'Tax Refund Estimator 2026 (filed in 2027)',
                  'Updated for 2026 — get the answer in seconds.', 'How big will your refund be? Answer in seconds.')}
st = {'kr': 0, 'en': 0}
n = 0
for cc in HUBS:
    p = os.path.join(root, cc, 'index.html')
    if not os.path.exists(p):
        continue
    h = open(p, encoding='utf-8').read()
    if 'id="hl-hub-unify"' in h or 'class="hl-home"' not in h:
        continue
    h = h.replace('</head>', CSS + '</head>', 1)
    i = h.find('href="/#countries"')
    if i > 0:
        j = h.find('ic-qa.svg', i, i + 300)
        if j > 0:
            h = h[:j] + 'ic-globe.svg' + h[j + len('ic-qa.svg'):]
    for a, b in FIX:
        h = h.replace('<p class="hlu-sub">' + a, '<p class="hlu-sub">' + b)
    if cc in BANNER:
        oh, nh, oi, ni, ot, nt, od, nd = BANNER[cc]
        a = h.find('<a class="hlh-fortune" href="%s">' % oh)
        if a >= 0:
            e = h.find('</a>', a)
            seg = h[a:e].replace(oh, nh).replace(oi, ni).replace(ot, nt).replace(od, nd)
            h = h[:a] + seg + h[e:]
    if cc != 'en':
        h, k = KR_RE.subn('', h); st['kr'] += k
        if 'hlu-chips en' in h:
            h, k = EN_RE.subn(en_line, h); st['en'] += k
        local = cc not in ('us uk ca au nz ie sg za ng ph in ae'.split())
        cnt = recount(h)

        def tile(m):
            g = m.group(2)
            key = g if local else g + '#all'
            if key not in cnt:
                return m.group(0)
            return m.group(1) + str(cnt[key]) + m.group(3)
        h = TILE_I.sub(tile, h)
    open(p, 'w', encoding='utf-8').write(h)
    n += 1
print('hub unify pages:', n, '| Korea-only links removed:', st['kr'], '| English lists folded:', st['en'])
