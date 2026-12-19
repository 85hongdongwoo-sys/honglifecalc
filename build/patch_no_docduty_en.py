"""노르웨이 영어 dokumentavgift 계산기 반올림·최소액 고치기 — 배포 때 실행 (2026-12-19).
원본은 d=Math.round(v*.025)라서 Kartverket 규칙(과세표준 1 000 kr 미만 버림, 세액 10 kr 미만 버림, 최소 250 kr)을 안 따랐다
(예: 4 725 000 kr → 118 125 kr, 맞는 값 118 120 kr). 등기 수수료 기본값 0 → 1 090 kr(skjøte 545 + pantedokument 545, 2026).
근거: Kartverket "Dokumentavgift ved overføring av fast eigedom", "Tinglysingsgebyr" (2026-12-19 확인).
같은 오류를 /no/dokumentavgift-kalkulator.html 은 보강 페이지(build/pages/no_dokumentavgift.py)에서 고쳤다.
Usage: python3 build/patch_no_docduty_en.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
p = os.path.join(root, 'no', 'document-duty-calculator.html')
R = [("r=t==='bor'?0:.025,d=Math.round(v*r),f=num('f');",
      "r=t==='bor'?0:.025,g=t==='bor'?0:Math.floor(v/1000)*1000,f=num('f');let d=t==='bor'?0:Math.floor(g/1000*25/10)*10;if(t!=='bor'&&v>0&&d<250)d=250;"),
     ("pc(r,1)+' of '+mf(v))", "pc(r,1)+' of '+mf(g))"),
     ("['Duty base',mf(t==='bor'?0:v)]", "['Duty base (rounded down to 1,000)',mf(g)]"),
     ('<input id="f" inputmode="decimal" value="0">', '<input id="f" inputmode="decimal" value="1,090">'),
     ("Enter Kartverket’s fees for the deed and mortgage if you want them in the total.",
      "Kartverket’s 2026 fee is NOK 545 for the deed and NOK 545 for a mortgage deed (1,090 together). Set 545 if you have no mortgage.")]
n = 0
if os.path.exists(p):
    s = open(p, encoding='utf-8').read()
    for a, b in R:
        if a in s:
            s = s.replace(a, b, 1); n += 1
    open(p, 'w', encoding='utf-8').write(s)
print('no document duty (en) fixes', n)
