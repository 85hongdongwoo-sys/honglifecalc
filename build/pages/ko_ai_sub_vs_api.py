"""/ko/ai/ai-subscription-vs-api-calculator.html (2026-12-18) — 한국어 해요체.

계산식(원본 그대로, 맞음): 건당 API 비용 = (입력 토큰 × 입력 단가 + 출력 토큰 × 출력 단가) ÷ 1,000,000 (US$/100만 토큰),
월 API 비용 = 건당 비용 × 하루 메시지 × 사용 일수, 손익분기 하루 메시지 = 구독료 ÷ (건당 비용 × 일수).
고친 점 (입력 id ch, it, ot, dm, md, sp 유지):
  - 모델 목록·단가(PZ)를 오늘 공식 요금 페이지 기준으로 교체. 확인 못 한 모델(gpt-6-astra, gpt-6-sol, gpt-5.x, gpt-4.x,
    Gemini 3.5 Flash 등)은 뺐어요. calc 와 hlSteps 의 PZ 를 함께 바꿔요(같은 인덱스).
  - 새 입력 #fx (원/달러 환율, 선택). 0이 아니면 원화 환산 줄을 보여 줘요. 기본 1,400은 '가정'으로 표시.
  기본값 20건 / 3,000 / 800 / 30일 / Claude Sonnet 5.5 / US$20 → API 월 US$8.40 (Playwright #out 확인).
같은 계산(같은 PZ)을 쓰는 형제 페이지: /en/ai/ai-subscription-vs-api-calculator.html 하나뿐. 옛 단가가 '틀렸다'고
증명된 건 아니고(목록에서 빠졌을 뿐) 버그가 아니라서 패치 스크립트는 만들지 않음 — 보고서에 알림.

2026-12-18 확인 (WebFetch 가 돌려준 사본의 날짜를 괄호에 적음):
- OpenAI API Pricing (developers.openai.com/api/docs/pricing, 사본 2026-12-17): gpt-6.3-astra 8/40, gpt-6.2-sol 2/10,
  gpt-6.1-terra 1/5, gpt-6-luna 0.10/0.50, chat-latest 5/30 (US$/100만 토큰, Standard). 27만2천 입력 토큰 초과 시 Long 요금,
  Batch 50 %. 모델 페이지 gpt-6.3-astra(사본 2026-12-17): 8/0.40/40, 컨텍스트 1,050,000.
- Anthropic 요금 문서 platform.claude.com/docs/en/about-claude/pricing(.md) + claude.com/pricing(사본 2026-12-18):
  Fable 5.2 8/40, Opus 5.5 4/20, Sonnet 5.5 2/10, Haiku 5.5 0.10/0.50(10만 토큰 이하)·0.50/2.50(초과), Opus 5 5/25,
  Sonnet 5 2/10, Opus 4.8 5/25, Sonnet 4.6 3/15, Haiku 4.5 1/5. 4.7 이후 새 토크나이저는 같은 글에 약 30 % 더 많은 토큰.
  API 무료 체험 없음, 최소 충전 US$5. Batch 50 %. 구독: Pro 월 20(연간 결제 시 월 17), Max 100, Ultra 200, 세금 별도.
- API credits for Max, Ultra, Team (platform.claude.com): Max 월 US$100, Ultra 200, Pro 해당 없음, Claude Code 에는 못 씀.
- Claude 고객센터 11145838: Pro/Max/Ultra 로 Claude Code 사용, 앱과 한도 공유, ANTHROPIC_API_KEY 설정 시 API 요금.
- Google Gemini API pricing (ai.google.dev/gemini-api/docs/pricing, 사본 2026-10-27): gemini-4-argon 4/20 (12월 1일부터),
  gemini-3.8-flash·3.6-flash 0.75/3.75(2026-12-31까지) → 1.50/7.50(2027-01-01부터), 3.5-flash-lite 0.30/2.50,
  3.1-flash-lite 0.25/1.50, 3.1-pro-preview 2/12(20만 이하), 3-flash-preview 0.50/3, 2.5-pro 1.25/10(20만 이하),
  2.5-flash 0.30/2.50, 2.5-flash-lite 0.10/0.40. 무료 티어: 3.1 Pro Preview, 4 Argon 제외 대부분 있음.
- ChatGPT 요금(learn.chatgpt.com/docs/pricing, 사본 2026-12-17): Go 8, Plus 20, Pro 100/200/500 US$/월.
- OpenAI 도움말 20001626: Pro 100/200/500 에 월 API 크레딧 100/200/500, Plus 는 해당 없음.
- Google AI 구독 (gemini.google/subscriptions, 사본 2026-12-04): AI Plus 4.99, AI Pro 19.99, AI Ultra 99.99부터(199.99 등급).
- 부가가치세법 제53조의2 (law.go.kr): 국외사업자가 전자적 용역(소프트웨어, 클라우드 등) 공급 시 간편사업자등록·납부.
빠진 것(확인 못 함): 부가세 세율 숫자(10 %) — 조문 본문을 못 읽어 숫자는 쓰지 않음, 한국 원화 구독가,
한국어 글자↔토큰 비율(공식 수치 없음), ChatGPT 구독의 사용 한도 수치, gpt-5.x·gpt-4.x 등 옛 모델 단가, 오늘 환율.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/ko/ai/ai-subscription-vs-api-calculator.html'
CHK = '2026년 12월 18일'
FX = 1400  # 예시용 가정 환율 (원/US$) — 실제 환율 아님

# (라벨, 입력 단가, 출력 단가) — US$ / 100만 토큰
MODELS = [
    ('OpenAI gpt-6.3-astra', 8, 40),
    ('OpenAI gpt-6.2-sol', 2, 10),
    ('OpenAI gpt-6.1-terra', 1, 5),
    ('OpenAI gpt-6-luna', 0.1, 0.5),
    ('OpenAI chat-latest (ChatGPT에 쓰는 모델)', 5, 30),
    ('Anthropic Claude Fable 5.2', 8, 40),
    ('Anthropic Claude Opus 5.5', 4, 20),
    ('Anthropic Claude Sonnet 5.5', 2, 10),
    ('Anthropic Claude Haiku 5.5 (프롬프트 10만 토큰 이하)', 0.1, 0.5),
    ('Anthropic Claude Opus 5', 5, 25),
    ('Anthropic Claude Sonnet 5', 2, 10),
    ('Anthropic Claude Opus 4.8', 5, 25),
    ('Anthropic Claude Sonnet 4.6', 3, 15),
    ('Anthropic Claude Haiku 4.5', 1, 5),
    ('Google Gemini 4 Argon', 4, 20),
    ('Google Gemini 3.8 Flash (12월 31일까지 할인가)', 0.75, 3.75),
    ('Google Gemini 3.8 Flash (2027년 1월부터)', 1.5, 7.5),
    ('Google Gemini 3.6 Flash (12월 31일까지 할인가)', 0.75, 3.75),
    ('Google Gemini 3.5 Flash-Lite', 0.3, 2.5),
    ('Google Gemini 3.1 Pro Preview (20만 토큰 이하)', 2, 12),
    ('Google Gemini 3.1 Flash-Lite', 0.25, 1.5),
    ('Google Gemini 3 Flash Preview', 0.5, 3),
    ('Google Gemini 2.5 Pro (20만 토큰 이하)', 1.25, 10),
    ('Google Gemini 2.5 Flash', 0.3, 2.5),
    ('Google Gemini 2.5 Flash-Lite', 0.1, 0.4),
]
DEF = 7  # Sonnet 5.5
IDX = {m[0]: i for i, m in enumerate(MODELS)}


def jnum(x):
    return str(int(x)) if float(x).is_integer() else repr(x)


PZ_NEW = '[' + ', '.join(f'[{jnum(a)}, {jnum(b)}]' for _, a, b in MODELS) + ']'
PZ_OLD = ('[[10, 50], [2, 10], [1, 5], [2, 10], [0.1, 0.5], [4, 20], [2, 12], [0.2, 1.2], [5, 30], [2.5, 15], [0.75, 4.5], '
          '[0.2, 1.25], [0.25, 2], [0.05, 0.4], [2, 8], [0.4, 1.6], [0.15, 0.6], [8, 40], [8, 40], [4, 20], [2, 10], [0.1, 0.5], '
          '[5, 25], [2, 10], [5, 25], [3, 15], [1, 5], [1.5, 7.5], [1.5, 9], [0.3, 2.5], [2, 12], [0.25, 1.5], [0.5, 3], '
          '[1.25, 10], [0.3, 2.5], [0.1, 0.4]]')


def api(ch=20, it=3000, ot=800, dm=30, md=DEF, sp=20):
    a, b = MODELS[md][1], MODELS[md][2]
    pc = (it * a + ot * b) / 1e6
    mo = pc * ch * dm
    be = sp / (pc * dm) if pc > 0 else float('nan')
    return dict(pc=pc, mo=mo, be=be, tok=(it + ot) * ch * dm / 1e6, cheaper='API' if mo < sp else '구독')


def q(x, d=2):
    return Decimal(repr(x)).quantize(Decimal('1') if d == 0 else Decimal('1.' + '0' * d), ROUND_HALF_UP)


def usd(x, d=2): return f'US${q(x, d):,}'
def krw(x): return f'{q(x * FX, 0):,}원'
def n0(x): return f'{q(x, 0):,}'


D = api()

# ---------- 표: API 단가 ----------
T_PRICE = table(['모델', '입력 (100만 토큰당)', '출력 (100만 토큰당)', '기본 사용량*일 때 월 비용'],
                [[m[0], usd(m[1]), usd(m[2]), usd(api(md=i)['mo'])] for i, m in enumerate(MODELS)])

# ---------- 표: 손익분기 ----------
BE_M = ['OpenAI gpt-6.3-astra', 'OpenAI gpt-6.2-sol', 'OpenAI chat-latest (ChatGPT에 쓰는 모델)', 'Anthropic Claude Opus 5.5',
        'Anthropic Claude Sonnet 5.5', 'Anthropic Claude Haiku 5.5 (프롬프트 10만 토큰 이하)', 'Google Gemini 4 Argon',
        'Google Gemini 3.8 Flash (2027년 1월부터)', 'Google Gemini 2.5 Flash']
T_BE = table(['모델', '1건 비용', '월 US$20과 같아지는 하루 메시지', '월 US$100과 같아지는 하루 메시지'],
             [[k, usd(api(md=IDX[k])['pc'], 4), n0(api(md=IDX[k])['be']) + '건', n0(api(md=IDX[k], sp=100)['be']) + '건'] for k in BE_M])

# ---------- 예시 ----------
E1 = api(5, 1500, 500, 30, IDX['OpenAI gpt-6.2-sol'], 20)          # 가벼운 사용
E2 = D                                                                 # 기본값
E3 = api(60, 20000, 1500, 30, IDX['Anthropic Claude Opus 5.5'], 100)  # 긴 대화, 코딩
E3s = api(60, 20000, 1500, 30, IDX['Anthropic Claude Sonnet 5.5'], 100)
E4a = api(30, 4000, 1000, 30, IDX['Google Gemini 3.8 Flash (12월 31일까지 할인가)'], 19.99)
E4b = api(30, 4000, 1000, 30, IDX['Google Gemini 3.8 Flash (2027년 1월부터)'], 19.99)
E5 = api(40, 8000, 1200, 22, IDX['OpenAI gpt-6.3-astra'], 20)        # 평일만, 비싼 모델
E6 = api(200, 2000, 300, 30, IDX['Anthropic Claude Haiku 5.5 (프롬프트 10만 토큰 이하)'], 20)  # 자동 분류
# 대화가 길어질 때: 입력 토큰 3,000 → 30,000
L1 = api(20, 30000, 800, 30, DEF, 20)

T_EX = table(['상황', '입력 조건', 'API 월 비용', '원화(1,400원 가정)', '비교 구독', '더 싼 쪽'], [
    ['가끔 묻는 직장인', '하루 5건 · 입력 1,500 · 출력 500 · gpt-6.2-sol', usd(E1['mo']), krw(E1['mo']), 'Plus US$20', E1['cheaper']],
    ['계산기 기본값', '하루 20건 · 3,000 · 800 · Sonnet 5.5', usd(E2['mo']), krw(E2['mo']), 'Claude Pro US$20', E2['cheaper']],
    ['긴 대화로 코딩', '하루 60건 · 20,000 · 1,500 · Opus 5.5', usd(E3['mo']), krw(E3['mo']), 'Claude Max US$100', E3['cheaper']],
    ['같은 사용, 모델만 Sonnet 5.5', '하루 60건 · 20,000 · 1,500', usd(E3s['mo']), krw(E3s['mo']), 'Claude Max US$100', E3s['cheaper']],
    ['Gemini 3.8 Flash, 12월 할인가', '하루 30건 · 4,000 · 1,000', usd(E4a['mo']), krw(E4a['mo']), 'Google AI Pro US$19.99', E4a['cheaper']],
    ['같은 사용, 2027년 정가', '하루 30건 · 4,000 · 1,000', usd(E4b['mo']), krw(E4b['mo']), 'Google AI Pro US$19.99', E4b['cheaper']],
    ['평일만 쓰는 기획자', '하루 40건 × 22일 · 8,000 · 1,200 · gpt-6.3-astra', usd(E5['mo']), krw(E5['mo']), 'Plus US$20', E5['cheaper']],
    ['메일 자동 분류', '하루 200건 · 2,000 · 300 · Haiku 5.5', usd(E6['mo']), krw(E6['mo']), '구독 US$20', E6['cheaper']],
])

SUBS = table(['서비스', '요금제', '월 요금 (US$)', '메모'], [
    ['ChatGPT', 'Free / Go / Plus', '0 / 8 / 20', 'Plus에는 API 크레딧이 없어요'],
    ['ChatGPT', 'Pro 100 / Pro 200 / Pro 500', '100 / 200 / 500', '요금과 같은 금액의 월 API 크레딧(조건 있음)'],
    ['Claude', 'Free / Pro', '0 / 20 (연간 결제 시 월 17)', 'Pro로 Claude Code 사용 가능, API 크레딧 없음'],
    ['Claude', 'Max / Ultra', '100 / 200', '월 API 크레딧 US$100 / US$200 (Claude Code에는 못 씀)'],
    ['Google', 'AI Plus / AI Pro', '4.99 / 19.99', '미국 기준 가격'],
    ['Google', 'AI Ultra', '99.99부터 (199.99 등급도 있음)', '미국 기준 가격'],
])

form = ('<form class="card" id="form" onsubmit="return false"><h2>입력값</h2><style>#out .kv>div,#out .big b{overflow-wrap:anywhere}</style>'
        '<label class="f"><span>하루에 보내는 메시지 수</span><input id="ch" inputmode="decimal" value="20"></label>'
        '<label class="f"><span>메시지당 입력 토큰</span><input id="it" inputmode="decimal" value="3000"><small>내 메시지 + 앱이 매번 다시 보내는 이전 대화. 대화가 길어지면 빠르게 늘어요</small></label>'
        '<label class="f"><span>답변당 출력 토큰</span><input id="ot" inputmode="decimal" value="800"></label>'
        '<label class="f"><span>한 달 사용 일수</span><input id="dm" inputmode="decimal" value="30"></label>'
        '<label class="f"><span>API 모델</span><select id="md">'
        + ''.join(f'<option value="{i}"{" selected" if i == DEF else ""}>{m[0]}</option>' for i, m in enumerate(MODELS))
        + f'</select><small>API 정가(표준 처리, 할인·캐시 제외)는 {CHK} 각 회사 공식 요금 페이지에서 확인했어요</small></label>'
        '<label class="f"><span>구독 가격 (월 US$)</span><input id="sp" inputmode="decimal" value="20"><small>ChatGPT Plus·Claude Pro는 20, Google AI Pro는 19.99, Claude Max는 100</small></label>'
        '<label class="f"><span>원/달러 환율 (선택)</span><input id="fx" inputmode="decimal" value="1400"><small>예시용 가정값이에요. 카드 명세서나 은행 고시 환율로 바꿔 넣으세요. 0이면 원화 환산을 숨겨요</small></label>'
        '</form>')

calc = ('function calc(){const ch=val("ch");const it=val("it");const ot=val("ot");const dm=val("dm");const md=val("md");const sp=val("sp");'
        'if([ch,it,ot,dm,md,sp].some(isNaN))return big(TX.fill,"—");const fx=$("fx")?(val("fx")||0):0;const PZ=' + PZ_OLD + ';'
        'if(ch<0||it<0||ot<0)return big("메시지 수와 토큰은 음수일 수 없어요","—");if(dm<=0||dm>31)return big("한 달 사용 일수는 1~31일이어야 해요","—");'
        'if(sp<0)return big("구독 가격은 음수일 수 없어요","—");if(fx<0)return big("환율은 음수일 수 없어요","—");'
        'const mz=PZ[md]||PZ[0],pc=(it*mz[0]+ot*mz[1])/1e6,mo=pc*ch*dm,W=x=>fx>0?" (약 "+F["n0"](x*fx)+"원)":"";'
        'return big("API 월 비용 (US$)",F["n"](mo),fx>0?"약 "+F["n0"](mo*fx)+"원 · 환율 "+F["n0"](fx)+"원 기준":"")'
        '+kv([["구독 월 비용 (US$)",F["n"](sp)+W(sp),""],["나에게 더 싼 쪽",F["s"](mo<sp?"API (쓴 만큼 결제)":"구독"),"t"],'
        '["차이 (US$)",F["n"](Math.abs(sp-mo))+W(Math.abs(sp-mo)),""],'
        '["두 비용이 같아지는 하루 메시지 수",F["n0"](pc>0?sp/(pc*dm):NaN),""],["메시지 1건당 API 비용 (US$)",F["g4"](pc),""],'
        '["월 토큰 수 (백만)",F["n"]((it+ot)*ch*dm/1e6),""]])}')

ART = f'''<h2 id="answer">한 달 US$20 구독, API로 쓰면 얼마일까요?</h2>
<p>이 계산기 기본값(하루 20번 질문, 질문 한 번에 입력 3,000토큰·답변 800토큰, 30일)을 Claude Sonnet 5.5 API로 돌리면 한 달 <b>{usd(D['mo'])}</b>예요. 1달러를 1,400원으로 가정하면 약 {krw(D['mo'])}이에요. 같은 회사의 Claude Pro 구독은 월 US$20이니, 이 정도 쓰는 사람은 API가 절반 이하로 싸요.</p>
<p>반대로 하루 질문이 <b>{n0(D['be'])}번</b>을 넘으면 구독이 더 싸져요. 대화가 길어져 한 번에 보내는 입력이 3만 토큰이 되면, 하루 20번만 써도 월 {usd(L1['mo'])}로 구독보다 비싸요. 결국 "몇 번 묻느냐"보다 "대화를 얼마나 길게 끌고 가느냐"가 승부를 가르는 경우가 많아요.</p>
<p>여기서 API는 개발자용 창구예요. 앱 대신 프로그램이나 다른 앱에서 AI를 불러 쓰고, 쓴 양만큼 달러로 결제해요. 구독은 정해진 월 요금을 내고 회사 앱(웹, 모바일, 데스크톱)을 쓰는 방식이고, 대신 사용 한도가 있어요.</p>

<h2 id="api-price">ChatGPT·Claude·Gemini API 요금 (2026년 12월)</h2>
<p>API 요금은 100만 토큰 단위로 매겨요. 입력(내가 보내는 글)과 출력(AI가 쓰는 답)의 값이 따로 있고, 출력이 대략 4~8배 비싸요. 아래 표는 {CHK} 세 회사 공식 요금 페이지에서 확인한 표준 단가예요. 오른쪽 칸은 계산기 기본 사용량(하루 20건 × 30일, 입력 3,000·출력 800토큰)을 그대로 넣은 결과예요.</p>
<div id="api-tabelle">{T_PRICE}</div>
<p class="note">* 하루 20건, 입력 3,000토큰, 출력 800토큰, 30일. 이 계산기의 식으로 계산. 할인(배치 50 %, 프롬프트 캐시)과 세금은 빠져 있어요.</p>
<p>표를 보면 같은 회사 안에서도 가격 차이가 80배까지 나요. gpt-6-luna나 Claude Haiku 5.5처럼 작은 모델은 한 달 내내 써도 1달러가 안 되는 경우가 많고, gpt-6.3-astra나 Claude Fable 5.2 같은 최상위 모델은 같은 사용량에서 10달러를 넘겨요. "chatgpt api 요금"을 찾는다면 먼저 어떤 모델을 쓸지부터 정하세요. 요금의 대부분이 모델 선택에서 갈려요.</p>
<p>몇 가지 조건이 붙는 모델도 있어요. Claude Haiku 5.5는 한 번에 보내는 입력이 10만 토큰을 넘으면 단가가 입력 US$0.50, 출력 US$2.50으로 올라가요. Gemini 3.1 Pro Preview와 2.5 Pro는 20만 토큰을 넘는 요청에 더 높은 단가가 붙고, OpenAI는 입력이 27만 2천 토큰을 넘는 요청에 별도의 긴 문맥 요금을 매겨요. 보통 채팅이라면 이 선까지 갈 일은 드물어요.</p>
<p>Gemini 3.8 Flash와 3.6 Flash는 2026년 12월 31일까지 할인가(입력 US$0.75, 출력 US$3.75)이고, 2027년 1월 1일부터 정가(US$1.50, US$7.50)로 두 배가 돼요. 계산기 목록에 두 가지를 모두 넣어 뒀으니, 내년 예산을 잡을 땐 "2027년 1월부터" 항목을 고르세요.</p>

<h2 id="subscription">구독 요금제는 얼마예요?</h2>
<p>구독 가격은 공식 페이지에 달러로 나와 있어요. 한국에서 결제하면 원화 금액과 세금이 붙은 금액이 결제 화면에 따로 나오니, 정확한 원화 금액은 결제 직전 화면에서 확인하세요.</p>
{SUBS}
<p class="note">ChatGPT·Claude는 공식 요금 안내, Google은 gemini.google 구독 페이지(미국 가격) 기준. Claude 요금은 세금 별도라고 적혀 있어요.</p>
<p>ChatGPT Plus와 Claude Pro, Google AI Pro가 모두 월 20달러 언저리라서 비교의 기준선이 돼요. 계산기의 "구독 가격" 칸에 20을 넣으면 세 서비스 어느 쪽이든 대략 맞아요. Max나 Pro 100 같은 상위 요금제와 비교하려면 100이나 200을 넣으세요.</p>

<h2 id="token">토큰이 뭐예요? 한글은 몇 토큰?</h2>
<p>토큰은 AI가 글을 잘라 읽는 단위예요. 단어 하나가 한 토큰일 때도 있고, 한 단어가 여러 토큰으로 쪼개질 때도 있어요. API 요금은 글자 수가 아니라 이 토큰 수로 매겨요.</p>
<p>한국어 한 글자가 몇 토큰인지는 회사들이 공식 숫자로 밝히지 않아요. Anthropic 문서는 같은 글이라도 모델의 토크나이저(글을 토큰으로 자르는 규칙), 언어, 내용 종류에 따라 토큰 수가 달라진다고만 적어요. 오히려 Claude 4.7 이후 모델은 새 토크나이저 때문에 같은 글이 예전 모델보다 <b>약 30 %</b> 더 많은 토큰이 된다고 밝혔어요. 그래서 "한글 1,000자 = 몇 토큰" 같은 표는 일부러 넣지 않았어요. 내 글이 몇 토큰인지 궁금하면 <a href="/ko/ai/ai-text-to-tokens-estimator.html">텍스트 토큰 추정 계산기</a>로 대략 보고, 정확한 수는 각 회사의 토큰 세기 기능(Claude의 token counting 등)이나 API 응답에 찍히는 사용량으로 확인하세요.</p>
<p>입력 토큰이 생각보다 많은 이유도 알아 두면 좋아요. 채팅 앱은 새 질문을 보낼 때마다 앞의 대화를 통째로 다시 보내요. 그래서 열 번째 질문은 내가 친 한 줄이 아니라 앞의 아홉 번 대화가 다 입력으로 잡혀요. 계산기의 "메시지당 입력 토큰" 기본값 3,000은 짧은 대화 몇 번을 이어 간 정도예요. 긴 문서를 붙여 넣거나 한 대화를 수십 번 이어 가면 1만~3만 토큰도 금방이에요.</p>

<h2 id="examples">사용 패턴별 계산 예시 8가지</h2>
<p>모두 이 페이지 계산기와 같은 식으로 계산했어요. 원화는 1달러 = 1,400원이라는 <b>가정</b>으로 바꾼 값이고, 실제 결제 금액은 카드사 환율과 세금에 따라 달라요.</p>
<div id="ex-tabelle">{T_EX}</div>
<h3>가끔 묻는 사람은 API가 압도적으로 싸요</h3>
<p>하루 5번, 짧게 묻고 답을 받는 직장인이 gpt-6.2-sol을 쓰면 한 달 {usd(E1['mo'])}예요. 원화로 {krw(E1['mo'])} 정도라 Plus 요금의 일부만 내는 셈이에요. 다만 API는 앱이 아니라서, API 키를 넣어 쓸 수 있는 채팅 프로그램을 따로 준비해야 해요. 이 번거로움이 싫다면 무료 요금제나 월 US$8인 ChatGPT Go를 먼저 써 보는 쪽이 현실적이에요.</p>
<h3>긴 대화로 코딩하면 구독이 이겨요</h3>
<p>하루 60번, 한 번에 2만 토큰씩 코드와 대화를 보내는 개발자가 Claude Opus 5.5 API를 쓰면 월 {usd(E3['mo'])}, 약 {krw(E3['mo'])}이에요. 월 US$100인 Claude Max보다 비싸요. 모델만 Sonnet 5.5로 바꾸면 {usd(E3s['mo'])}로 내려가지만 그래도 Max와 비슷한 수준이에요. 이렇게 많이 쓰는 사람에게는 구독 쪽이 마음 편해요. 한도에 걸릴 수는 있지만 요금이 갑자기 튀지는 않으니까요.</p>
<h3>할인 기간이 끝나면 두 배</h3>
<p>Gemini 3.8 Flash로 하루 30번(입력 4,000·출력 1,000토큰) 쓰면 12월 할인가로는 월 {usd(E4a['mo'])}, 2027년 1월 정가로는 {usd(E4b['mo'])}예요. 두 경우 모두 Google AI Pro(US$19.99)보다 싸지만, 단가가 두 배가 되면 손익분기 메시지 수는 절반이 돼요. 할인가 기준으로 예산을 짜 두면 1월 청구서에서 놀랄 수 있어요.</p>
<h3>평일만 쓰면 일수를 줄이세요</h3>
<p>평일 22일만 하루 40번, gpt-6.3-astra로 문서를 다듬는 기획자는 월 {usd(E5['mo'])}이에요. 사용 일수를 30에서 22로 바꾸는 것만으로도 결과가 약 4분의 1 줄어요. 계산기의 "한 달 사용 일수"를 실제로 쓰는 날수로 넣는 게 좋아요.</p>
<h3>자동화는 처음부터 API 몫이에요</h3>
<p>하루 200통의 메일을 분류하는 작업을 Claude Haiku 5.5로 돌리면 월 {usd(E6['mo'])}이에요. 이런 일은 사람이 채팅 창에 붙여 넣는 구독으로는 할 수 없으니 비교 자체가 의미 없어요. 작은 모델로 충분한 반복 작업이라면 API가 맞아요.</p>

<h2 id="breakeven">손익분기: 하루 몇 번부터 구독이 이득일까요?</h2>
<p>계산기 기본 사용량(입력 3,000·출력 800토큰, 30일)에서 API 비용이 구독료와 같아지는 하루 메시지 수예요. 이 수보다 적게 쓰면 API가, 많이 쓰면 구독이 싸요.</p>
<div id="be-tabelle">{T_BE}</div>
<p class="note">손익분기 = 구독료 ÷ (1건 비용 × 30일). 1건 비용 = (3,000 × 입력 단가 + 800 × 출력 단가) ÷ 1,000,000.</p>
<p>Sonnet 5.5로 하루 {n0(D['be'])}번이면 US$20과 같아져요. 9시간 근무 내내 10분 남짓마다 한 번씩 묻는 정도예요. 작은 모델은 손익분기가 수백~수천 번이라 사실상 구독이 이길 수 없고, 최상위 모델은 하루 열몇 번이면 구독 요금을 넘어요.</p>

<h2 id="plus-api">ChatGPT Plus를 쓰면 API 요금도 포함되나요?</h2>
<p>아니요. ChatGPT 구독과 OpenAI API는 결제가 따로예요. OpenAI 도움말에 따르면 월 API 크레딧을 주는 요금제는 Pro 100, Pro 200, Pro 500(요금과 같은 금액 US$100·200·500)과 Business이고, Plus는 해당되지 않아요. 크레딧은 구독 7일 뒤부터 신청할 수 있고, 남은 크레딧은 다음 달로 넘어가지 않아요.</p>
<p>Claude도 비슷해요. Max는 월 US$100, Ultra는 월 US$200의 API 크레딧을 주지만 Pro는 해당되지 않아요. 이 크레딧은 Claude API와 콘솔 플레이그라운드 등에 쓰고, Claude Code나 앱의 추가 사용량에는 쓸 수 없어요. Pro 100이나 Max를 이미 쓰고 있다면 API로 하는 작은 실험은 사실상 공짜로 해 볼 수 있다는 뜻이에요.</p>

<h2 id="claude-code">Claude Code는 API 요금으로 내야 하나요?</h2>
<p>꼭 그렇지는 않아요. Claude 고객센터 안내에 따르면 Pro, Max, Ultra 구독으로 Claude Code를 쓸 수 있고, 앱에서 쓴 양과 Claude Code에서 쓴 양이 같은 사용 한도를 나눠 써요. 컴퓨터에 ANTHROPIC_API_KEY 환경 변수를 설정해 두면 Claude Code는 구독 대신 그 키를 써서 API 요금으로 결제돼요. 구독으로 쓰려던 사람이 이 변수를 지우지 않아 청구서를 받는 일이 생기니 확인해 두세요.</p>
<p>그럼 claude code api 요금은 얼마일까요? 위 API 표의 단가와 같아요. 코딩은 파일 내용이 입력으로 계속 들어가서 입력 토큰이 크게 늘어요. 하루 종일 Claude Code를 켜 두는 사람이라면 위의 "긴 대화로 코딩" 예시처럼 구독이 더 싼 경우가 많아요. 하루 몇 번 작은 수정만 시키는 정도라면 API가 쌀 수 있어요.</p>

<h2 id="check">API 요금 확인과 결제는 어떻게 하나요?</h2>
<p>API를 쓰려면 각 회사 개발자 콘솔에서 API 키(내 계정으로 API를 부르는 비밀번호 같은 문자열)를 만들고 결제 수단을 등록해요. Claude API는 무료 체험이나 가입 크레딧이 없고, 최소 US$5부터 충전해 쓰는 방식이에요. Gemini API는 많은 모델에 무료 티어가 있어 가볍게 시험해 보기 좋아요. 다만 3.1 Pro Preview와 Gemini 4 Argon은 무료 티어가 없어요.</p>
<p>chatgpt api 요금 확인은 OpenAI 플랫폼의 사용량 화면에서, Claude는 Claude Console에서 할 수 있어요. 처음 쓸 때는 월 사용 한도(예산 알림)를 꼭 걸어 두세요. API 키가 유출되면 다른 사람이 내 돈으로 AI를 쓰게 되니, 키를 깃허브나 블로그에 올리지 않는 것도 중요해요.</p>

<h2 id="tax">세금과 환율은 어떻게 봐야 하나요?</h2>
<p>공식 요금표의 숫자는 모두 달러이고 세금이 빠진 가격이에요(Claude 요금 페이지에 세금 별도라고 적혀 있어요). 부가가치세법 제53조의2는 해외 회사가 한국에 소프트웨어나 클라우드 같은 전자적 용역을 팔 때 간편사업자등록을 하고 부가가치세를 내도록 정하고 있어요. 그래서 한국 카드로 결제하면 청구 금액에 세금이 더해져 나올 수 있어요. 정확한 세금은 결제 화면과 영수증에서 확인하세요.</p>
<p>환율은 계산기 맨 아래 칸에 직접 넣으면 돼요. 기본값 1,400원은 예시를 보여 주려는 가정값이지 오늘 환율이 아니에요. 해외 결제는 카드사 환율과 해외 이용 수수료가 붙어서 은행 고시 환율보다 조금 더 나오는 경우가 많아요.</p>

<h2 id="choose">이럴 땐 구독, 이럴 땐 API</h2>
<p>제 생각은 이래요. 하루 몇 번 묻고, 앱 하나만 쓰고, 설정이 귀찮다면 구독(또는 무료 요금제)이 나아요. 이미지 생성, 파일 업로드, 음성 대화 같은 부가 기능을 많이 쓰는 사람도 구독 쪽이 편해요. 이 계산기는 글 토큰만 계산해서 그런 기능의 값은 빠져 있거든요.</p>
<p>반대로 여러 회사의 모델을 번갈아 쓰고 싶거나, 업무 자동화처럼 반복 작업을 돌리거나, 한 달에 며칠만 몰아서 쓰는 사람은 API가 맞아요. 한 가지 더: 구독은 한도에 걸리면 기다려야 하고, API는 한도 대신 요금이 늘어나요. 시간이 중요한지 돈이 중요한지에 따라 고르면 돼요.</p>
<p>가장 확실한 방법은 한 달만 API를 써 보고 실제 청구서를 보는 거예요. 콘솔의 사용량 화면에 입력·출력 토큰이 따로 찍히니, 그 숫자를 이 계산기에 넣으면 다음 달 예상이 꽤 정확해져요.</p>
'''

FAQ = [
    ('ChatGPT API 요금은 얼마예요?',
     '2026년 12월 기준 표준 단가(100만 토큰당)는 gpt-6.3-astra 입력 US$8·출력 US$40, gpt-6.2-sol US$2·US$10, gpt-6.1-terra US$1·US$5, gpt-6-luna US$0.10·US$0.50이에요. 배치 처리는 50 % 할인돼요.'),
    ('Claude API 요금제는 어떻게 되나요?',
     '월정액이 아니라 쓴 만큼 내는 방식이에요. Opus 5.5는 입력 US$4·출력 US$20, Sonnet 5.5는 US$2·US$10, Haiku 5.5는 US$0.10·US$0.50(프롬프트 10만 토큰 이하)이에요. 최소 US$5부터 충전해서 써요.'),
    ('ChatGPT Plus를 결제하면 API도 쓸 수 있나요?',
     '아니요. Plus와 API는 결제가 따로예요. 월 API 크레딧이 들어 있는 건 Pro 100·200·500과 Business 요금제예요.'),
    ('Claude Code를 API로 쓰면 요금이 얼마예요?',
     'API 키로 쓰면 일반 Claude API 단가와 같아요. Pro, Max, Ultra 구독으로도 Claude Code를 쓸 수 있고, ANTHROPIC_API_KEY가 설정돼 있으면 구독 대신 API 요금으로 결제돼요.'),
    ('하루 몇 번 쓰면 구독이 더 싸요?',
     f'입력 3,000·출력 800토큰 기준으로 Claude Sonnet 5.5는 하루 약 {n0(D["be"])}번부터 월 US$20 구독이 더 싸요. 모델이 비쌀수록 이 숫자는 작아져요.'),
    ('한글은 영어보다 토큰이 많이 드나요?',
     '토큰 수는 모델의 토크나이저와 언어에 따라 달라요. 회사들이 한국어 비율을 공식 숫자로 밝히지 않으니, 토큰 세기 기능이나 API 사용량 기록으로 직접 확인하는 게 정확해요.'),
    ('가볍게 쓰는 사람은 API가 더 싼가요?',
     f'대체로 그래요. 하루 5번 짧게 묻는 정도면 gpt-6.2-sol로 한 달 {usd(E1["mo"])}예요. 대신 API 키를 넣어 쓸 프로그램을 따로 준비해야 해요.'),
    ('Gemini API는 무료로 쓸 수 있나요?',
     '많은 Gemini 모델에 무료 티어가 있어요. 3.1 Pro Preview와 Gemini 4 Argon은 무료 티어가 없어요. 유료로 쓰면 3.8 Flash는 2026년 12월 31일까지 입력 US$0.75·출력 US$3.75, 2027년부터 US$1.50·US$7.50이에요.'),
    ('API 요금에 부가세가 붙나요?',
     '공식 요금표는 세금 별도 가격이에요. 해외 회사가 한국에 파는 전자적 용역은 부가가치세법 제53조의2에 따라 부가가치세 대상이라, 결제 금액에 세금이 더해질 수 있어요. 결제 화면에서 확인하세요.'),
    ('이 계산기에 빠진 비용은 뭐예요?',
     '프롬프트 캐시 할인, 배치 할인, 웹 검색·이미지·음성 같은 도구 비용, 세금, 카드 해외 결제 수수료는 넣지 않았어요. 글 토큰만 계산한 추정치예요.'),
]

SRC = (f'<p class="note">출처({CHK} 확인): '
       '<a href="https://developers.openai.com/api/docs/pricing" rel="nofollow">OpenAI API Pricing</a>; '
       '<a href="https://learn.chatgpt.com/docs/pricing" rel="nofollow">ChatGPT 요금제</a>; '
       '<a href="https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions" rel="nofollow">OpenAI – ChatGPT 구독의 API 크레딧</a>; '
       '<a href="https://platform.claude.com/docs/en/about-claude/pricing" rel="nofollow">Anthropic – Claude API 요금</a>; '
       '<a href="https://claude.com/pricing" rel="nofollow">Claude 요금제</a>; '
       '<a href="https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers" rel="nofollow">Anthropic – Max·Ultra·Team API 크레딧</a>; '
       '<a href="https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan" rel="nofollow">Claude 고객센터 – 구독으로 Claude Code 쓰기</a>; '
       '<a href="https://ai.google.dev/gemini-api/docs/pricing" rel="nofollow">Google – Gemini API 요금</a>; '
       '<a href="https://gemini.google/subscriptions/" rel="nofollow">Google AI 구독</a>; '
       '<a href="https://www.law.go.kr/lsLawLinkInfo.do?lsJoLnkSeq=900330478&amp;chrClsCd=010202" rel="nofollow">국가법령정보센터 – 부가가치세법 제53조의2</a>. '
       '예시는 이 계산기의 식으로 계산했고, 원화는 1달러 = 1,400원 가정이에요. 가격은 자주 바뀌니 결제 전 공식 페이지를 다시 확인하세요. 참고용 추정치이며 재무 조언이 아니에요.</p>')

ART += '<h2 id="faq" style="margin-top:22px">자주 묻는 질문</h2>' + ''.join(f'<h3>{a}</h3><p>{b}</p>' for a, b in FAQ) + SRC

TITLE = 'ChatGPT·Claude API 요금 vs 구독 비교 계산기 (2026년 12월)'
DESC = 'ChatGPT·Claude·Gemini API 요금(100만 토큰당)과 Plus·Pro·Max 구독을 비교해요. 기본 사용량이면 Sonnet 5.5 API 월 US$8.40, 하루 48건부터 구독이 유리해요.'

if __name__ == '__main__':
    import re
    out = build(P, TITLE, DESC, ART, FAQ, form=form)
    s = open(out, encoding='utf-8').read()
    # calc 교체 (원본엔 calc 뒤에 빈 줄이 없어서 enrich_lib 의 calc 교체 대신 직접 바꿔요)
    i = s.index('function calc(){')
    j = s.index('\nfunction hlSteps', i)
    s = s[:i] + calc + s[j:]
    assert s.count(PZ_OLD) == 2, s.count(PZ_OLD)
    s = s.replace(PZ_OLD, PZ_NEW)
    assert PZ_OLD not in s and s.count(PZ_NEW) == 2
    open(out, 'w', encoding='utf-8').write(s)
    add_top(out, [('작성', 'Hong Life 계산기'), ('확인', CHK), ('출처', 'OpenAI, Anthropic, Google 공식 요금 페이지')],
            [('form', '계산기'), ('answer', '구독 vs API 한눈에'), ('api-price', 'API 요금표'), ('subscription', '구독 요금제'),
             ('token', '토큰과 한글'), ('examples', '계산 예시 8가지'), ('breakeven', '손익분기'), ('plus-api', 'Plus와 API'),
             ('claude-code', 'Claude Code 요금'), ('check', '요금 확인·결제'), ('tax', '세금과 환율'), ('choose', '어떤 걸 고를까'),
             ('faq', '자주 묻는 질문')],
            toc_title='이 페이지에서', views=('#api-tabelle', 'ko'))
    print(out)
    print('default', D, 'E3', E3, 'L1', L1)
