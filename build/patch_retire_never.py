"""노후 자금(은퇴 저축) 계산기 — 39페이지 공통 오류 고치기, 배포 때 실행 (2026-12-06).
1) 목표에 끝내 닿지 않을 때 '이 상환액으로는 빚을 다 갚지 못해요'(대출 계산기 문구)가 나왔다.
   → 저축 계산기에 맞게 '이 저축액으로는 목표에 닿지 않아요'로 (각 페이지 언어).
2) 인출률(%)을 0으로 넣으면 필요 금액이 '∞'로 나왔다. → '—'로 표시.
대상: tgt=num('E')/(num('w')/100) 계산식을 가진 페이지 (overlay로 계산식을 바꾼 /sg/ 페이지 포함).
Usage: python3 build/patch_retire_never.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
NEVER = {
    'Never at this payment': 'Not reached at this saving rate',
    'Với số tiền này khoản nợ không bao giờ trả hết': 'Không đạt mục tiêu với mức tiết kiệm này',
    'Jamais remboursé avec cette mensualité': 'Objectif jamais atteint avec cette épargne',
    'Con esta cuota nunca terminas de pagar': 'Con este ahorro no llegas a la meta',
    'Mit dieser Rate nie getilgt': 'Mit dieser Sparrate nie erreicht',
    'Aldrig med denna betalning': 'Nås aldrig med detta sparande',
    'بهذا القسط لن يُسدَّد الدين أبداً': 'لن تصل إلى المبلغ بهذا الادخار',
    'Tidak akan dengan bayaran ini': 'Tidak tercapai dengan simpanan ini',
    '以此金額永遠還不完': '以此儲蓄金額無法達到目標',
    'この返済額では完済できません': 'この積立額では目標に届きません',
    'Dengan cicilan ini utang tidak akan lunas': 'Dengan tabungan ini target tidak tercapai',
    'Con questa rata il debito non si estingue mai': 'Con questo risparmio l’obiettivo non si raggiunge',
    'इस किस्त से कर्ज़ कभी खत्म नहीं होगा': 'इस बचत से लक्ष्य तक नहीं पहुँचेंगे',
    'Bu ödemeyle asla': 'Bu birikimle hedefe ulaşılamaz',
    'Com esta prestação a dívida nunca acaba': 'Com esta poupança não chega à meta',
    '按此还款额永远还不清': '按此储蓄额无法达到目标',
    'Met dit bedrag wordt de schuld nooit afgelost': 'Met deze inleg wordt het doel niet bereikt',
    'Aldrig med denne ydelse': 'Nås aldrig med denne opsparing',
    'Aldri med dette beløpet': 'Nås aldri med denne sparingen',
    'Com essa parcela a dívida nunca acaba': 'Com essa poupança você não chega à meta',
}
CALC = "function calc(){const tgt=num('E')/(num('w')/100),"
CALC_FIX = "function calc(){if(!(num('w')>0))return big(O.tgt,'—','');const tgt=num('E')/(num('w')/100),"
MARK = ("tgt=num('E')/(num('w')/100)", "tgt=need/w;let b=S,k=0;while(b<tgt&&k<1200)")
n = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(d, f)
        s = open(p, encoding='utf-8').read()
        if not any(m in s for m in MARK):
            continue
        t = s.replace(CALC, CALC_FIX, 1)
        for a, b in NEVER.items():
            t = t.replace(f'"never": "{a}"', f'"never": "{b}"', 1)
        if t != s:
            open(p, 'w', encoding='utf-8').write(t); n += 1
print('retirement calculator never-text / 0% fixed', n)
