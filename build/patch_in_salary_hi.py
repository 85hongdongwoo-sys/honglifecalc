"""힌디 인핸드 연봉 계산기(/hi/salary-in-hand-calculator.html) 계산 수정 — 배포 때 실행 (2026-12-11).
1) 신세제(s.202)에서는 직업세(professional tax, s.19(1) 표 1번)를 과세소득에서 빼지 않는다 → ti=gross-75000-pt 를 gross-75000(급여보다 크지 않게)로.
2) EPF 의무 임금 상한 ₹15,000 → ₹25,000 (2026-09-17 시행): 계산식, 선택지 문구, 본문/FAQ 문구.
3) 할증세(surcharge) 구간 경계의 marginal relief 추가 (₹50 lakh / ₹1 crore / ₹2 crore).
근거 (2026-12-11 확인): incometaxindia.gov.in Income-tax Act 2025 s.202 (https://www.incometaxindia.gov.in/w/section-202-78),
s.19 (https://www.incometaxindia.gov.in/w/section-19-206); 노동부/PIB 2026-09-16
(https://www.labour.gov.in/static/uploads/2026/09/4f607a88c5342aeb980c6b999997caab.pdf); Finance Bill 2026 cl.3
(https://egazette.gov.in/WriteReadData/2026/269757.pdf).
영어판 /in/salary-in-hand-calculator.html 은 overlay 로 따로 고쳐져 있어 이 스크립트는 건드리지 않는다.
Usage: python3 build/patch_in_salary_hi.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
p = os.path.join(root, 'hi', 'salary-in-hand-calculator.html')
REP = [
    ("m=='cap'?Math.min(basic/12,15000)*.12", "m=='cap'?Math.min(basic/12,25000)*.12"),
    ("const ti=Math.max(0,gross-75000-pt);let tax=newTax(ti);tax+=sur(ti,tax,1);tax*=1.04;",
     "const ti=Math.max(0,gross-Math.min(75000,gross));let tax=newTax(ti);tax+=sur(ti,tax,1);"
     "for(const th of [20000000,10000000,5000000]){if(ti>th){const a=newTax(th);tax=Math.min(tax,a+sur(th,a,1)+ti-th);break}}tax*=1.04;"),
    ('<option value="cap">₹15,000 बेसिक पर सीमित (₹1,800/माह)</option>',
     '<option value="cap">₹25,000 बेसिक पर सीमित (₹3,000/माह)</option>'),
    ('कई कंपनियाँ ₹15,000 बेसिक पर सीमित रखती हैं।',
     'कई कंपनियाँ इसे वेतन सीमा पर रोकती हैं — 17 सितंबर 2026 से यह सीमा ₹25,000 है (पहले ₹15,000)।'),
    ('कानूनन EPF ₹15,000 मासिक वेतन तक अनिवार्य है;',
     'कानूनन EPF ₹25,000 मासिक वेतन तक अनिवार्य है (17 सितंबर 2026 से; पहले ₹15,000);'),
    ('कर योग्य आय लगभग ₹10.65 लाख', 'कर योग्य आय लगभग ₹10.67 लाख'),
]
n = 0
if os.path.exists(p):
    s = open(p, encoding='utf-8').read(); o = s
    for a, b in REP:
        if b not in s:
            s = s.replace(a, b)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s); n = 1
print('hi salary-in-hand fixed', n)
