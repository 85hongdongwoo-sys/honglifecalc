"""/ko/sci-calc.html 새로 만들기 — 온라인 공학용 계산기 (카시오 fx-991 스타일 자판 + 수식 미리보기 + 변수·기록·공식집 + 방정식·연립·통계·진법).
엔진: math.js 12.4.1, 수식 표시: KaTeX 0.16.9 (둘 다 jsDelivr). 원본 머리·바닥(분석·광고·메뉴)은 기존 배포본 것을 그대로 쓴다.
결과: overlay/ko/sci-calc.html"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from enrich_lib import ORIG, OUT

URL = 'https://honglifecalc.com/ko/sci-calc.html'
TITLE = '온라인 공학용 계산기 | 무료 공학계산기 사이트 (SOLVE·적분·복소수·분수, 카시오 fx-991 자판)'
DESC = ('설치 없이 바로 쓰는 무료 온라인 공학용 계산기(온라인 계산기)예요. 카시오 fx-991·570 같은 자판에 수식이 교과서처럼 보이고, 분수·로그·삼각함수(DEG·RAD)·'
        'nCr·근의 공식·연립방정식·표준편차·진법 변환, 변수 저장과 계산 기록, 공식집까지 한 화면에서 써요.')
DATE = '2026년 12월 4일'

FAQ = [
 ("온라인 공학용 계산기는 무료인가요?", "네, 무료예요. 회원가입이나 설치 없이 브라우저에서 바로 쓰고, 계산은 모두 내 기기 안에서 해요. 입력한 수식은 서버로 보내지 않아요."),
 ("휴대폰에서도 쓸 수 있나요?", "네. 휴대폰·태블릿·PC 어디서나 같은 자판이 나와요. 휴대폰에서는 계산기가 위에, 기록·변수·공식집이 아래에 보여요. 홈 화면에 추가해 두면 앱처럼 쓸 수 있어요."),
 ("sin 30이 0.5가 아니라 이상한 값이 나와요.", "각도 단위를 확인하세요. DEG(도)에서는 sin(30) = 0.5지만, RAD(라디안)에서는 30라디안으로 계산해 -0.988…이 나와요. 계산기 위쪽 DEG·RAD·GRA 버튼으로 바꿀 수 있어요."),
 ("분수는 어떻게 입력하고, 결과를 분수로 보려면요?", "3/4처럼 나눗셈으로 입력하거나 분수 버튼(▭/▭)을 쓰면 돼요. 결과 아래에 분수가 함께 나오고, S⇔D 버튼을 누르면 큰 결과가 분수와 소수로 바뀌어요. 예: 1/3 + 1/4 = 7/12."),
 ("공학계산기에서 분수를 소수로(소수를 분수로) 바꾸려면요?", "S⇔D 키를 누르세요. 결과가 분수 ↔ 소수로 바뀌어요. 예: 0.75 → 3/4, 7/12 → 0.583333333333. 화면 위 '분수로 보기' 버튼을 켜 두면 결과가 처음부터 분수로 나와요."),
 ("공학용 계산기 초기화는 어떻게 하나요?", "수식만 지우려면 AC, 계산 기록과 저장한 변수까지 모두 지우려면 오른쪽 '기록' 탭 아래 '기록·변수 모두 지우기'를 누르세요. 각도 단위도 DEG로 돌아가요."),
 ("log와 ln은 무엇이 다른가요?", "log는 밑이 10인 상용로그, ln은 밑이 e(약 2.71828)인 자연로그예요. log(100) = 2, ln(e) = 1이에요. 다른 밑은 log(8, 2) = 3처럼 쉼표 뒤에 밑을 넣어요."),
 ("10의 거듭제곱(지수 표기)은 어떻게 입력하나요?", "×10ˣ 버튼을 쓰거나 6.02E23처럼 E를 넣으면 돼요. 6.02E23 = 6.02 × 10²³이에요. 결과가 아주 크거나 작으면 자동으로 지수 표기로 보여 줘요."),
 ("-3^2는 왜 9가 아니라 -9인가요?", "거듭제곱(^)이 부호(−)보다 먼저 계산되기 때문이에요. -3^2 = -(3^2) = -9이고, (-3)의 제곱을 원하면 (-3)^2처럼 괄호를 써야 9가 나와요. 카시오 계산기도 같은 규칙을 따라요."),
 ("nCr과 nPr은 어떻게 계산하나요?", "SHIFT를 누른 뒤 ÷(nCr) 또는 ×(nPr)를 누르면 nCr( 이 들어가요. nCr(10,3) = 120, nPr(10,3) = 720처럼 쉼표로 두 수를 넣어요."),
 ("2차·3차 방정식은 어떻게 푸나요?", "아래 '방정식' 탭에서 계수 a, b, c(3차는 d까지)를 넣으면 근을 바로 보여 줘요. 허근(복소수 근)도 a ± bi 꼴로 나와요. 근의 공식 풀이 과정도 함께 보여 줘요."),
 ("연립방정식도 풀 수 있나요?", "네. '연립방정식' 탭에서 2원(x, y) 또는 3원(x, y, z) 1차 연립방정식의 계수를 넣으면 해를 구해요. 해가 없거나 무수히 많으면 그렇게 알려 줘요."),
 ("표준편차는 표본(n−1)과 모집단(n) 중 무엇인가요?", "둘 다 보여 줘요. 카시오에서 σx는 모집단(n으로 나눔), sx는 표본(n−1로 나눔) 표준편차예요. 시험 문제에서 '표본'이라고 하면 sx를 쓰세요."),
 ("변수(A, B, X …)는 어떻게 쓰나요?", "오른쪽 '변수' 탭에 값을 넣거나, 계산한 뒤 STO를 누르고 변수를 고르면 저장돼요. 그 다음 수식에 A, B처럼 쓰면 저장한 값으로 계산해요. 바로 앞 결과는 Ans로 불러와요."),
 ("적분과 미분도 되나요?", "네. ∫dx 키로 integ(x^2, 0, 3)처럼 식·아래끝·위끝을 넣으면 정적분(9)을, SHIFT → d/dx로 deriv(x^3, 2)처럼 넣으면 x = 2에서의 미분계수(12)를 구해요. 삼각함수가 들어가면 RAD 모드로 바꿔서 계산하세요."),
 ("물리 상수나 단위 변환도 있나요?", "CONST 키를 누르면 빛의 속도·플랑크 상수·아보가드로 수 등 14개 상수(CODATA 2018 값)가 나오고, 누르면 수식에 들어가요. CONV 쪽 단위 변환(인치↔cm, 파운드↔kg, 평↔㎡, °F↔°C 등)은 지금 결과에 바로 적용돼요."),
 ("기사·기능사 시험장에서 이 계산기를 써도 되나요?", "아니요. 국가기술자격 시험장에서는 휴대폰과 온라인 계산기를 쓸 수 없고, 큐넷(Q-net)이 공지한 허용 기종의 실물 공학용 계산기만 가져갈 수 있어요. 이 계산기는 공부할 때 풀이를 확인하는 용도로 쓰세요."),
]

CSS = r'''<style id="sc-css">
.sc-wrap{--sc-bg:#1E1B4B;--sc-key:#2E2A63;--sc-key2:#3B3680;--sc-acc:#6366F1;--sc-sh:#FBBF24;--sc-al:#F472B6;max-width:1180px;margin:0 auto}
.sc-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,360px);gap:16px;align-items:start}
@media(max-width:960px){.sc-grid{grid-template-columns:minmax(0,1fr)}}
.sc-calc{background:linear-gradient(160deg,#1E1B4B,#2A2470 60%,#312E81);border-radius:26px;padding:14px;box-shadow:0 18px 40px rgba(30,27,75,.35);color:#E0E7FF;min-width:0}
.sc-modes{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-bottom:10px}
.sc-chip{border:1px solid rgba(165,180,252,.45);background:transparent;color:#C7D2FE;border-radius:999px;padding:4px 11px;font:600 12.5px/1.4 var(--f,inherit);cursor:pointer}
.sc-chip.on{background:#A5B4FC;color:#1E1B4B;border-color:#A5B4FC}
.sc-st{margin-left:auto;font:700 11.5px/1 var(--f,inherit);letter-spacing:.06em;color:#A5B4FC}
.sc-st b{color:var(--sc-sh)}.sc-st i{color:var(--sc-al);font-style:normal}
.sc-screen{background:linear-gradient(180deg,#EEF2FF,#E0E7FF);border-radius:16px;padding:10px 12px;color:#1E1B4B;min-height:150px;display:grid;grid-template-rows:auto 1fr auto;gap:4px;box-shadow:inset 0 2px 6px rgba(30,27,75,.18)}
.sc-in{width:100%;border:0;background:transparent;font:600 17px/1.4 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#1E1B4B;outline:none;padding:2px 0}
.sc-in::placeholder{color:#6B7280;font-weight:400}
.sc-tex{min-height:40px;overflow-x:auto;overflow-y:hidden;font-size:18px;color:#312E81;-webkit-overflow-scrolling:touch}
.sc-tex .katex-display{margin:2px 0}
.sc-res{text-align:right;font:800 32px/1.15 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#1E1B4B;overflow-x:auto;white-space:nowrap}
.sc-res.err{font-size:16px;color:#BE123C;font-family:inherit}
.sc-alt{text-align:right;font-size:13px;color:#4338CA;min-height:18px;overflow-wrap:anywhere}
.sc-keys{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:7px;margin-top:12px}
.sc-keys.num{grid-template-columns:repeat(5,minmax(0,1fr));margin-top:10px}
.sc-k{position:relative;border:0;border-radius:12px;background:var(--sc-key);color:#fff;font:700 15px/1 var(--f,inherit);padding:20px 2px 9px;cursor:pointer;min-width:0;box-shadow:0 3px 0 rgba(0,0,0,.35);transition:transform .05s,background .15s;touch-action:manipulation}
.sc-k{white-space:nowrap;overflow:hidden}.sc-k.lg{font-size:12.5px;letter-spacing:-.02em}.sc-k:active{transform:translateY(2px);box-shadow:0 1px 0 rgba(0,0,0,.35)}
.sc-k small{position:absolute;top:4px;left:0;right:0;font-size:10px;font-weight:700;color:var(--sc-sh);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding:0 2px}
.sc-k small i{color:var(--sc-al);font-style:normal;margin-left:3px}
.sc-keys.num .sc-k{background:#E0E7FF;color:#1E1B4B;font-size:20px;padding:18px 2px 10px}
.sc-keys.num .sc-k small{color:#7C3AED}
.sc-k.op{background:#C7D2FE!important}
.sc-k.del{background:#818CF8!important;color:#fff!important}
.sc-k.ac{background:#7C3AED!important;color:#fff!important}
.sc-k.eq{background:#4F46E5!important;color:#fff!important}
.sc-k.sh{background:#FBBF24;color:#1E1B4B}.sc-k.al{background:#F472B6;color:#1E1B4B}
.sc-k.dark{background:#16133A}
.sc-wrap.shift .sc-k[data-s] {box-shadow:0 0 0 2px var(--sc-sh) inset,0 3px 0 rgba(0,0,0,.35)}
.sc-wrap.alpha .sc-k[data-a] {box-shadow:0 0 0 2px var(--sc-al) inset,0 3px 0 rgba(0,0,0,.35)}
.sc-side{background:#fff;border:1px solid #E0E3F5;border-radius:20px;overflow:hidden;min-width:0}
.sc-tabs{display:flex;border-bottom:1px solid #E6E8FB}
.sc-tabs button{flex:1;border:0;background:#F7F8FF;padding:11px 6px;font:700 14px/1.2 var(--f,inherit);color:#5B6B82;cursor:pointer}
.sc-tabs button[aria-selected=true]{background:#fff;color:#3730A3;box-shadow:inset 0 -3px 0 #6366F1}
.sc-pane{padding:12px;max-height:520px;overflow:auto}
.sc-hist{list-style:none;margin:0;padding:0;display:grid;gap:6px}
.sc-hist li{border:1px solid #E6E8FB;border-radius:10px;padding:8px 10px;cursor:pointer;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:13.5px;overflow-wrap:anywhere}
.sc-hist li b{display:block;text-align:right;color:#3730A3;font-size:15px}
.sc-hist li:hover{background:#F5F6FF}
.sc-var{display:grid;grid-template-columns:44px minmax(0,1fr) auto;gap:6px 8px;align-items:center}
.sc-var label{font:italic 700 17px/1 Georgia,serif;color:#3730A3}
.sc-var input{min-width:0;border:1px solid #D9DCFB;border-radius:8px;padding:7px 9px;font:15px ui-monospace,Menlo,monospace}
.sc-var button{border:1px solid #D9DCFB;background:#F7F8FF;border-radius:8px;padding:6px 9px;font-size:12.5px;cursor:pointer;color:#3730A3}
.sc-f{border:1px solid #E6E8FB;border-radius:14px;padding:10px 12px;margin-bottom:10px}
.sc-f h4{margin:0 0 4px;font-size:14.5px;color:#1E1B4B}
.sc-f .tx{overflow-x:auto;font-size:15px}
.sc-f p{margin:4px 0;font-size:12.5px;color:#5B6B82}
.sc-f button{margin-top:4px;border:0;background:#EEF0FF;color:#3730A3;border-radius:8px;padding:6px 10px;font-weight:700;font-size:12.5px;cursor:pointer}
.sc-fsearch{width:100%;border:1px solid #D9DCFB;border-radius:10px;padding:8px 10px;margin-bottom:10px;font:inherit}
.sc-tools{margin-top:18px}
.sc-ttabs{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px}
.sc-ttabs button{border:1px solid #C7CCF5;background:#fff;border-radius:999px;padding:7px 14px;font:700 14px/1.2 var(--f,inherit);color:#3730A3;cursor:pointer}
.sc-ttabs button[aria-selected=true]{background:#4F46E5;color:#fff;border-color:#4F46E5}
.sc-tp{background:#fff;border:1px solid #E0E3F5;border-radius:20px;padding:16px}
.sc-row{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:6px 0}
.sc-row input,.sc-row select,.sc-tp textarea{border:1px solid #D9DCFB;border-radius:9px;padding:8px 10px;font:15px ui-monospace,Menlo,monospace;min-width:0;max-width:100%}
.sc-row input{width:90px}
.sc-tp textarea{width:100%;min-height:80px;box-sizing:border-box}
.sc-out{background:#F5F6FF;border:1px solid #E0E3F5;border-radius:12px;padding:10px 12px;margin-top:10px;overflow-x:auto}
.sc-out table{border-collapse:collapse;width:100%;font-size:14.5px}.sc-out td{padding:5px 6px;border-bottom:1px solid #E6E8FB}.sc-out td:last-child{text-align:right;font-family:ui-monospace,Menlo,monospace;font-weight:700;color:#1E1B4B}
.sc-go{border:0;background:#4F46E5;color:#fff;border-radius:10px;padding:9px 16px;font-weight:800;cursor:pointer}
.sc-help h2{scroll-margin-top:70px}.sc-help .scroll{overflow-x:auto}.sc-help table{border-collapse:collapse;width:100%;font-size:14.5px}
.sc-help th,.sc-help td{border-bottom:1px solid #E6E8FB;padding:8px 6px;text-align:left;vertical-align:top}.sc-help th{background:#F5F6FF;color:#1E1B4B}
.sc-help code{background:#F1F2FD;border-radius:5px;padding:1px 5px;font-size:.92em}
.sc-star{border:0;background:none;color:#F59E0B;font-size:17px;cursor:pointer;padding:0 2px;float:right}
.sc-cl{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:6px}
.sc-cb,.sc-cv{border:1px solid #E0E3F5;background:#F7F8FF;border-radius:10px;padding:7px 9px;text-align:left;font-size:12.5px;color:#1E1B4B;cursor:pointer;min-width:0}
.sc-cb span{display:block;font-family:ui-monospace,Menlo,monospace;font-size:11.5px;color:#4338CA;overflow-wrap:anywhere}
.sc-calcbar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;background:#fff;border-radius:10px;padding:6px 8px;font-size:13px}
.sc-calcbar input{width:80px;border:1px solid #C7D2FE;border-radius:6px;padding:4px 6px;font:14px ui-monospace,Menlo,monospace}
.sc-by{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:13px;color:#5B6B82;margin:4px 0 12px}
.sc-wrap .sc-k.lg{} @media(max-width:520px){.sc-k.lg{font-size:10.5px!important}.sc-keys{gap:5px}.sc-k{font-size:13.5px;padding:18px 1px 8px;border-radius:10px}.sc-k small{font-size:9px}.sc-keys.num .sc-k{font-size:18px}.sc-res{font-size:26px}}
</style>'''

# 자판: [표시, 넣을 값/동작, SHIFT 표시, SHIFT 값, ALPHA 표시, ALPHA 값, 클래스]
FKEYS = [
 ('SHIFT', '#shift', '', '', '', '', 'sh'), ('ALPHA', '#alpha', '', '', '', '', 'al'), ('◀', '#left', '', '', '', '', 'dark'), ('▶', '#right', '', '', '', '', 'dark'), ('MODE', '#mode', '', '', '', '', 'dark'), ('S⇔D', '#sd', '', '', '', '', 'dark'),
 ('▭/▭', '/', 'a b/c', '#mixed', '', '', ''), ('√▭', 'sqrt(', '∛▭', 'cbrt(', '', '', ''), ('x²', '^2', 'x³', '^3', '', '', ''), ('xʸ', '^', 'ʸ√x', 'nthRoot(', '', '', ''), ('log', 'log10(', '10ˣ', '10^(', '', '', ''), ('ln', 'ln(', 'eˣ', 'e^(', '', '', ''),
 ('(−)', '-', '', '', 'A', 'A', ''), ('log▭', 'log(', 'x⁻¹', '^(-1)', 'B', 'B', ''), ('hyp', 'sinh(', 'cosh', 'cosh(', 'C', 'C', ''), ('sin', 'sin(', 'sin⁻¹', 'asin(', 'D', 'D', ''), ('cos', 'cos(', 'cos⁻¹', 'acos(', 'E', 'E', ''), ('tan', 'tan(', 'tan⁻¹', 'atan(', 'F', 'F', ''),
 ('CALC', '#calc', 'SOLVE', '#solve', '', '', 'dark'), ('∫dx', 'integ(', 'd/dx', 'deriv(', '', '', 'dark'), ('Σ', 'sigma(', 'Π', 'prodx(', '', '', 'dark'), ('°′″', 'dms(', '→DMS', '#todms', 'i', 'i', 'dark'), ('ENG', '#eng', '←ENG', '#engb', 'Z', 'Z', 'dark'), ('CONST', '#const', 'CONV', '#const', 'T', 'T', 'dark'),
 ('STO', '#sto', 'RCL', '#rcl', '', '', ''), ('x!', '!', '%', '%', '', '', ''), ('(', '(', 'Abs', 'abs(', '', '', ''), (')', ')', ',', ',', 'X', 'X', ''), ('S⇔D', '#sd', 'π', 'pi', 'Y', 'Y', ''), ('M+', '#mplus', 'M−', '#mminus', 'M', 'M', ''),
]
NKEYS = [
 ('7', '7', '', '', '', '', ''), ('8', '8', '', '', '', '', ''), ('9', '9', '', '', '', '', ''), ('DEL', '#del', '', '', '', '', 'del'), ('AC', '#ac', '', '', '', '', 'ac'),
 ('4', '4', 'GCD', 'gcd(', '', '', ''), ('5', '5', 'LCM', 'lcm(', '', '', ''), ('6', '6', 'Ran#', 'random()', '', '', ''), ('×', '×', 'nPr', 'nPr(', '', '', 'op'), ('÷', '÷', 'nCr', 'nCr(', '', '', 'op'),
 ('1', '1', '', '', '', '', ''), ('2', '2', '', '', '', '', ''), ('3', '3', '', '', '', '', ''), ('+', '+', 'Pol', 'pol(', '', '', 'op'), ('−', '−', 'Rec', 'rec(', '', '', 'op'),
 ('0', '0', 'Rnd', 'round(', '', '', ''), ('.', '.', '', '', '', '', ''), ('×10ˣ', 'E', 'π', 'pi', 'e', 'e', ''), ('Ans', 'Ans', 'PreAns', 'PreAns', '', '', ''), ('=', '#eq', '', '', '', '', 'eq'),
]
def keys(L, cls):
    out = []
    for lab, v, sl, sv, al, av, c in L:
        sm = (f'<small>{sl}' + (f'<i>{al}</i>' if al else '') + '</small>') if (sl or al) else ''
        da = (f' data-s="{sv}"' if sv else '') + (f' data-a="{av}"' if av else '')
        lg = ' lg' if len(lab) >= 4 and cls == 'fn' else ''
        out.append(f'<button type="button" class="sc-k {c}{lg}" data-v="{v}"{da} aria-label="{lab}">{sm}{lab}</button>')
    return f'<div class="sc-keys {cls}">' + ''.join(out) + '</div>'
# 첫 줄 MODE 옆 S⇔D 중복 → 여섯 번째 칸은 ×10ˣ 대신 'EXP'가 아닌 '=' 빠른 실행이 필요 없으므로 'Ans' 기록 열기로
FKEYS[5] = ('기록', '#hist', '', '', '', '', 'dark')

FORMULAS = [
 ('근의 공식 (2차 방정식)', r'x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}', '(-B+sqrt(B^2-4*A*C))/(2*A)', 'A=a, B=b, C=c 로 넣고 계산해요. 아래 방정식 탭에서 두 근을 한 번에 볼 수도 있어요.'),
 ('피타고라스 정리', r'c=\sqrt{a^2+b^2}', 'sqrt(A^2+B^2)', '직각삼각형 빗변. A, B에 두 변을 넣어요.'),
 ('삼각형 넓이 (두 변과 끼인각)', r'S=\tfrac12 ab\sin C', '1/2*A*B*sin(C)', 'A, B = 두 변, C = 끼인각(도). DEG 모드에서 쓰세요.'),
 ('헤론의 공식', r'S=\sqrt{s(s-a)(s-b)(s-c)},\ s=\tfrac{a+b+c}{2}', 'sqrt(((A+B+C)/2)*((A+B+C)/2-A)*((A+B+C)/2-B)*((A+B+C)/2-C))', '세 변 A, B, C로 넓이를 구해요.'),
 ('코사인 법칙', r'c^2=a^2+b^2-2ab\cos C', 'sqrt(A^2+B^2-2*A*B*cos(C))', '두 변 A, B와 끼인각 C(도)로 나머지 변.'),
 ('삼각형 중선', r'm=\tfrac12\sqrt{2a^2+2c^2-b^2}', '1/2*sqrt(2*A^2+2*C^2-B^2)', '변 b에 그은 중선의 길이 (A=a, B=b, C=c).'),
 ('원의 넓이·둘레', r'S=\pi r^2,\ L=2\pi r', 'pi*A^2', 'A = 반지름. 둘레는 2*pi*A.'),
 ('구의 부피·겉넓이', r'V=\tfrac43\pi r^3,\ S=4\pi r^2', '4/3*pi*A^3', 'A = 반지름.'),
 ('두 점 사이 거리', r'd=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}', 'sqrt((C-A)^2+(D-B)^2)', '(A, B)와 (C, D) 두 점.'),
 ('등차수열의 합', r'S_n=\tfrac{n\{2a+(n-1)d\}}{2}', 'A*(2*B+(A-1)*C)/2', 'A = 항 수 n, B = 첫째항 a, C = 공차 d.'),
 ('등비수열의 합', r'S_n=\frac{a(r^n-1)}{r-1}', 'B*(C^A-1)/(C-1)', 'A = 항 수 n, B = 첫째항 a, C = 공비 r (r≠1).'),
 ('로그의 밑 변환', r'\log_a b=\frac{\log b}{\log a}', 'log10(B)/log10(A)', 'A = 밑, B = 진수. log(B, A)로 바로 써도 돼요.'),
 ('복리 원리합계', r'S=P\left(1+\tfrac{r}{100}\right)^n', 'A*(1+B/100)^C', 'A = 원금, B = 연이율(%), C = 기간(년).'),
 ('옴의 법칙·전력', r'V=IR,\ P=VI=I^2R', 'A*B', 'A = 전류 I, B = 저항 R → 전압 V.'),
 ('운동에너지', r'E_k=\tfrac12 mv^2', '1/2*A*B^2', 'A = 질량(kg), B = 속력(m/s) → J.'),
 ('호도법 ↔ 육십분법', r'\theta_{rad}=\theta^\circ\times\frac{\pi}{180}', 'A*pi/180', 'A = 도 → 라디안.'),
]

TRI = ('<svg viewBox="0 0 220 120" width="100%" style="max-width:240px;display:block;margin:4px auto" aria-hidden="true"><polygon points="20,100 200,100 75,18" fill="#EEF0FF" stroke="#4338CA" stroke-width="2"/>'
       '<text x="40" y="58" fill="#1E1B4B" font-style="italic" font-size="14">a</text><text x="142" y="56" fill="#1E1B4B" font-style="italic" font-size="14">c</text><text x="105" y="116" fill="#1E1B4B" font-style="italic" font-size="14">b</text>'
       '<text x="8" y="106" fill="#7C3AED" font-size="13">C</text><text x="203" y="106" fill="#7C3AED" font-size="13">A</text><text x="70" y="13" fill="#7C3AED" font-size="13">B</text><path d="M38,100 A18,18 0 0 0 33,88" fill="none" stroke="#7C3AED" stroke-width="2"/></svg>')
MED = TRI.replace('</svg>', '<line x1="75" y1="18" x2="110" y2="100" stroke="#E11D48" stroke-width="2" stroke-dasharray="4 3"/><text x="96" y="70" fill="#E11D48" font-style="italic" font-size="14">m</text></svg>')
RT = ('<svg viewBox="0 0 220 120" width="100%" style="max-width:240px;display:block;margin:4px auto" aria-hidden="true"><polygon points="30,100 190,100 30,20" fill="#EEF0FF" stroke="#4338CA" stroke-width="2"/><rect x="30" y="88" width="12" height="12" fill="none" stroke="#4338CA"/>'
      '<text x="14" y="64" fill="#1E1B4B" font-style="italic" font-size="14">a</text><text x="105" y="116" fill="#1E1B4B" font-style="italic" font-size="14">b</text><text x="115" y="52" fill="#E11D48" font-style="italic" font-size="14">c</text></svg>')
CIR = ('<svg viewBox="0 0 220 120" width="100%" style="max-width:200px;display:block;margin:4px auto" aria-hidden="true"><circle cx="110" cy="60" r="48" fill="#EEF0FF" stroke="#4338CA" stroke-width="2"/><line x1="110" y1="60" x2="158" y2="60" stroke="#7C3AED" stroke-width="2"/><circle cx="110" cy="60" r="3" fill="#1E1B4B"/><text x="128" y="54" fill="#7C3AED" font-style="italic" font-size="14">r</text></svg>')
FIG = {'피타고라스 정리': RT, '삼각형 넓이 (두 변과 끼인각)': TRI, '헤론의 공식': TRI, '코사인 법칙': TRI, '삼각형 중선': MED, '원의 넓이·둘레': CIR, '구의 부피·겉넓이': CIR}
def form_html():
    h = '<input class="sc-fsearch" id="scFq" placeholder="공식 찾기 (예: 넓이, 로그)" aria-label="공식 찾기"><div id="scFl">'
    for i, (n, tex, ex, note) in enumerate(FORMULAS):
        h += (f'<div class="sc-f" data-n="{n}" data-i="{i}"><h4>{n} <button type="button" class="sc-star" aria-label="즐겨찾기" title="즐겨찾기">☆</button></h4>{FIG.get(n, "")}<div class="tx" data-tex="{tex.replace(chr(34), "&quot;")}"></div><p>{note}</p>'
              f'<button type="button" data-ex="{ex}">계산기로 불러오기 →</button></div>')
    return h + '</div>'

CONSTS = [('c', '빛의 속도', '299792458', 'm/s'), ('h', '플랑크 상수', '6.62607015E-34', 'J·s'), ('e', '기본 전하', '1.602176634E-19', 'C'), ('N_A', '아보가드로 수', '6.02214076E23', '/mol'),
 ('k', '볼츠만 상수', '1.380649E-23', 'J/K'), ('R', '기체 상수', '8.314462618', 'J/(mol·K)'), ('G', '만유인력 상수', '6.6743E-11', 'N·m²/kg²'), ('g', '표준 중력가속도', '9.80665', 'm/s²'),
 ('m_e', '전자 질량', '9.1093837015E-31', 'kg'), ('m_p', '양성자 질량', '1.67262192369E-27', 'kg'), ('ε₀', '진공 유전율', '8.8541878128E-12', 'F/m'), ('μ₀', '진공 투자율', '1.25663706212E-6', 'N/A²'),
 ('F', '패러데이 상수', '96485.33212', 'C/mol'), ('atm', '표준 기압', '101325', 'Pa')]
CONVS = [('인치 → cm', '×2.54'), ('cm → 인치', '÷2.54'), ('피트 → m', '×0.3048'), ('마일 → km', '×1.609344'), ('km → 마일', '÷1.609344'), ('파운드 → kg', '×0.45359237'), ('kg → 파운드', '÷0.45359237'),
 ('온스 → g', '×28.349523125'), ('갤런(미) → L', '×3.785411784'), ('평 → ㎡', '×400/121'), ('㎡ → 평', '×121/400'), ('kcal → kJ', '×4.184'), ('kWh → MJ', '×3.6'), ('atm → kPa', '×101.325'), ('mmHg → kPa', '×0.133322387415'), ('°F → °C', 'F2C'), ('°C → °F', 'C2F')]
def const_html():
    h = '<h4 style="margin:0 0 6px;font-size:14.5px">물리 상수 (CONST)</h4><div class="sc-cl">'
    for sym, n, v, u in CONSTS:
        h += f'<button type="button" class="sc-cb" data-v="{v}"><b>{sym}</b> {n}<span>{v.replace("E", "×10^")} {u}</span></button>'
    h += '</div><h4 style="margin:12px 0 6px;font-size:14.5px">단위 변환 (CONV) — 지금 수식 뒤에 붙어요</h4><div class="sc-cl">'
    for n, v in CONVS:
        h += f'<button type="button" class="sc-cv" data-c="{v}">{n}</button>'
    return h + '</div><p style="font-size:12px;color:#5B6B82">상수 값: CODATA 2018 권장값(SI 정의값 포함). 1평 = 400/121 ㎡.</p>'

APP = ('<div class="sc-wrap" id="sc"><div class="sc-grid"><section class="sc-calc" aria-label="온라인 공학용 계산기">'
 '<div class="sc-modes"><button type="button" class="sc-chip on" data-ang="deg">DEG</button><button type="button" class="sc-chip" data-ang="rad">RAD</button><button type="button" class="sc-chip" data-ang="grad">GRA</button>'
 '<button type="button" class="sc-chip" id="scFrac" aria-pressed="false">분수로 보기</button><span class="sc-st" id="scSt">DEG</span></div>'
 '<div class="sc-screen"><input class="sc-in" id="scIn" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="수식을 입력하세요: 2sin(30)+√(16)" aria-label="수식 입력">'
 '<div class="sc-tex" id="scTex" aria-hidden="true"></div><div class="sc-calcbar" id="scCalc" hidden></div><div><div class="sc-res" id="scRes">0</div><div class="sc-alt" id="scAlt"></div></div></div>'
 + keys(FKEYS, 'fn') + keys(NKEYS, 'num') +
 '</section><aside class="sc-side"><div class="sc-tabs" role="tablist"><button role="tab" aria-selected="true" data-p="h">기록</button><button role="tab" aria-selected="false" data-p="v">변수</button><button role="tab" aria-selected="false" data-p="f">공식집</button><button role="tab" aria-selected="false" data-p="c">상수·단위</button></div>'
 '<div class="sc-pane" id="scP-h"><button type="button" id="scReset" style="float:right;border:0;background:none;color:#BE123C;font-size:12.5px;cursor:pointer;margin:-4px 0 6px">기록·변수 모두 지우기</button><ul class="sc-hist" id="scHist" style="clear:both"><li style="cursor:default;color:#5B6B82;font-family:inherit">계산하면 여기에 기록이 쌓여요. 누르면 다시 불러와요.</li></ul></div>'
 '<div class="sc-pane" id="scP-v" hidden><div class="sc-var" id="scVars"></div><p style="font-size:12.5px;color:#5B6B82;margin:10px 0 0">값을 넣으면 수식에서 A, B, X처럼 쓸 수 있어요. 결과를 저장하려면 STO를 누르고 변수 버튼을 누르세요.</p></div>'
 '<div class="sc-pane" id="scP-f" hidden>' + form_html() + '</div><div class="sc-pane" id="scP-c" hidden>' + const_html() + '</div></aside></div>'
 '<div class="sc-tools" id="tools"><div class="sc-ttabs" role="tablist">'
 '<button role="tab" aria-selected="true" data-t="eq">방정식 (2·3차)</button><button role="tab" aria-selected="false" data-t="sys">연립방정식</button><button role="tab" aria-selected="false" data-t="solve">f(x)=0 풀기</button><button role="tab" aria-selected="false" data-t="stat">통계</button><button role="tab" aria-selected="false" data-t="base">진법 변환</button></div>'
 '<div class="sc-tp" id="scT-eq"><div class="sc-row"><select id="eqDeg"><option value="2">2차: ax²+bx+c=0</option><option value="3">3차: ax³+bx²+cx+d=0</option></select></div>'
 '<div class="sc-row">a <input id="eqA" value="1"> b <input id="eqB" value="-3"> c <input id="eqC" value="2"> <span id="eqDw" hidden>d <input id="eqD" value="0"></span> <button type="button" class="sc-go" id="eqGo">풀기</button></div><div class="sc-out" id="eqOut"></div></div>'
 '<div class="sc-tp" id="scT-sys" hidden><div class="sc-row"><select id="syN"><option value="2">2원 (x, y)</option><option value="3">3원 (x, y, z)</option></select><button type="button" class="sc-go" id="syGo">풀기</button></div><div id="syGrid"></div><div class="sc-out" id="syOut"></div></div>'
 '<div class="sc-tp" id="scT-solve" hidden><div class="sc-row">f(x) = <input id="soF" style="width:260px" value="x^3-2x-5"> 시작값 <input id="soX0" value="2" style="width:70px"> <button type="button" class="sc-go" id="soGo">근 찾기</button></div><div class="sc-out" id="soOut"></div></div>'
 '<div class="sc-tp" id="scT-stat" hidden><label for="stIn" style="font-weight:700;font-size:14px">자료 (쉼표·띄어쓰기·줄바꿈으로 구분)</label><textarea id="stIn">72 85 90 66 78 85 93</textarea><div class="sc-row"><button type="button" class="sc-go" id="stGo">계산</button></div><div class="sc-out" id="stOut"></div></div>'
 '<div class="sc-tp" id="scT-base" hidden><div class="sc-row"><select id="bsFrom"><option value="10">10진수</option><option value="2">2진수</option><option value="8">8진수</option><option value="16">16진수</option></select><input id="bsIn" value="255" style="width:200px"><button type="button" class="sc-go" id="bsGo">변환</button></div><div class="sc-out" id="bsOut"></div></div>'
 '</div></div>')

JS = r'''<script src="https://cdn.jsdelivr.net/npm/mathjs@12.4.1/lib/browser/math.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script>
(function(){'use strict';
const $=id=>document.getElementById(id),W=$('sc'),IN=$('scIn');
let ang='deg',shift=0,alpha=0,frac=0,sto=0,rcl=0,ans=0,preAns=0,mem=0,hist=[];
const VARS=['A','B','C','D','E','F','X','Y','Z','T','M'];let fav=[],engE=null;try{fav=JSON.parse(localStorage.getItem('hl-sci-fav')||'[]')}catch(e){}let vars={};VARS.forEach(k=>vars[k]=0);
try{const s=JSON.parse(localStorage.getItem('hl-sci')||'{}');if(s.v)Object.assign(vars,s.v);if(s.h)hist=s.h.slice(0,40);if(s.a)ang=s.a;if(s.ans!=null)ans=s.ans}catch(e){}
function save(){try{localStorage.setItem('hl-sci',JSON.stringify({v:vars,h:hist.slice(0,40),a:ang,ans}))}catch(e){}}
const M=math.create(math.all);
const toR=x=>ang==='deg'?x*Math.PI/180:ang==='grad'?x*Math.PI/200:x, frR=x=>ang==='deg'?x*180/Math.PI:ang==='grad'?x*200/Math.PI:x;
const clean=x=>Math.abs(x)<1e-14?0:x;
M.import({sin:x=>clean(Math.sin(toR(x))),cos:x=>clean(Math.cos(toR(x))),tan:x=>{const r=toR(x);if(Math.abs(Math.cos(r))<1e-14)throw new Error('tan 값이 정의되지 않아요 (90° 등)');return clean(Math.tan(r))},
 asin:x=>frR(Math.asin(x)),acos:x=>frR(Math.acos(x)),atan:x=>frR(Math.atan(x)),
 ln:x=>Math.log(x),nPr:(n,r)=>M.permutations(n,r),nCr:(n,r)=>M.combinations(n,r),
 dms:(d,m,s)=>(d<0?-1:1)*(Math.abs(d)+(m||0)/60+(s||0)/3600),
 pol:(x,y)=>M.matrix([Math.hypot(x,y),frR(Math.atan2(y,x))]),rec:(r,t)=>M.matrix([clean(r*Math.cos(toR(t))),clean(r*Math.sin(toR(t)))]),
 F2C:f=>(f-32)*5/9,C2F:c=>c*9/5+32},{override:true});
const fx=(node,v)=>{const o=scope();o.x=v;const r=node.evaluate(o);return typeof r==='number'?r:Number(r)};
function integ(args){if(args.length<3)throw new Error('∫(식, 아래끝, 위끝) 꼴로 넣어 주세요');const f=args[0].compile(),a=+args[1].compile().evaluate(scope()),b=+args[2].compile().evaluate(scope());
 const n=2000,h=(b-a)/n;let s=fx(f,a)+fx(f,b);for(let i=1;i<n;i++)s+=(i%2?4:2)*fx(f,a+i*h);return clean(s*h/3)}
integ.rawArgs=true;integ.toTex='\\int_{${args[1]}}^{${args[2]}}\\left(${args[0]}\\right)\\,dx';
function deriv(args){if(args.length<2)throw new Error('d/dx(식, x값) 꼴로 넣어 주세요');const f=args[0].compile(),x=+args[1].compile().evaluate(scope()),h=1e-3*(Math.abs(x)+1);
 const d1=(fx(f,x+h)-fx(f,x-h))/(2*h),d2=(fx(f,x+h/2)-fx(f,x-h/2))/h;return clean(+((4*d2-d1)/3).toPrecision(10))}
deriv.rawArgs=true;deriv.toTex='\\left.\\frac{d}{dx}\\left(${args[0]}\\right)\\right|_{x=${args[1]}}';
function series(args,mul){if(args.length<3)throw new Error('Σ(식, 시작, 끝) 꼴로 넣어 주세요');const f=args[0].compile(),a=Math.round(+args[1].compile().evaluate(scope())),b=Math.round(+args[2].compile().evaluate(scope()));
 if(b-a>1e6)throw new Error('항이 너무 많아요');let s=mul?1:0;for(let x=a;x<=b;x++){const v=fx(f,x);s=mul?s*v:s+v}return s}
function sigma(a){return series(a,0)}sigma.rawArgs=true;sigma.toTex='\\sum_{x=${args[1]}}^{${args[2]}}\\left(${args[0]}\\right)';
function prodx(a){return series(a,1)}prodx.rawArgs=true;prodx.toTex='\\prod_{x=${args[1]}}^{${args[2]}}\\left(${args[0]}\\right)';
M.import({integ,deriv,sigma,prodx},{override:true});
const HINT={'integ(':'∫(식, 아래끝, 위끝) — 변수는 x. 예: integ(x^2, 0, 3) = 9 (삼각함수는 RAD 모드)','deriv(':'d/dx(식, x값) — 예: deriv(x^3, 2) = 12','sigma(':'Σ(식, 시작, 끝) — 예: sigma(x^2, 1, 10) = 385','prodx(':'Π(식, 시작, 끝) — 예: prodx(x, 1, 5) = 120',
 'dms(':'°′″ → 도: dms(도, 분, 초). 예: dms(30, 15, 0) = 30.25','pol(':'Pol(x, y) → [r, θ]. 예: pol(3, 4) = [5, 53.13°]','rec(':'Rec(r, θ) → [x, y]. 예: rec(5, 53.130102354)','nCr(':'nCr(n, r) — 예: nCr(10, 3) = 120','nPr(':'nPr(n, r) — 예: nPr(10, 3) = 720','nthRoot(':'ʸ√x: nthRoot(x, y) — 예: nthRoot(32, 5) = 2','log(':'log(진수, 밑) — 예: log(8, 2) = 3'};
function prep(s){return s.replace(/×/g,'*').replace(/÷/g,'/').replace(/−/g,'-').replace(/π/g,'pi').replace(/√/g,'sqrt').replace(/∛/g,'cbrt')
 .replace(/(\d|\))E(-?\d)/g,'$1e$2').replace(/(\d)E/g,'$1*10^').replace(/%/g,'/100')}
function scope(){const o={Ans:ans,PreAns:preAns};VARS.forEach(k=>o[k]=+vars[k]||0);return o}
function fmt(v){if(typeof v==='number'){if(!isFinite(v))throw new Error('계산할 수 없어요 (0으로 나누기 등)');if(v!==0&&(Math.abs(v)>=1e12||Math.abs(v)<1e-9)){return v.toExponential(9).replace(/\.?0+e/,'e').replace('e+','×10^').replace('e','×10^')}return String(+v.toPrecision(12))}
 if(v&&v.isComplex)return M.format(v,{precision:10}).replace(/\*/g,'');if(v&&v.isMatrix)return '['+v.toArray().map(x=>typeof x==='number'?String(+x.toPrecision(10)):M.format(x,{precision:10})).join(', ')+']';return M.format(v,{precision:12})}
function eng(v,shiftE){if(typeof v!=='number'||!v)return fmt(v);let e=Math.floor(Math.log10(Math.abs(v))/3)*3+shiftE;return String(+(v/Math.pow(10,e)).toPrecision(10))+'×10^'+e}
function fracOf(v){if(typeof v!=='number'||!isFinite(v)||Number.isInteger(v))return '';try{const f=M.fraction(v);if(f.d>1&&f.d<=100000&&Math.abs(f.s*f.n/f.d-v)<1e-12){const n=f.s*f.n,d=f.d,w=Math.trunc(n/d),r=Math.abs(n%d);return n+'/'+d+(Math.abs(n)>d?'  (대분수 '+w+' '+r+'/'+d+')':'')}}catch(e){}return ''}
function tex(s){if(!window.katex){$('scTex').textContent='';return}try{const t=M.parse(prep(s)).toTex({parenthesis:'auto',implicit:'hide'}).replace(/\\mathrm\{log10\}/g,'\\log').replace(/\\mathrm\{ln\}/g,'\\ln').replace(/\\mathrm\{dms\}/g,'\\mathrm{DMS}').replace(/\\mathrm\{pol\}/g,'\\mathrm{Pol}').replace(/\\mathrm\{rec\}/g,'\\mathrm{Rec}');katex.render(t,$('scTex'),{throwOnError:false,displayMode:true})}catch(e){$('scTex').textContent=''}}
let last=null;
function preview(){const s=IN.value.trim();tex(s);if(!s){$('scRes').textContent=fmt(ans);$('scRes').className='sc-res';$('scAlt').textContent='';return}
 try{const v=M.evaluate(prep(s),scope());last=v;$('scRes').className='sc-res';$('scRes').textContent=(frac&&fracOf(v)?fracOf(v).split('  ')[0]:fmt(v));const f=fracOf(v);$('scAlt').textContent=frac?(typeof v==='number'?'소수 '+fmt(v):''):(f?'분수 '+f:'')}
 catch(e){last=null;$('scRes').className='sc-res err';$('scRes').textContent='… 수식을 이어서 입력하세요';$('scAlt').textContent=''}}
function equals(){const s=IN.value.trim();if(!s)return;try{const v=M.evaluate(prep(s),scope());if(typeof v==='number'&&!isFinite(v))throw new Error('계산할 수 없어요 (0으로 나누기 등)');preAns=ans;ans=typeof v==='number'?v:(v&&v.isComplex?v:Number(v));
 hist.unshift({e:s,r:fmt(v)});hist=hist.slice(0,40);save();drawHist();$('scRes').className='sc-res';$('scRes').textContent=frac&&fracOf(v)?fracOf(v).split('  ')[0]:fmt(v);$('scAlt').textContent=(fracOf(v)?'분수 '+fracOf(v)+' · ':'')+'= Ans';justEq=1}
 catch(e){$('scRes').className='sc-res err';$('scRes').textContent='오류: '+(e.message||'').replace(/Undefined symbol (\w+)/,'알 수 없는 기호 $1').replace(/Unexpected.*|Parenthesis.*/,'괄호나 수식을 확인하세요').slice(0,60)}}
let justEq=0;
function ins(t){if(justEq&&/^[0-9.(a-zA-Z√∛]/.test(t)&&!/^Ans/.test(t)){IN.value=''}else if(justEq&&/^[+\-×÷^!%−,)]/.test(t)&&!IN.value){IN.value='Ans'}justEq=0;
 const a=IN.selectionStart??IN.value.length,b=IN.selectionEnd??a;IN.value=IN.value.slice(0,a)+t+IN.value.slice(b);const p=a+t.length;IN.setSelectionRange(p,p);preview();if(HINT[t])$('scAlt').textContent=HINT[t]}
function setMods(){W.classList.toggle('shift',!!shift);W.classList.toggle('alpha',!!alpha||!!sto||!!rcl);$('scSt').innerHTML=(shift?'<b>S</b> ':'')+(alpha?'<i>A</i> ':'')+(sto?'<i>STO→</i> ':'')+(rcl?'<i>RCL→</i> ':'')+ang.toUpperCase()+(frac?' · FRAC':'')}
function press(btn){const v=btn.dataset.v,s=btn.dataset.s,a=btn.dataset.a;
 if((sto||rcl)&&a&&VARS.includes(a)){if(sto){vars[a]=typeof ans==='number'?ans:0;save();drawVars();$('scAlt').textContent=fmt(ans)+' → '+a+' 저장'}else ins(a);sto=rcl=0;setMods();return}
 if(alpha&&a){alpha=0;setMods();ins(a);return}
 if(shift&&s){shift=0;setMods();if(s[0]==='#')return act(s);if(s==='PreAns')return ins('PreAns');return ins(s)}
 shift=0;alpha=0;setMods();if(v[0]==='#')return act(v);ins(v)}
function act(c){switch(c){case'#shift':shift=!shift;alpha=0;break;case'#alpha':alpha=!alpha;shift=0;break;
 case'#left':{const p=Math.max(0,(IN.selectionStart||0)-1);IN.setSelectionRange(p,p);IN.focus();break}case'#right':{const p=Math.min(IN.value.length,(IN.selectionStart||0)+1);IN.setSelectionRange(p,p);IN.focus();break}
 case'#mode':{const o=['deg','rad','grad'];setAng(o[(o.indexOf(ang)+1)%3]);break}case'#sd':frac=!frac;$('scFrac').classList.toggle('on',!!frac);preview();break;
 case'#hist':tab('h');document.querySelector('.sc-side').scrollIntoView({behavior:'smooth',block:'nearest'});break;
 case'#mixed':ins('/');break;case'#const':tab('c');document.querySelector('.sc-side').scrollIntoView({behavior:'smooth',block:'nearest'});break;
 case'#todms':{if(typeof ans==='number'){const sg=ans<0?'-':'',a=Math.abs(ans);let d=Math.floor(a),m=Math.floor((a-d)*60),sc=+(((a-d)*60-m)*60).toFixed(2);if(sc>=60){sc=0;m++}if(m>=60){m=0;d++}$('scAlt').textContent='Ans = '+sg+d+'° '+m+'′ '+sc+'″'}break}
 case'#eng':case'#engb':{if(typeof ans==='number'&&ans){if(engE===null)engE=0;engE+=c==='#eng'?0:-3;$('scRes').textContent=eng(ans,engE);if(c==='#eng'&&engE!==0)engE=0}break}
 case'#calc':calcBar();break;case'#solve':{const f=IN.value.replace(/=.*$/,'').trim();if(f){$('soF').value=f.replace(/×/g,'*').replace(/÷/g,'/')}document.querySelector('.sc-ttabs [data-t=solve]').click();$('soGo').click();$('tools').scrollIntoView({behavior:'smooth'});break}case'#del':{const a=IN.selectionStart??IN.value.length,b=IN.selectionEnd??a;if(a!==b){IN.value=IN.value.slice(0,a)+IN.value.slice(b);IN.setSelectionRange(a,a)}else if(a>0){const m=IN.value.slice(0,a).match(/(sqrt|cbrt|nthRoot|log10|log|ln|sinh|cosh|asin|acos|atan|sin|cos|tan|abs|gcd|lcm|nPr|nCr|round|integ|deriv|sigma|prodx|dms|pol|rec|F2C|C2F)\($|PreAns$|Ans$|pi$/);const k=m?m[0].length:1;IN.value=IN.value.slice(0,a-k)+IN.value.slice(a);IN.setSelectionRange(a-k,a-k)}preview();break}
 case'#ac':IN.value='';justEq=0;preview();break;case'#eq':equals();break;case'#sto':sto=1;rcl=0;break;case'#rcl':rcl=1;sto=0;break;
 case'#mplus':case'#mminus':{if(IN.value.trim())equals();if(typeof ans==='number'){vars.M=(+vars.M||0)+(c==='#mplus'?ans:-ans);save();drawVars();$('scAlt').textContent='M = '+fmt(vars.M)}break}}
 setMods()}
document.querySelectorAll('.sc-k').forEach(b=>b.addEventListener('click',()=>press(b)));
function setAng(a){ang=a;document.querySelectorAll('[data-ang]').forEach(x=>x.classList.toggle('on',x.dataset.ang===a));save();setMods();preview()}
document.querySelectorAll('[data-ang]').forEach(b=>b.addEventListener('click',()=>setAng(b.dataset.ang)));
$('scFrac').addEventListener('click',()=>act('#sd'));
IN.addEventListener('input',()=>{justEq=0;preview()});
IN.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();equals()}else if(e.key==='Escape'){IN.value='';preview()}});
function drawHist(){const u=$('scHist');if(!hist.length)return;u.innerHTML=hist.map((h,i)=>'<li data-i="'+i+'">'+h.e.replace(/</g,'&lt;')+'<b>= '+h.r+'</b></li>').join('');u.querySelectorAll('li').forEach(li=>li.addEventListener('click',()=>{IN.value=hist[+li.dataset.i].e;justEq=0;preview();IN.focus()}))}
function drawVars(){$('scVars').innerHTML=VARS.map(k=>'<label for="v'+k+'">'+k+' =</label><input id="v'+k+'" value="'+(+vars[k]||0)+'" inputmode="decimal"><button type="button" data-ins="'+k+'">넣기</button>').join('')+'<label>Ans</label><input value="'+fmt(ans)+'" readonly><span></span>';
 VARS.forEach(k=>$('v'+k).addEventListener('input',e=>{const x=Number(e.target.value);if(!isNaN(x)){vars[k]=x;save();preview()}}));$('scVars').querySelectorAll('[data-ins]').forEach(b=>b.addEventListener('click',()=>ins(b.dataset.ins)))}
function tab(p){document.querySelectorAll('.sc-tabs [role=tab]').forEach(t=>t.setAttribute('aria-selected',t.dataset.p===p));['h','v','f','c'].forEach(x=>$('scP-'+x).hidden=x!==p);if(p==='v')drawVars();if(p==='f')texForms()}
document.querySelectorAll('.sc-tabs [role=tab]').forEach(t=>t.addEventListener('click',()=>tab(t.dataset.p)));
let fDone=0;function texForms(){if(fDone||!window.katex)return;fDone=1;document.querySelectorAll('.sc-f .tx').forEach(d=>{try{katex.render(d.dataset.tex,d,{throwOnError:false,displayMode:true})}catch(e){}})}
document.querySelectorAll('.sc-f button').forEach(b=>b.addEventListener('click',()=>{IN.value=b.dataset.ex;justEq=0;preview();IN.focus();$('sc').scrollIntoView({behavior:'smooth',block:'start'})}));
$('scFq').addEventListener('input',e=>{const q=e.target.value.trim();document.querySelectorAll('.sc-f').forEach(f=>f.hidden=q&&!f.textContent.includes(q)&&!f.dataset.n.includes(q))});
document.addEventListener('keydown',e=>{if(document.activeElement===IN||/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName))return;const r=$('sc').getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;
 if(/^[0-9.+\-*/^()!%,]$/.test(e.key)){e.preventDefault();ins(e.key==='*'?'×':e.key==='/'?'÷':e.key)}else if(e.key==='Enter'){e.preventDefault();equals()}else if(e.key==='Backspace'){e.preventDefault();act('#del')}else if(e.key==='Escape'){act('#ac')}});
function calcBar(){const used=VARS.filter(k=>new RegExp('(^|[^A-Za-z])'+k+'(?![A-Za-z])').test(IN.value));const b=$('scCalc');if(!used.length){b.hidden=false;b.textContent='CALC: 수식에 A, B, X 같은 변수를 넣고 누르면 값을 하나씩 바꿔 가며 계산해요.';return}
 b.hidden=false;b.innerHTML='CALC '+used.map(k=>'<label>'+k+' = <input data-k="'+k+'" value="'+(+vars[k]||0)+'" inputmode="decimal"></label>').join('')+' <button type="button" class="sc-go" id="scCalcGo" style="padding:5px 10px">=</button>';
 b.querySelectorAll('input').forEach(i=>i.addEventListener('input',()=>{const x=Number(i.value);if(!isNaN(x)){vars[i.dataset.k]=x;save();preview()}}));$('scCalcGo').addEventListener('click',equals);b.querySelector('input').focus()}
$('scReset').addEventListener('click',()=>{hist=[];VARS.forEach(k=>vars[k]=0);ans=0;preAns=0;$('scHist').innerHTML='<li style="cursor:default;color:#5B6B82;font-family:inherit">기록을 지웠어요.</li>';setAng('deg');save();drawVars();IN.value='';preview()});
document.querySelectorAll('.sc-cb').forEach(b=>b.addEventListener('click',()=>ins(b.dataset.v)));
document.querySelectorAll('.sc-cv').forEach(b=>b.addEventListener('click',()=>{const c=b.dataset.c,cur=IN.value.trim()||'Ans';IN.value=(c==='F2C'||c==='C2F')?c+'('+cur+')':'('+cur+')'+c;justEq=0;preview();equals()}));
function favDraw(){const L=$('scFl');[...L.children].sort((a,b)=>(fav.includes(+b.dataset.i)-fav.includes(+a.dataset.i))||(+a.dataset.i-+b.dataset.i)).forEach(x=>L.appendChild(x));L.querySelectorAll('.sc-f').forEach(f=>f.querySelector('.sc-star').textContent=fav.includes(+f.dataset.i)?'★':'☆')}
document.querySelectorAll('.sc-star').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();const i=+b.closest('.sc-f').dataset.i;fav=fav.includes(i)?fav.filter(x=>x!==i):[...fav,i];try{localStorage.setItem('hl-sci-fav',JSON.stringify(fav))}catch(e){}favDraw()}));favDraw();
// 도구
document.querySelectorAll('.sc-ttabs [role=tab]').forEach(t=>t.addEventListener('click',()=>{document.querySelectorAll('.sc-ttabs [role=tab]').forEach(x=>x.setAttribute('aria-selected',x===t));['eq','sys','solve','stat','base'].forEach(k=>$('scT-'+k).hidden=k!==t.dataset.t)}));
const num=id=>{const v=M.evaluate(prep($(id).value||'0'),scope());return typeof v==='number'?v:Number(v)};
const tb=rows=>'<table>'+rows.map(r=>'<tr><td>'+r[0]+'</td><td>'+r[1]+'</td></tr>').join('')+'</table>';
const cf=z=>{if(typeof z==='number')return fmt(z)+(fracOf(z)?' <small style="color:#5B6B82;font-weight:400">('+fracOf(z).split('  ')[0]+')</small>':'');const re=+z.re.toPrecision(10),im=+z.im.toPrecision(10);if(Math.abs(im)<1e-12)return fmt(re);return fmt(re)+(im<0?' − ':' + ')+fmt(Math.abs(im))+'i'};
$('eqDeg').addEventListener('change',e=>{$('eqDw').hidden=e.target.value!=='3';$('eqA').value='1';$('eqB').value=e.target.value==='3'?'-6':'-3';$('eqC').value=e.target.value==='3'?'11':'2';$('eqD').value='-6';$('eqGo').click()});
$('eqGo').addEventListener('click',()=>{try{const a=num('eqA'),b=num('eqB'),c=num('eqC');if(!a)throw new Error('a는 0이 아니어야 해요');let rows=[];
 if($('eqDeg').value==='2'){const D=b*b-4*a*c;rows.push(['판별식 D = b² − 4ac',fmt(D)+(D>0?' (서로 다른 두 실근)':D===0?' (중근)':' (서로 다른 두 허근)')]);
  if(D>=0){const s=Math.sqrt(D);rows.push(['x₁ = (−b + √D) / 2a',cf((-b+s)/(2*a))],['x₂ = (−b − √D) / 2a',cf((-b-s)/(2*a))])}else{const re=-b/(2*a),im=Math.sqrt(-D)/(2*a);rows.push(['x₁',fmt(re)+' + '+fmt(Math.abs(im))+'i'],['x₂',fmt(re)+' − '+fmt(Math.abs(im))+'i'])}
  rows.push(['두 근의 합 −b/a',cf(-b/a)],['두 근의 곱 c/a',cf(c/a)],['꼭짓점 (−b/2a, …)','('+fmt(-b/(2*a))+', '+fmt(c-b*b/(4*a))+')'])}
 else{const d=num('eqD');const r=M.polynomialRoot(d,c,b,a);r.forEach((z,i)=>rows.push(['x'+(i+1),cf(z)]))}
 $('eqOut').innerHTML=tb(rows)}catch(e){$('eqOut').textContent=e.message}});
function syGrid(){const n=+$('syN').value,V=['x','y','z'];const def=n===2?[[2,1,5],[1,-1,1]]:[[1,1,1,6],[2,-1,1,3],[1,2,-1,2]];let h='';for(let i=0;i<n;i++){h+='<div class="sc-row">';for(let j=0;j<n;j++)h+='<input id="sy'+i+j+'" value="'+def[i][j]+'" style="width:64px"> '+V[j]+(j<n-1?' +':' =');h+=' <input id="sy'+i+'r" value="'+def[i][n]+'" style="width:70px"></div>'}$('syGrid').innerHTML=h}
$('syN').addEventListener('change',()=>{syGrid();$('syGo').click()});syGrid();
$('syGo').addEventListener('click',()=>{try{const n=+$('syN').value,A=[],B=[];for(let i=0;i<n;i++){A.push([]);for(let j=0;j<n;j++)A[i].push(num('sy'+i+j));B.push([num('sy'+i+'r')])}
 const det=M.det(A);if(Math.abs(det)<1e-12){$('syOut').innerHTML='계수 행렬식이 0이라 해가 하나로 정해지지 않아요 (해가 없거나 무수히 많아요).';return}
 const x=M.lusolve(A,B);$('syOut').innerHTML=tb([['행렬식 det',fmt(det)]].concat(x.map((r,i)=>[['x','y','z'][i],cf(+r[0])])))}catch(e){$('syOut').textContent=e.message}});
$('soGo').addEventListener('click',()=>{try{const f=M.compile(prep($('soF').value));const F=x=>{const o=scope();o.x=x;return f.evaluate(o)};let x=num('soX0'),ok=0;
 for(let i=0;i<100;i++){const y=F(x),h=1e-7*(Math.abs(x)+1),d=(F(x+h)-F(x-h))/(2*h);if(!isFinite(y)||!isFinite(d)||d===0)break;const nx=x-y/d;if(Math.abs(nx-x)<1e-13*(Math.abs(x)+1)){x=nx;ok=1;break}x=nx}
 $('soOut').innerHTML=ok?tb([['x',cf(x)],['f(x) 확인',fmt(F(x))]]):'근을 찾지 못했어요. 시작값을 바꿔 보세요.'}catch(e){$('soOut').textContent='수식을 확인하세요 (예: x^2-2)'}});
$('stGo').addEventListener('click',()=>{const d=$('stIn').value.split(/[\s,;]+/).filter(Boolean).map(Number).filter(x=>!isNaN(x));if(!d.length){$('stOut').textContent='숫자를 넣어 주세요';return}
 const n=d.length,s=d.reduce((a,b)=>a+b,0),m=s/n,ss=d.reduce((a,b)=>a+(b-m)**2,0),srt=[...d].sort((a,b)=>a-b),med=n%2?srt[(n-1)/2]:(srt[n/2-1]+srt[n/2])/2;
 const cnt={};d.forEach(x=>cnt[x]=(cnt[x]||0)+1);const mx=Math.max(...Object.values(cnt)),mode=mx>1?Object.keys(cnt).filter(k=>cnt[k]===mx).join(', '):'없음';
 $('stOut').innerHTML=tb([['개수 n',n],['합계 Σx',fmt(s)],['평균 x̄',fmt(m)],['중앙값',fmt(med)],['최빈값',mode],['모분산 σ²',fmt(ss/n)],['모표준편차 σx',fmt(Math.sqrt(ss/n))],['표본분산 s²',n>1?fmt(ss/(n-1)):'–'],['표본표준편차 sx',n>1?fmt(Math.sqrt(ss/(n-1))):'–'],['최솟값 · 최댓값',fmt(srt[0])+' · '+fmt(srt[n-1])],['제곱합 Σx²',fmt(d.reduce((a,b)=>a+b*b,0))]])});
$('bsGo').addEventListener('click',()=>{try{const b=+$('bsFrom').value,t=$('bsIn').value.trim().replace(/^0[xbo]/i,'').toLowerCase();if(!t)throw 0;const neg=t[0]==='-',body=neg?t.slice(1):t;const dig='0123456789abcdef'.slice(0,b);if(![...body].every(c=>dig.includes(c)))throw new Error(b+'진수에 쓸 수 없는 글자가 있어요');
 let v=0n;for(const c of body)v=v*BigInt(b)+BigInt(dig.indexOf(c));if(neg)v=-v;const g=(x,r)=>(x<0n?'-':'')+(x<0n?-x:x).toString(r).toUpperCase();
 $('bsOut').innerHTML=tb([['2진수 (BIN)',g(v,2)],['8진수 (OCT)',g(v,8)],['10진수 (DEC)',g(v,10)],['16진수 (HEX)',g(v,16)]])}catch(e){$('bsOut').textContent=e&&e.message?e.message:'수를 넣어 주세요'}});
setAng(ang);drawHist();preview();$('eqGo').click();$('syGo').click();$('stGo').click();$('bsGo').click();$('soGo').click();
window.addEventListener('load',()=>{preview();if(!$('scP-f').hidden)texForms()});
})();
</script>'''

def faq_block():
    return ('<h2 id="faq">자주 묻는 질문</h2>' + ''.join(f'<details class="faq"><summary>{q}</summary><div>{a}</div></details>' for q, a in FAQ))

ART = f'''<section class="card sc-help"><div class="sc-by"><span>작성 <b>홍라이프 계산기</b></span><span>확인 <b>{DATE}</b></span><span>계산 엔진 <b>math.js</b> · 수식 표시 <b>KaTeX</b></span></div>
<p><b>한 줄 요약:</b> 이 <b>온라인 공학용 계산기</b>는 카시오 fx-991·fx-570과 비슷한 자판에, 입력한 수식이 교과서처럼 그대로 보여요. 분수·로그·삼각함수·순열조합은 자판으로, 2·3차 방정식·연립방정식·f(x)=0·통계·진법 변환은 아래 탭으로 바로 풀 수 있어요. 오른쪽에서 계산 기록, 변수(A~F, X, Y, M), 공식 16개를 불러 써요.</p>
<h2 id="feat">온라인 공학계산기로 할 수 있는 것 — SOLVE·적분·복소수·분수까지</h2>
<div class="scroll"><table><thead><tr><th>기능</th><th>입력 예</th><th>결과</th></tr></thead><tbody>
<tr><td>삼각함수 (도)</td><td><code>sin(30)+cos(60)</code></td><td>1</td></tr>
<tr><td>역삼각함수</td><td>SHIFT → sin⁻¹ <code>asin(0.5)</code></td><td>30</td></tr>
<tr><td>상용로그 · 자연로그</td><td><code>log10(1000)</code>, <code>ln(e^2)</code></td><td>3, 2</td></tr>
<tr><td>밑이 있는 로그</td><td><code>log(8, 2)</code></td><td>3</td></tr>
<tr><td>제곱근 · 세제곱근 · n제곱근</td><td><code>√(144)</code>, <code>cbrt(27)</code>, <code>nthRoot(32,5)</code></td><td>12, 3, 2</td></tr>
<tr><td>분수 계산</td><td><code>1/3+1/4</code></td><td>0.583333333333 (분수 7/12)</td></tr>
<tr><td>지수 표기</td><td><code>6.02E23×2</code></td><td>1.204×10^24</td></tr>
<tr><td>팩토리얼 · 순열 · 조합</td><td><code>5!</code>, <code>nPr(10,3)</code>, <code>nCr(10,3)</code></td><td>120, 720, 120</td></tr>
<tr><td>최대공약수 · 최소공배수</td><td><code>gcd(84,126)</code>, <code>lcm(4,6)</code></td><td>42, 12</td></tr>
<tr><td>퍼센트</td><td><code>250×15%</code></td><td>37.5</td></tr>
<tr><td>2차 방정식</td><td>방정식 탭: x² − 3x + 2 = 0</td><td>x = 2, 1</td></tr>
<tr><td>연립방정식</td><td>2x + y = 5, x − y = 1</td><td>x = 2, y = 1</td></tr>
<tr><td>정적분 ∫</td><td><code>integ(x^2, 0, 3)</code></td><td>9</td></tr>
<tr><td>미분계수 d/dx</td><td><code>deriv(x^3, 2)</code></td><td>12</td></tr>
<tr><td>합 Σ · 곱 Π</td><td><code>sigma(x^2, 1, 10)</code>, <code>prodx(x, 1, 5)</code></td><td>385, 120</td></tr>
<tr><td>도·분·초 °′″</td><td><code>dms(30, 15, 0)</code> / SHIFT → →DMS</td><td>30.25 / 30° 15′ 0″</td></tr>
<tr><td>극좌표 Pol · 직교좌표 Rec</td><td><code>pol(3, 4)</code>, <code>rec(2, 60)</code></td><td>[5, 53.13010235], [1, 1.732050808]</td></tr>
<tr><td>복소수</td><td><code>sqrt(-4)</code>, <code>(2+3i)(1-i)</code></td><td>2i, 5 + i</td></tr>
<tr><td>행렬</td><td><code>det([[1,2],[3,4]])</code>, <code>inv([[2,0],[0,4]])</code></td><td>-2, [[0.5, 0], [0, 0.25]]</td></tr>
<tr><td>물리 상수 · 단위 변환</td><td>CONST → 빛의 속도 c, CONV → 인치 → cm</td><td>299792458, ×2.54</td></tr>
<tr><td>CALC (변수 바꿔 가며)</td><td><code>A^2+B</code> → CALC → A, B 입력</td><td>값을 바꿀 때마다 바로 계산</td></tr>
</tbody></table></div>
<h2 id="keys">공학용 계산기 사용법 (카시오 fx-991·fx-350ES 자판과 같은 방식)</h2>
<div class="scroll"><table><thead><tr><th>키</th><th>하는 일</th></tr></thead><tbody>
<tr><td><b>SHIFT</b> (노란색)</td><td>버튼 위의 노란 글씨 기능을 써요. 예: SHIFT → sin = sin⁻¹, SHIFT → log = 10ˣ, SHIFT → ÷ = nCr</td></tr>
<tr><td><b>ALPHA</b> (분홍색)</td><td>분홍 글씨의 변수 A~F, X, Y, M을 입력해요.</td></tr>
<tr><td><b>STO / RCL</b></td><td>STO 다음 변수 버튼을 누르면 바로 앞 결과(Ans)를 저장하고, RCL 다음 변수 버튼은 그 변수를 넣어요.</td></tr>
<tr><td><b>Ans · PreAns</b></td><td>Ans는 바로 앞 결과, PreAns는 그 전 결과예요. 결과가 나온 뒤 + − × ÷를 누르면 Ans가 자동으로 앞에 붙어요.</td></tr>
<tr><td><b>S⇔D</b></td><td>결과를 분수 ↔ 소수로 바꿔 보여 줘요.</td></tr>
<tr><td><b>MODE</b></td><td>각도 단위를 DEG → RAD → GRA 순서로 바꿔요.</td></tr>
<tr><td><b>M+ / M−</b></td><td>결과를 메모리 M에 더하거나 빼요 (영수증 합계처럼 누적할 때).</td></tr>
<tr><td><b>CALC / SOLVE</b></td><td>CALC는 수식 속 변수(A, B, X …) 칸을 띄워 값만 바꿔 가며 계산해요. SHIFT → SOLVE는 지금 수식을 f(x)=0으로 보고 근을 찾아요.</td></tr>
<tr><td><b>∫dx · d/dx · Σ</b></td><td>정적분, 한 점의 미분계수, 합을 구해요. 식 안의 변수는 x로 써요.</td></tr>
<tr><td><b>CONST / CONV</b></td><td>오른쪽 '상수·단위' 탭이 열려요. 상수는 누르면 수식에 들어가고, 단위 변환은 지금 수식 결과에 바로 적용돼요.</td></tr>
<tr><td><b>ENG</b></td><td>결과를 10³ 단위(킬로·메가·밀리…)에 맞춘 공학 표기로 보여 줘요. SHIFT → ←ENG는 지수를 3씩 낮춰요.</td></tr>
<tr><td><b>×10ˣ</b></td><td>지수 표기 E를 넣어요. 3E8 = 3 × 10⁸.</td></tr>
<tr><td><b>DEL / AC</b></td><td>DEL은 한 칸(함수는 통째로) 지우고, AC는 수식을 모두 지워요.</td></tr>
</tbody></table></div>
<p>키보드도 그대로 돼요. 숫자·+ − * / ^ ( )를 치고 <code>Enter</code>는 =, <code>Backspace</code>는 DEL, <code>Esc</code>는 AC예요.</p>
<h2 id="angle">각도 모드 DEG · RAD · GRA</h2>
<div class="scroll"><table><thead><tr><th>모드</th><th>한 바퀴</th><th>sin(30)</th><th>언제 쓰나</th></tr></thead><tbody>
<tr><td>DEG (도)</td><td>360°</td><td>0.5</td><td>중·고등 수학, 측량, 일상 각도</td></tr>
<tr><td>RAD (라디안)</td><td>2π</td><td>−0.988031624093</td><td>미적분, 물리, 공학 계산</td></tr>
<tr><td>GRA (그레이드)</td><td>400grad</td><td>0.453990499740</td><td>일부 측량 분야</td></tr>
</tbody></table></div>
<p>sin·cos 결과가 이상하면 거의 항상 각도 모드 문제예요. 라디안으로 넣고 싶은데 DEG 모드라면 <code>sin(pi/6)</code>처럼 써도 RAD로 바꿔야 0.5가 나와요.</p>
<h2 id="order">계산 순서 — 틀리기 쉬운 것</h2>
<ul><li><code>-3^2 = -9</code> : 거듭제곱이 부호보다 먼저예요. 9를 원하면 <code>(-3)^2</code>.</li>
<li><code>2^3^2 = 512</code> : 거듭제곱은 오른쪽부터 (2^9).</li>
<li><code>6/2(1+2) = 9</code> : 곱셈과 나눗셈은 왼쪽부터 차례로. 분모 전체를 원하면 <code>6/(2(1+2))</code>.</li>
<li><code>2π</code>, <code>3(4+1)</code> : 곱하기 기호를 빼도 곱셈으로 계산해요.</li></ul>
<h2 id="eqhow">방정식·연립방정식·통계 탭 쓰는 법</h2>
<ul><li><b>방정식 (2·3차)</b>: 계수만 넣으면 판별식, 두 근, 근의 합·곱, 꼭짓점까지 보여 줘요. 3차는 실근과 허근을 모두 구해요. 예: x³ − 6x² + 11x − 6 = 0 → 1, 2, 3.</li>
<li><b>연립방정식</b>: 2원·3원 1차 연립방정식을 행렬로 풀어요. 예: x + y + z = 6, 2x − y + z = 3, x + 2y − z = 2 → x = 1, y = 2, z = 3.</li>
<li><b>f(x)=0 풀기</b>: 카시오의 SOLVE처럼 시작값 근처의 근을 뉴턴법으로 찾아요. 예: x³ − 2x − 5 = 0 → x ≈ 2.0945514815.</li>
<li><b>통계</b>: 점수를 붙여 넣으면 평균, 중앙값, 최빈값, 모·표본 표준편차(σx, sx)를 한 번에 보여 줘요.</li>
<li><b>진법 변환</b>: 2·8·10·16진수를 서로 바꿔요. 아주 큰 수도 정확하게 바꿔요. 예: 255 → 11111111(2) → FF(16).</li></ul>
<h2 id="exam">시험장 계산기 안내</h2>
<p>기사·산업기사·기능사 같은 국가기술자격 시험장에서는 휴대폰과 온라인 계산기를 쓸 수 없고, 큐넷(Q-net)이 공지한 허용 기종의 실물 공학용 계산기만 가져갈 수 있어요. 시험 전에는 큐넷 공지에서 내 계산기 기종을 꼭 확인하세요. 이 온라인 공학용 계산기는 같은 순서로 눌러 풀이를 연습하고 답을 확인하는 데 쓰면 좋아요.</p>
{faq_block()}
<p class="note">출처·참고 ({DATE} 확인): <a href="https://support.casio.com/ko/manual/004/fx-570_991EX_KO.pdf" rel="nofollow">카시오 fx-570·991EX 한국어 설명서</a> · <a href="https://www.q-net.or.kr/" rel="nofollow">큐넷(Q-net) 국가기술자격 안내</a> · 계산 엔진 <a href="https://mathjs.org/" rel="nofollow">math.js</a>, 수식 표시 <a href="https://katex.org/" rel="nofollow">KaTeX</a>. 결과는 참고용이며, 아주 큰 수나 아주 작은 수는 반올림 오차가 생길 수 있어요.</p>
<h3>함께 쓰면 좋은 계산기</h3><ul><li><a href="fraction.html">분수 계산기</a> — 대분수·통분 풀이</li><li><a href="root-power.html">제곱근·지수 계산기</a></li><li><a href="percent.html">퍼센트 계산기</a></li></ul>
</section>'''


def main():
    s = open(os.path.join(ORIG, 'ko/sci-calc.html'), encoding='utf-8').read()
    head, rest = s.split('</head>', 1)
    head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', head, count=1)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + TITLE, head, count=1)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + DESC, head, count=1)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', head, flags=re.S)
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": "온라인 공학용 계산기", "url": URL, "description": DESC,
           "applicationCategory": "EducationalApplication", "operatingSystem": "Any", "inLanguage": "ko-KR",
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"},
           "featureList": ["삼각함수(DEG·RAD·GRA)", "로그·지수", "분수 결과", "순열·조합", "2·3차 방정식", "연립방정식", "f(x)=0 풀기", "통계 표준편차", "진법 변환", "변수·기록·공식집"]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "홍라이프 계산기", "item": "https://honglifecalc.com/ko/"},
              {"@type": "ListItem", "position": 2, "name": "온라인 공학용 계산기", "item": URL}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
    head += ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)
    head += '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">' + CSS
    b0 = rest.find('<div class="wrap">') + len('<div class="wrap">')
    i = rest.find('<nav class="calc-index"')
    top = ('<header class="top"><h1><b>온라인 공학용 계산기</b></h1><p>설치 없는 온라인 계산기예요. 카시오 공학용 계산기처럼 누르면 수식이 교과서처럼 보이고 답이 바로 나와요. '
           '분수·로그·삼각함수부터 방정식·연립방정식·표준편차·진법까지, 설치 없이 무료로 써요.</p></header>')
    tail = rest[i:]
    tail = re.sub(r'<script src="/assets/hl-viz\.js[^"]*"[^>]*></script>', '', tail)
    tail = re.sub(r"<script>\s*\(function\(\)\{\s*'use strict';\s*var \$=function\(id\).*?</script>", '', tail, flags=re.S)
    page = head + '</head>' + rest[:b0] + top + APP + JS + ART + tail
    assert 'id="scIn"' in page and 'polynomialRoot' in page and 'FAQPage' in page
    out = os.path.join(OUT, 'ko/sci-calc.html')
    open(out, 'w', encoding='utf-8').write(page)
    print(out, len(page))


main()
