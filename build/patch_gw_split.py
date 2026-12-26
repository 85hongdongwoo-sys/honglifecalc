#!/usr/bin/env python3
"""/ko/gw-pay·gw-overtime·gw-pension: 세 쪽이 같은 글(세 도구를 모두 담은 한 화면)이라 유사도 100%로 둘이 검색에서 빠지던 것.
쪽마다 자기 도구만 남기고, 그 쪽에만 있는 안내(봉급표 예상·연금 표)를 넣는다. 유사도 판정(patch_simgate) 앞에서 실행. (2026-12-26)
숫자는 쪽 안의 자료(T26 = 2026년 공무원보수규정 봉급표)와 계산식에서 뽑아 만든다."""
import os, re, sys, json
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
P = [('gw-pay', 'pay', 't-pay'), ('gw-overtime', 'ot', 't-ot'), ('gw-pension', 'pen', 't-pen')]
r100 = lambda x: int(x / 100 + .5) * 100
w = lambda n: format(int(n), ',')
LEDE = {'pay': '직급과 호봉을 고르면 2027년에 통장으로 들어올 월급을 달별로 보여줘요. 정근수당·명절휴가비·성과상여금이 나오는 달도 따로 계산해요.',
        'ot': '직급별 시간외근무 단가로 이번 달 평일·휴일·야간 초과근무수당이 얼마인지 계산해요.',
        'pen': '임용한 해와 퇴직할 해, 평균 소득을 넣으면 매달 받을 퇴직연금과 퇴직수당, 일찍 받을 때 줄어드는 금액을 알려줘요.'}
FOOT = {'ot': '<div><b>단가 기준</b> · 해당 직급 10호봉 봉급 × 지급률 × 1.5 ÷ 209시간. 2027년 값은 봉급이 3.9% 오른다고 보고 계산한 예상 단가예요.</div>',
        'pen': '<div><b>연금 기준</b> · 공무원연금법의 재직기간별 지급률과 연도별 기여율을 써요. 정확한 내 연금은 공무원연금공단 누리집 예상연금 조회에서 확인하세요.</div>'}


def table(head, rows, cap):
    return '<div class="gwt" style="overflow-x:auto"><table><caption style="text-align:left;font-size:14px;margin:0 0 6px">%s</caption><tr>%s</tr>%s</table></div>' % (
        cap, ''.join('<th%s>%s</th>' % ('' if i == 0 else ' class="n"', h) for i, h in enumerate(head)),
        ''.join('<tr>%s</tr>' % ''.join('<td%s>%s</td>' % ('' if i == 0 else ' class="n"', c) for i, c in enumerate(r)) for r in rows))


def guide_pay(g):
    a = lambda r, h: r100(g[r][h - 1] * 1.039)
    rows = [['%d' % h] + [w(a(r, h)) for r in ('9급', '8급', '7급', '6급')] for h in range(1, 31)]
    up = [[r, w(g[r][0]), w(a(r, 1)), '+' + w(a(r, 1) - g[r][0])] for r in ('9급', '8급', '7급', '6급')]
    return ('<h2>2027년 공무원 봉급표 예상 (일반직 9급~6급)</h2><p>아래 표는 2026년 일반직 봉급표에 2027년 봉급 인상률 3.9%를 곱하고 100원 단위로 맞춘 예상액이에요. '
            '수당과 세금은 빼고 순수한 월 봉급만 적었어요. 새 봉급표가 공무원보수규정으로 공표되면 그 숫자로 바꿔요. 저연차 봉급을 더 올리는 내용이 들어가면 1~5호봉은 표보다 높아질 수 있어요.</p>'
            + table(['호봉', '9급', '8급', '7급', '6급'], rows, '월 봉급 예상, 단위 원')
            + '<h3>1호봉은 얼마나 오르나요</h3>' + table(['직급', '2026년', '2027년 예상', '오르는 금액'], up, '1호봉 월 봉급, 단위 원')
            + '<h3>봉급표 금액과 통장에 찍히는 금액이 다른 까닭</h3><p>통장 금액에는 봉급 말고도 정액급식비, 직급보조비, 시간외근무수당이 더해지고 기여금 9%, 건강보험료, 소득세가 빠져요. '
            '1월과 7월에는 정근수당, 설과 추석에는 봉급의 60%인 명절휴가비가 붙어서 같은 호봉이라도 달마다 받는 돈이 달라요. 위 계산 칸은 이 달들을 나눠서 보여 줘요.</p>'
            '<h3>호봉은 언제 올라가나요</h3><p>호봉은 근무 1년마다 한 단계 올라요. 2027년에는 인상률 3.9%와 호봉 승급이 함께 반영되니, 내년 월급을 볼 때는 지금 호봉보다 한 단계 위를 고르세요. '
            '예를 들어 2026년에 9급 3호봉이던 사람이 4호봉이 되면 봉급은 {A}원에서 {B}원으로, 한 달에 {C}원 늘어나는 셈이에요.</p>'.replace('{A}', w(g['9급'][2])).replace('{B}', w(a('9급', 4))).replace('{C}', w(a('9급', 4) - g['9급'][2])))


