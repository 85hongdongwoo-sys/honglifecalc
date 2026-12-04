"""공학용 계산기(21개 언어, 공통 parse() 스크립트) 두 가지 오류 고치기 — 배포 때 실행 (2026-12-04).
1) 삼각함수 반올림 찌꺼기: DEG에서 cos(90)=6.123234e-17, sin(180)=1.2246468e-16, tan(90)=1.63e+16 으로 나왔다.
   → 각도를 360°로 줄인 뒤 계산하고 |값|<1e-14 는 0으로, cos≈0 인 tan 은 '정의되지 않음'(—)으로.
   (cos 90° = 0, sin 180° = 0, tan 90° 정의 안 됨: 삼각함수 정의 그대로)
2) 소수점이 쉼표인 언어(nl·de·fr·it·pt·es·ru·tr·pl·id·vi·sv·da·nb 등)에서 '2,5' 를 입력하면 '입력 확인'이 떴다
   (쉼표를 함수 인수 구분자로만 읽음). → 그 페이지 언어가 쉼표 소수점이면 숫자 사이 쉼표를 소수점으로 읽는다.
   단 root(3,27)·logb(2,8)·nCr(5,2)·nPr(5,2) 괄호 안의 쉼표는 그대로 인수 구분자. 세미콜론(;)도 인수 구분자로 받는다.
Usage: python3 build/patch_sci_calc.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
REPL = [
    ("const FN={sin:x=>Math.sin(K(x)),cos:x=>Math.cos(K(x)),tan:x=>Math.tan(K(x)),",
     "const Z=v=>Math.abs(v)<1e-14?0:v,KR=x=>deg?K(((x%360)+360)%360):x;"
     "const FN={sin:x=>Z(Math.sin(KR(x))),cos:x=>Z(Math.cos(KR(x))),tan:x=>{const c=Math.cos(KR(x));return Math.abs(c)<1e-14?NaN:Z(Math.sin(KR(x))/c)},"),
    ("function parse(src){\n  const s=src.",
     "const DCF=t=>{if(!(1.5).toLocaleString(LANG).includes(','))return t.replace(/;/g,',');const st=[];let o='';"
     "for(let j=0;j<t.length;j++){const c=t[j];if(c=='('){const m=/[a-zA-Z]+$/.exec(o);st.push(!!(m&&/^(root|logb|nCr|nPr)$/.test(m[0])));o+=c}"
     "else if(c==')'){st.pop();o+=c}else if(c==';')o+=',';"
     "else if(c==','&&!st[st.length-1]&&/\\d/.test(t[j-1]||'')&&/\\d/.test(t[j+1]||''))o+='.';else o+=c}return o};\n"
     "function parse(src){src=DCF(src);\n  const s=src."),
]
n = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(d, f)
        s = open(p, encoding='utf-8').read()
        if REPL[0][0] in s and REPL[1][0] in s and 'const DCF=' not in s:
            for a, b in REPL:
                s = s.replace(a, b, 1)
            open(p, 'w', encoding='utf-8').write(s); n += 1
print('scientific calculator trig/decimal-comma fixed', n)
