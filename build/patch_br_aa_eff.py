"""브라질 계산기: 연 이율(% ao ano)을 12로 나눠 월 이율로 쓰던 오류를 고친다 — 배포 때 실행 (2026-12-15).
브라질에서 '% ao ano'(CDB·Tesouro·Selic·대출 CET)는 복리 실효 연이율이라 월 이율 = (1 + 연이율)^(1/12) − 1 이다.
근거(2026-12-15 확인): Tesouro Direto 'Cálculo da Rentabilidade – Tesouro Selic'(연 환산이 252영업일 복리),
Resolução CMN 4.881/2020 art. 4º(CET는 연 백분율, 할인 지수 (dj−d0)/365 복리).
대상(같은 코드): /br/calculadora-aposentadoria.html, /br/calculadora-meta-de-economia.html, /br/calculadora-quitar-dividas.html
(/br/calculadora-juros-compostos.html 은 overlay에서 따로 고침 — 실효/명목/월 선택).
Usage: python3 build/patch_br_aa_eff.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
JOBS = {
    'calculadora-aposentadoria.html': [("i=num('r')/1200;", "i=Math.pow(1+num('r')/100,1/12)-1;")],
    'calculadora-meta-de-economia.html': [("i=num('r')/1200,", "i=Math.pow(1+num('r')/100,1/12)-1,"),
                                          ('<span>Taxa de juros anual (%)</span>', '<span>Taxa de juros anual efetiva (%)</span>')],
    'calculadora-quitar-dividas.html': [("i=num('a')/1200,", "i=Math.pow(1+num('a')/100,1/12)-1,"),
                                        ('<span>Taxa de juros anual (%)</span>', '<span>Taxa de juros anual efetiva (%)</span>')],
}
n = 0
for f, reps in JOBS.items():
    p = os.path.join(root, 'br', f)
    if not os.path.isfile(p):
        continue
    s = open(p, encoding='utf-8').read()
    t = s
    for a, b in reps:
        t = t.replace(a, b, 1)
    if t != s:
        open(p, 'w', encoding='utf-8').write(t); n += 1
print('BR effective annual rate fixed', n)