R3 = {2016: 1.878, 2017: 1.856, 2018: 1.834, 2019: 1.812, 2020: 1.79, 2021: 1.78, 2022: 1.77, 2023: 1.76, 2024: 1.75, 2025: 1.74, 2026: 1.736, 2027: 1.732, 2028: 1.728, 2029: 1.724, 2030: 1.72, 2031: 1.716, 2032: 1.712, 2033: 1.708, 2034: 1.704}


def pen(years, B, A=5710000, s=2027):
    t = 0
    for i in range(years * 12):
        r = R3.get(s + i // 12, 1.7) / 100
        t += (.010 * (A + B) / 2 + (r - .010) * B) / 12 if i / 12 < 30 else r * B / 12
    return t


def guide_pen(_):
    rows = [['%d년' % y] + [w(round(pen(y, b) / 1000) * 1000) for b in (3500000, 4500000, 5500000)] for y in (10, 15, 20, 25, 30, 33)]
    early = [['%d년 일찍' % k if k else '제때', '%d%%' % (100 - 5 * k), w(1500000 * (100 - 5 * k) // 100)] for k in range(6)]
    allow = [['1년 이상 5년 미만', '6.5%'], ['5년 이상 10년 미만', '22.75%'], ['10년 이상 15년 미만', '29.25%'], ['15년 이상 20년 미만', '32.5%'], ['20년 이상', '39%']]
    return ('<h2>재직기간별 공무원연금 예상액</h2><p>2027년 1월에 임용된 사람이 퇴직할 때까지 평균 얼마를 벌었는지에 따라 매달 받을 연금을 어림한 표예요. 지금 돈의 가치로 본 세전 금액이고 '
            '전체 공무원 평균소득은 571만 원으로 놓았어요.</p>'
            + table(['재직기간', '평균 350만 원', '평균 450만 원', '평균 550만 원'], rows, '매달 받는 연금 예상, 단위 원')
            + '<p>10년을 채우지 못하고 그만두면 연금 대신 퇴직일시금을 한 번에 받아요. 소득이 평균보다 낮은 사람은 재분배 덕분에 낸 돈에 견줘 조금 더 받아요.</p>'
            '<h3>조기퇴직연금은 얼마나 깎이나요</h3>' + table(['받는 때', '받는 비율', '월 150만 원이라면'], early, '수급 나이보다 앞당길 때')
            + '<p>한번 줄어든 비율은 평생 이어져요. 당겨 받을지는 퇴직 뒤 다른 수입이 있는지, 얼마나 오래 받을지를 함께 보고 정하세요.</p>'
            '<h3>퇴직수당 지급비율</h3>' + table(['재직기간', '지급비율'], allow, '퇴직 직전 기준소득월액 × 재직연수에 곱하는 비율')
            + '<h3>받고 있는 연금은 해마다 어떻게 바뀌나요</h3><p>퇴직 뒤에 받는 연금은 재직자 봉급이 몇 % 올랐는지와 상관없이 전년도 전국소비자물가 변동률로 조정돼요. 그래서 봉급이 3.9% 오르는 해에도 연금 인상률은 다를 수 있어요. '
            '연간 물가가 발표되는 연말연초에 새 비율이 정해지고 1월분부터 반영돼요.</p>')


for f, k, sid in P:
    p = '%s/ko/%s.html' % (root, f)
    if not os.path.exists(p):
        print('gw_split: 없음', p); continue
    s = open(p, encoding='utf-8').read()
    if 'id="gw-guide"' in s or 'hl-gw-split' in s:
        print('gw_split: 이미', f); continue
    for _, k2, sid2 in P:  # 다른 두 도구의 칸 빼기
        if k2 != k:
            s, n = re.subn(r'(?:<!-- =====[^>]*-->\s*)?<section class="panel" id="%s"[^>]*>.*?</section>' % sid2, '', s, count=1, flags=re.S)
            assert n == 1, (f, sid2)
    a = "const $ = id => document.getElementById(id);"
    assert a in s, f
    # 이 쪽에 없는 칸은 화면에 붙지 않은 빈 칸으로 대신한다(계산 코드는 세 쪽이 같이 씀)
    s = s.replace(a, "/* hl-gw-split */ const _off={}; const $ = id => document.getElementById(id) || (_off[id] = _off[id] || document.createElement(/^(job|rank|hob|spouse|bonusGrade|oJob|oRank|oYear|oRate)$/.test(id)?'select':'input'));", 1)
    if k != 'pay':
        s = s.replace("fillRanks($('rank'),'gen');", "$('job').innerHTML='<option>gen</option>'; $('raise').value='3.9'; fillRanks($('rank'),'gen');", 1)
    if k != 'ot':
        s = s.replace("fillRanks($('oRank'),'gen');", "$('oJob').innerHTML='<option>gen</option>'; $('oYear').innerHTML='<option>2027</option>'; $('oRate').innerHTML='<option>auto</option>'; fillRanks($('oRank'),'gen');", 1)
    # 위쪽 단추는 다른 쪽을 새로 연다
    s, n = re.subn(r"document\.querySelectorAll\('\.tabs a'\)\.forEach\(a=>a\.addEventListener\('click'.*?\}\)\);\n", '', s, count=1, flags=re.S)
    assert n == 1, f
    s, n = re.subn(r"show\(window\.START_TAB \|\| .*?\);", "renderHelp('%s');" % k, s, count=1)
    assert n == 1, f
    # 도움말 자료도 자기 것만
    m = re.search(r"const HELP=\{\n(.*?)\n\};", s, re.S); assert m, f
    parts = re.split(r"\n (?=(?:ot|pen):\{)", '\n' + m.group(1).lstrip('\n')); mine = [x for x in parts if x.strip().startswith(k + ':{')]; assert len(mine) == 1, (f, len(parts))
    s = s[:m.start(1)] + mine[0].rstrip().rstrip(',') + s[m.end(1):]
    s = re.sub(r'(<p class="sub" id="lede">).*?(</p>)', lambda x: x.group(1) + LEDE[k] + x.group(2), s, count=1, flags=re.S)
    if k in FOOT:
        s = re.sub(r'<div><b>봉급표 기준</b>.*?</div>\s*<div><b>공제 기준</b>.*?</div>', FOOT[k], s, count=1, flags=re.S)
    g = {'pay': guide_pay, 'pen': guide_pen}.get(k)
    if g:
        t = json.loads(re.sub(r"'", '"', '{' + re.search(r"gen: \{(.*?)\n  \}", s, re.S).group(1) + '}'))
        s = s.replace('<section class="card help" id="help">', '<style>#gw-guide .gwt th,#gw-guide .gwt td{white-space:nowrap;font-size:14px}#gw-guide .gwt{margin:6px 0 14px}#gw-guide h2{word-break:keep-all}@media(max-width:480px){#gw-guide .gwt th,#gw-guide .gwt td{font-size:13px;padding-left:3px;padding-right:3px}}</style><section class="card" id="gw-guide">%s</section>\n<section class="card help" id="help">' % g(t), 1)
        assert 'id="gw-guide"' in s, f
    if k == 'pay':  # 사람들이 치는 말(봉급표·실수령액·얼마)로
        old = re.search(r'<title>(.*?)</title>', s).group(1)
        s = s.replace(old, '2027 공무원 봉급표·실수령액 | 9급~6급 호봉별 월급 얼마')
    s = re.sub(r'<meta name="robots" content="noindex,follow">\s*<meta name="hl-sim-hold" content="1">', '', s)
    open(p, 'w', encoding='utf-8').write(s)
    print('gw_split:', f)
