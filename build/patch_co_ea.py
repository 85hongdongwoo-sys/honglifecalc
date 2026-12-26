"""Colombia: tasas E.A. (efectiva anual) — 배포 때 실행 (2026-12-02).
콜롬비아는 대출·카드·주택담보 금리를 효과 연이율(E.A.)로 고시하는데(금융감독청 Superfinanciera의 IBC도 E.A.),
원본 대출 상환표·임대 vs 구매 계산기는 연이율을 12로 나눠(명목) 월이율로 써서 이자를 과대 계산했다.
월이율 = (1+E.A.)^(1/12) − 1 로 고치고 입력 이름에 E.A.를 밝힌다. (부채 상환 계산기는 overlay에서 이미 고침.)
근거: Superintendencia Financiera, Interés Bancario Corriente (efectivo anual), 2026-12-02 확인.
Usage: python3 build/patch_co_ea.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
FIX = {
    'co/calculadora-tabla-amortizacion.html': [
        ("i=num('r')/1200", "i=Math.pow(1+num('r')/100,1/12)-1"),
        ('<span>Tasa de interés anual (%)</span>', '<span>Tasa de interés efectiva anual – E.A. (%)</span>'),
        ('Compara siempre el CAT o la TAE, que incluyen comisiones.',
         'En Colombia la tasa se expresa como efectiva anual (E.A.); aquí se convierte a mensual con (1 + E.A.)^(1/12) − 1. Compara también seguros y comisiones.'),
        ('Pago mensual: $2.066.523.', 'Pago mensual: $1.996.479.'),
    ],
    'co/calculadora-alquilar-o-comprar.html': [
        ("i=num('mr')/1200", "i=Math.pow(1+num('mr')/100,1/12)-1"),
        ('<span>Tipo de interés hipoteca (%)</span>', '<span>Tasa del crédito hipotecario E.A. (%)</span>'),
        ('Patrimonio si compras: $1.026.984.440.', 'Patrimonio si compras: $1.038.733.385.'),
    ],
}
n = 0
for rel, reps in FIX.items():
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        continue
    s = open(p, encoding='utf-8').read()
    if reps[0][1] in s:
        continue
    for a, b in reps:
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s); n += 1
print('co E.A. rate fixed', n)
