#!/usr/bin/env python3
"""복리·대출 공용 엔진(/g.js) 쪽 (2026-12-27)
1) 글자표가 없어 칸 이름이 영어로, 금액 앞에 undefined 가 나오던 28쪽(17개 언어)에 그 언어 글자·통화·기본값을 넣는다.
2) 쉼표를 소수점으로 쓰는 언어의 입력 읽기를 고친다 (12,5 → 12.5, 1.000.000 → 1000000).
3) 움직이는 그림(overlay/assets/quake3d/money.js) 단추를 붙인다 — CHART 에 적은 쪽만.
사용: python3 build/patch_money.py _site   (patch_redesign 뒤, patch_minify 앞)"""
import hashlib, json, os, re, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else '_site'
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEYS = ['Loan amount', 'Interest rate (% per year)', 'Term (years)', 'Repayment type', 'Fixed payment (amortizing)', 'Flat rate', 'Balance after year ', 'Monthly payment', 'Total interest ', 'Total paid ', 'Principal', 'Total interest', 'Total of payments',
        'Flat-rate loans charge interest on the original amount every month, so the real annual rate is much higher than the quoted rate.',
        'Initial deposit', 'Monthly contribution', 'Annual return (%)', 'Years', 'Tax on gains (%)', 'Year ', 'Future value', 'You put in ', 'Growth ', 'Total contributions', 'Investment growth', 'after tax', 'Ending balance',
        'Returns are compounded monthly and are not guaranteed. Try a lower rate to stress-test your plan.']
# 언어: [지역, 통화(앞, 뒤, 소수 자리), 기본값, 글자 28개]
L = {
 'ko': ['ko-KR', ('', '원', 0), dict(amt=300000000, rate=4, yrs=30, p=10000000, m=300000, crate=7, cyrs=20), ['대출 금액 (원)', '이자율 (연 %)', '기간 (년)', '갚는 방법', '원리금균등 (매달 같은 금액)', '고정 이자 (원금 전체 기준)', '{n}년 뒤 남은 빚', '매달 내는 돈', '총이자 ', '모두 갚는 돈 ', '빌린 돈', '총이자', '모두 갚는 돈', '고정 이자 방식은 갚은 원금이 있어도 처음 빌린 금액 전체에 이자를 매기기 때문에, 실제 이자율은 표시된 숫자보다 훨씬 높습니다.', '처음 넣는 돈 (원)', '매달 넣는 돈 (원)', '1년 수익률 (%)', '기간 (년)', '수익에 붙는 세금 (%)', '{n}년 뒤', '마지막에 받는 돈', '넣은 돈 ', '불어난 돈 ', '넣은 돈', '불어난 돈', '세금 뺀 금액', '마지막에 받는 돈', '매달 복리로 계산한 값이며 수익을 보장하지 않습니다. 수익률을 낮춰서도 확인해 보세요. 예금·적금 이자에는 보통 15.4% 세금이 붙습니다.']],
 'ja': ['ja-JP', ('', '円', 0), dict(amt=30000000, rate=1.5, yrs=35, p=1000000, m=30000, crate=5, cyrs=20), ['借入額（円）', '金利（年%）', '返済期間（年）', '返済方法', '元利均等返済（毎月同額）', 'アドオン方式（元金全額に利息）', '{n}年後の残高', '毎月の返済額', '利息合計 ', '総返済額 ', '元金', '利息合計', '総返済額', 'アドオン方式は返済が進んでも最初の借入額全体に利息がかかるため、実際の金利は表示より大幅に高くなります。', '最初に入れる金額（円）', '毎月の積立額（円）', '年間の利回り（%）', '期間（年）', '利益にかかる税金（%）', '{n}年後', '最終的な金額', '積立元本 ', '増えた金額 ', '積立元本', '増えた金額', '税引き後', '最終的な金額', '毎月複利で計算した目安で、利益を保証するものではありません。低めの利回りでも試してみてください。']],
 'zh-hant': ['zh-TW', ('NT$', '', 0), dict(amt=1000000, rate=3, yrs=7, p=100000, m=5000, crate=5, cyrs=20), ['貸款金額（元）', '年利率（%）', '期限（年）', '還款方式', '本息平均攤還（每月相同）', '固定費率（以原始本金計息）', '第 {n} 年底餘額', '每月還款', '總利息 ', '還款總額 ', '本金', '總利息', '還款總額', '固定費率每月都用原始本金計息，所以實際年利率會比標示的高很多。', '一開始投入（元）', '每月投入（元）', '年報酬率（%）', '年數', '獲利稅率（%）', '第 {n} 年', '期末金額', '投入本金 ', '增加金額 ', '投入本金', '增加金額', '稅後', '期末金額', '以每月複利試算，不保證獲利。建議也用較低的報酬率試算看看。']],
 'ru': ['ru-RU', ('', ' ₽', 2), dict(amt=1000000, rate=18, yrs=5, p=100000, m=10000, crate=10, cyrs=10), ['Сумма кредита, ₽', 'Ставка, % годовых', 'Срок, лет', 'Способ погашения', 'Аннуитетный (равные платежи)', 'Плоская ставка (на всю сумму)', 'Остаток, год {n}', 'Ежемесячный платёж', 'Проценты ', 'Всего выплат ', 'Сумма кредита', 'Проценты', 'Всего выплат', 'При плоской ставке проценты каждый месяц считают на всю первоначальную сумму, поэтому реальная ставка намного выше указанной.', 'Начальная сумма, ₽', 'Пополнение в месяц, ₽', 'Доходность, % годовых', 'Срок, лет', 'Налог на доход, %', 'Год {n}', 'Сумма в конце срока', 'Вложено ', 'Доход ', 'Вложено', 'Доход', 'после налога', 'Итого', 'Расчёт с ежемесячной капитализацией, доход не гарантирован. Проверьте и более низкую ставку.']],
 'de': ['de-DE', ('', ' €', 2), dict(amt=20000, rate=6, yrs=5, p=5000, m=200, crate=5, cyrs=20), ['Kreditbetrag (€)', 'Zinssatz (% pro Jahr)', 'Laufzeit (Jahre)', 'Rückzahlung', 'Annuität (gleiche Rate)', 'Pauschalzins (auf die volle Summe)', 'Restschuld nach Jahr {n}', 'Monatliche Rate', 'Zinsen gesamt ', 'Gesamt gezahlt ', 'Kreditbetrag', 'Zinsen gesamt', 'Gesamt gezahlt', 'Beim Pauschalzins werden die Zinsen jeden Monat auf den ursprünglichen Betrag berechnet. Der tatsächliche Zinssatz ist deshalb deutlich höher als angegeben.', 'Anfangsbetrag (€)', 'Sparrate pro Monat (€)', 'Rendite pro Jahr (%)', 'Jahre', 'Steuer auf Gewinne (%)', 'Jahr {n}', 'Endkapital', 'Eingezahlt ', 'Zuwachs ', 'Eingezahlt', 'Zuwachs', 'nach Steuern', 'Endkapital', 'Berechnet mit monatlichem Zinseszins, ohne Garantie. Rechnen Sie auch mit einer niedrigeren Rendite.']],
 'da': ['da-DK', ('', ' kr.', 2), dict(amt=100000, rate=8, yrs=5, p=20000, m=1000, crate=5, cyrs=20), ['Lånebeløb (kr.)', 'Rente (% om året)', 'Løbetid (år)', 'Afdragsform', 'Annuitetslån (samme ydelse)', 'Fast rente af hele beløbet', 'Restgæld efter år {n}', 'Månedlig ydelse', 'Renter i alt ', 'Betalt i alt ', 'Lånebeløb', 'Renter i alt', 'Betalt i alt', 'Her beregnes renten hver måned af det oprindelige beløb, så den reelle rente er meget højere end den oplyste.', 'Startbeløb (kr.)', 'Opsparing pr. måned (kr.)', 'Afkast pr. år (%)', 'År', 'Skat af gevinst (%)', 'År {n}', 'Slutbeløb', 'Indbetalt ', 'Afkast ', 'Indbetalt', 'Afkast', 'efter skat', 'Slutbeløb', 'Beregnet med månedlig rentes rente og uden garanti. Prøv også med et lavere afkast.']],
 'fr': ['fr-FR', ('', ' €', 2), dict(amt=20000, rate=5, yrs=5, p=5000, m=200, crate=5, cyrs=20), ['Montant du prêt (€)', 'Taux (% par an)', 'Durée (années)', 'Remboursement', 'Mensualités constantes', 'Taux forfaitaire (sur le montant initial)', 'Reste dû, année {n}', 'Mensualité', 'Intérêts ', 'Total payé ', 'Montant du prêt', 'Intérêts', 'Total payé', 'Avec un taux forfaitaire, les intérêts sont calculés chaque mois sur le montant initial : le taux réel est donc bien plus élevé que le taux affiché.', 'Versement initial (€)', 'Versement par mois (€)', 'Rendement annuel (%)', 'Années', 'Impôt sur les gains (%)', 'Année {n}', 'Capital final', 'Versé ', 'Gains ', 'Versé', 'Gains', 'après impôt', 'Capital final', 'Calcul avec intérêts composés chaque mois, sans garantie. Essayez aussi un rendement plus bas.']],
 'it': ['it-IT', ('', ' €', 2), dict(amt=20000, rate=7, yrs=5, p=5000, m=200, crate=5, cyrs=20), ['Importo del prestito (€)', 'Tasso (% annuo)', 'Durata (anni)', 'Tipo di rimborso', 'Rata costante', 'Interessi sull’importo iniziale', 'Debito residuo, anno {n}', 'Rata mensile', 'Interessi ', 'Totale pagato ', 'Importo del prestito', 'Interessi', 'Totale pagato', 'Con questo metodo gli interessi si calcolano ogni mese sull’importo iniziale, quindi il tasso reale è molto più alto di quello indicato.', 'Versamento iniziale (€)', 'Versamento mensile (€)', 'Rendimento annuo (%)', 'Anni', 'Tasse sui guadagni (%)', 'Anno {n}', 'Capitale finale', 'Versato ', 'Guadagno ', 'Versato', 'Guadagno', 'dopo le tasse', 'Capitale finale', 'Calcolo con interesse composto mensile, senza garanzia. Prova anche con un rendimento più basso.']],
 'ms': ['ms-MY', ('RM ', '', 2), dict(amt=50000, rate=5, yrs=7, p=5000, m=300, crate=5, cyrs=20), ['Jumlah pinjaman (RM)', 'Kadar faedah (% setahun)', 'Tempoh (tahun)', 'Cara bayaran', 'Bayaran tetap (baki berkurang)', 'Kadar rata (atas jumlah asal)', 'Baki selepas tahun {n}', 'Bayaran bulanan', 'Jumlah faedah ', 'Jumlah dibayar ', 'Jumlah pinjaman', 'Jumlah faedah', 'Jumlah dibayar', 'Kadar rata mengenakan faedah atas jumlah asal setiap bulan, jadi kadar sebenar jauh lebih tinggi daripada yang dinyatakan.', 'Simpanan awal (RM)', 'Simpanan sebulan (RM)', 'Pulangan setahun (%)', 'Tahun', 'Cukai atas keuntungan (%)', 'Tahun {n}', 'Jumlah akhir', 'Wang disimpan ', 'Pertumbuhan ', 'Wang disimpan', 'Pertumbuhan', 'selepas cukai', 'Jumlah akhir', 'Dikira dengan faedah kompaun bulanan dan tidak dijamin. Cuba juga kadar yang lebih rendah.']],
 'nl': ['nl-NL', ('€ ', '', 2), dict(amt=20000, rate=8, yrs=5, p=5000, m=200, crate=5, cyrs=20), ['Leenbedrag (€)', 'Rente (% per jaar)', 'Looptijd (jaren)', 'Aflossing', 'Annuïtair (vast maandbedrag)', 'Rente over het oorspronkelijke bedrag', 'Restschuld na jaar {n}', 'Maandbedrag', 'Totale rente ', 'Totaal betaald ', 'Leenbedrag', 'Totale rente', 'Totaal betaald', 'Hierbij betaal je elke maand rente over het oorspronkelijke bedrag. De werkelijke rente is daardoor veel hoger dan het genoemde percentage.', 'Startbedrag (€)', 'Inleg per maand (€)', 'Rendement per jaar (%)', 'Jaren', 'Belasting op winst (%)', 'Jaar {n}', 'Eindbedrag', 'Ingelegd ', 'Groei ', 'Ingelegd', 'Groei', 'na belasting', 'Eindbedrag', 'Berekend met maandelijkse rente op rente, zonder garantie. Probeer ook een lager rendement.']],
 'nb': ['nb-NO', ('', ' kr', 2), dict(amt=200000, rate=10, yrs=5, p=20000, m=1000, crate=5, cyrs=20), ['Lånebeløp (kr)', 'Rente (% per år)', 'Løpetid (år)', 'Nedbetaling', 'Annuitetslån (likt beløp)', 'Fast rente av hele beløpet', 'Restgjeld etter år {n}', 'Månedsbeløp', 'Renter totalt ', 'Betalt totalt ', 'Lånebeløp', 'Renter totalt', 'Betalt totalt', 'Her regnes renten hver måned av det opprinnelige beløpet, så den reelle renten er mye høyere enn den oppgitte.', 'Startbeløp (kr)', 'Sparing per måned (kr)', 'Avkastning per år (%)', 'År', 'Skatt på gevinst (%)', 'År {n}', 'Sluttbeløp', 'Innbetalt ', 'Avkastning ', 'Innbetalt', 'Avkastning', 'etter skatt', 'Sluttbeløp', 'Beregnet med månedlig rentes rente og uten garanti. Prøv også med lavere avkastning.']],
 'pl': ['pl-PL', ('', ' zł', 2), dict(amt=50000, rate=9, yrs=5, p=10000, m=500, crate=5, cyrs=20), ['Kwota kredytu (zł)', 'Oprocentowanie (% rocznie)', 'Okres (lata)', 'Sposób spłaty', 'Równe raty', 'Odsetki od całej kwoty', 'Do spłaty po roku {n}', 'Miesięczna rata', 'Odsetki ', 'Razem do zapłaty ', 'Kwota kredytu', 'Odsetki', 'Razem do zapłaty', 'Przy tej metodzie odsetki liczy się co miesiąc od początkowej kwoty, więc rzeczywiste oprocentowanie jest znacznie wyższe od podanego.', 'Kwota początkowa (zł)', 'Wpłata miesięczna (zł)', 'Zysk roczny (%)', 'Lata', 'Podatek od zysku (%)', 'Rok {n}', 'Kwota końcowa', 'Wpłacone ', 'Zysk ', 'Wpłacone', 'Zysk', 'po podatku', 'Kwota końcowa', 'Obliczenie z miesięczną kapitalizacją, bez gwarancji. Sprawdź też niższy zysk.']],
 'sv': ['sv-SE', ('', ' kr', 2), dict(amt=200000, rate=7, yrs=5, p=20000, m=1000, crate=5, cyrs=20), ['Lånebelopp (kr)', 'Ränta (% per år)', 'Löptid (år)', 'Återbetalning', 'Annuitet (samma belopp)', 'Fast ränta på hela beloppet', 'Kvar att betala efter år {n}', 'Månadskostnad', 'Ränta totalt ', 'Betalat totalt ', 'Lånebelopp', 'Ränta totalt', 'Betalat totalt', 'Här räknas räntan varje månad på det ursprungliga beloppet, så den verkliga räntan är mycket högre än den angivna.', 'Startbelopp (kr)', 'Sparande per månad (kr)', 'Avkastning per år (%)', 'År', 'Skatt på vinst (%)', 'År {n}', 'Slutbelopp', 'Insatt ', 'Avkastning ', 'Insatt', 'Avkastning', 'efter skatt', 'Slutbelopp', 'Beräknat med ränta på ränta varje månad, utan garanti. Prova även en lägre avkastning.']],
 'tr': ['tr-TR', ('', ' TL', 2), dict(amt=100000, rate=48, yrs=2, p=10000, m=2000, crate=30, cyrs=5), ['Kredi tutarı (TL)', 'Faiz oranı (yıllık %)', 'Vade (yıl)', 'Geri ödeme', 'Eşit taksitli', 'İlk tutar üzerinden faiz', '{n}. yıl sonunda kalan', 'Aylık taksit', 'Toplam faiz ', 'Toplam ödeme ', 'Kredi tutarı', 'Toplam faiz', 'Toplam ödeme', 'Bu yöntemde faiz her ay ilk tutar üzerinden hesaplanır; bu yüzden gerçek oran belirtilenden çok daha yüksektir.', 'Başlangıç tutarı (TL)', 'Aylık yatırım (TL)', 'Yıllık getiri (%)', 'Yıl', 'Kazanç vergisi (%)', '{n}. yıl', 'Dönem sonu tutar', 'Yatırılan ', 'Kazanç ', 'Yatırılan', 'Kazanç', 'vergi sonrası', 'Dönem sonu tutar', 'Aylık bileşik faizle hesaplanır, getiri garanti değildir. Daha düşük bir oranla da deneyin.']],
 'vi': ['vi-VN', ('', ' ₫', 0), dict(amt=500000000, rate=9, yrs=10, p=50000000, m=3000000, crate=7, cyrs=10), ['Số tiền vay (₫)', 'Lãi suất (% mỗi năm)', 'Thời hạn (năm)', 'Cách trả', 'Trả đều hằng tháng', 'Lãi cố định trên dư nợ gốc ban đầu', 'Còn nợ sau năm {n}', 'Trả mỗi tháng', 'Tổng lãi ', 'Tổng tiền trả ', 'Số tiền vay', 'Tổng lãi', 'Tổng tiền trả', 'Cách này tính lãi mỗi tháng trên số tiền vay ban đầu, nên lãi suất thực cao hơn nhiều so với con số được quảng cáo.', 'Số tiền ban đầu (₫)', 'Gửi thêm mỗi tháng (₫)', 'Lợi nhuận mỗi năm (%)', 'Số năm', 'Thuế trên lãi (%)', 'Năm {n}', 'Số tiền cuối kỳ', 'Đã gửi ', 'Tiền lãi ', 'Đã gửi', 'Tiền lãi', 'sau thuế', 'Số tiền cuối kỳ', 'Tính lãi kép theo tháng, không bảo đảm lợi nhuận. Hãy thử thêm mức thấp hơn.']],
 'pt': ['pt-BR', ('R$ ', '', 2), dict(amt=20000, rate=24, yrs=4, p=5000, m=300, crate=10, cyrs=10), ['Valor do empréstimo (R$)', 'Juros (% ao ano)', 'Prazo (anos)', 'Forma de pagamento', 'Parcelas iguais (Price)', 'Taxa fixa sobre o valor inicial', 'Saldo devedor, ano {n}', 'Parcela mensal', 'Total de juros ', 'Total pago ', 'Valor do empréstimo', 'Total de juros', 'Total pago', 'Nesse método os juros são cobrados todo mês sobre o valor inicial, por isso a taxa real é bem maior do que a informada.', 'Valor inicial (R$)', 'Aporte mensal (R$)', 'Rendimento ao ano (%)', 'Anos', 'Imposto sobre o ganho (%)', 'Ano {n}', 'Valor final', 'Você investiu ', 'Rendimento ', 'Total investido', 'Rendimento', 'após imposto', 'Valor final', 'Cálculo com juros compostos mensais, sem garantia. Teste também com um rendimento menor.']],
}
PRIN = {'ko': ('원금균등 (갈수록 줄어듦)', '첫 달 내는 돈', '마지막 달 내는 돈'), 'ja': ('元金均等返済（だんだん減る）', '初回の返済額', '最終回の返済額'), 'zh-hant': ('本金平均攤還（逐月減少）', '第一期還款', '最後一期還款'), 'ru': ('Дифференцированный (платёж снижается)', 'Первый платёж', 'Последний платёж'), 'de': ('Gleiche Tilgung (Rate sinkt)', 'Erste Rate', 'Letzte Rate'), 'da': ('Serielån (ydelsen falder)', 'Første ydelse', 'Sidste ydelse'), 'fr': ('Capital constant (mensualité en baisse)', 'Première mensualité', 'Dernière mensualité'), 'it': ('Quota capitale costante (rata in calo)', 'Prima rata', 'Ultima rata'), 'ms': ('Pokok sama rata (bayaran menurun)', 'Bayaran pertama', 'Bayaran terakhir'), 'nl': ('Lineair (maandbedrag daalt)', 'Eerste maandbedrag', 'Laatste maandbedrag'), 'nb': ('Serielån (beløpet synker)', 'Første månedsbeløp', 'Siste månedsbeløp'), 'pl': ('Raty malejące', 'Pierwsza rata', 'Ostatnia rata'), 'sv': ('Rak amortering (kostnaden sjunker)', 'Första månaden', 'Sista månaden'), 'tr': ('Eşit anaparalı (taksit azalır)', 'İlk taksit', 'Son taksit'), 'vi': ('Gốc đều (tiền trả giảm dần)', 'Kỳ trả đầu tiên', 'Kỳ trả cuối cùng'), 'pt': ('Amortização constante (SAC)', 'Primeira parcela', 'Última parcela')}
PAGES = ['br/calculadora-juros-compostos-2', 'de/kreditrechner-2', 'de/zinseszinsrechner', 'dk/laaneberegner-2', 'dk/renters-rente-beregner-2', 'fr/calcul-interets-composes-2', 'it/calcolo-interesse-composto-2', 'it/calcolo-rata-prestito', 'jp/compound-interest-calculator', 'jp/loan-calculator', 'ko/compound-interest-calculator', 'ko/loan-calculator', 'my/kalkulator-faedah-kompaun-2', 'my/kalkulator-pinjaman-2', 'nl/lening-berekenen', 'nl/rente-op-rente-berekenen-2', 'no/lanekalkulator-2', 'no/renters-rente-kalkulator-2', 'pl/kalkulator-kredytu', 'pl/kalkulator-procentu-skladanego-2', 'ru/compound-interest-calculator', 'se/lanekalkyl', 'se/ranta-pa-ranta-kalkylator-2', 'tr/bilesik-faiz-hesaplama-2', 'tr/kredi-hesaplama-2', 'tw/loan-calculator', 'vn/tinh-lai-kep-2', 'vn/tinh-lai-vay']
# 움직이는 그림을 붙이는 쪽 → 종류. 칸 이름은 money.js 안에서 찾는다
CHART = {'ko/compound-interest-calculator': 'grow', 'en/compound-interest-calculator': 'grow', 'sg/compound-interest-calculator': 'grow', 'es/calculadora-interes-compuesto': 'grow', 'id/kalkulator-bunga-majemuk': 'grow',
         'ko/loan-calculator': 'loan', 'en/loan-calculator': 'loan', 'es/calculadora-prestamos': 'loan', 'id/kalkulator-kredit': 'loan',
         'jp/compound-interest-calculator': 'grow', 'ru/compound-interest-calculator': 'grow', 'de/zinseszinsrechner': 'grow', 'jp/loan-calculator': 'loan', 'tw/loan-calculator': 'loan', 'it/calcolo-rata-prestito': 'loan'}

# 카페인(공용, 언어별 한 쪽)과 연금(나라별) — 결과와 표 아래에 하나 더 (2026-12-27)
CHART.update({l + '/health/caffeine-dose-calculator': 'decay' for l in ('ko', 'en', 'jp', 'tw', 'zh', 'ru', 'hi', 'ar')})
# 잠 주기 (공용, 언어별 한 쪽) 2026-12-27
CHART.update({l + '/health/sleep-calculator': 'sleep' for l in ('ko', 'en', 'jp', 'tw', 'zh', 'ru', 'hi', 'ar')})
CHART['de/health/schlafrechner'] = 'sleep'
PENSION = {'us/social-security-calculator': 'us', 'ca/cpp-oas-calculator': 'ca', 'jp/nenkin-kurisage': 'jp', 'uk/state-pension-calculator': 'uk', 'de/rentenpunkte-rechner': 'de', 'ko/gw-pension': 'gw'}
CHART.update({p: 'pension' for p in PENSION})


def swap(s, a, b):
    if s.count(a) != 1:
        raise SystemExit('money: g.js changed: ' + a[:50])
    return s.replace(a, b)


def main():
    p = os.path.join(ROOT, 'g.js')
    if os.path.exists(p):
        s = open(p, encoding='utf-8').read()
        if 'HLCUR' not in s:
            s = swap(s, "const CUR = {en:'$', id:'Rp ', es:'$'}[LANG];", "const CUR = {en:'$', id:'Rp ', es:'$'}[LANG], MC = window.HLCUR || [CUR || '', '', LANG==='id'?0:2], DEF = window.HLDEF || {}, NY = (t, n) => t.includes('{n}') ? t.replace('{n}', n) : t + n, DC = (1.5).toLocaleString(LOC).includes(',');")
            s = swap(s, "const money = (n, d) => (n<0?'-':'') + CUR + fmt(Math.abs(n), d ?? (LANG==='id'?0:2));", "const money = (n, d) => (n<=-.5*10**-(d ?? MC[2])?'-':'') + MC[0] + fmt(Math.abs(n), d ?? MC[2]) + MC[1];")
            s = swap(s, "rows.push([T({en:'Balance after year ',id:'Sisa pokok tahun ke-',es:'Saldo al año '})+(m/12),", "rows.push([NY(T({en:'Balance after year ',id:'Sisa pokok tahun ke-',es:'Saldo al año '}),m/12),")
            s = swap(s, "rows.push([T({en:'Year ',id:'Tahun ',es:'Año '})+(m/12),", "rows.push([NY(T({en:'Year ',id:'Tahun ',es:'Año '}),m/12),")
            s = swap(s, "['flat',{en:'Flat rate',", "['prin',{en:'Equal principal (payment falls)',id:'Pokok tetap (cicilan menurun)',es:'Capital fijo (pago decreciente)'}],['flat',{en:'Flat rate',")
            s = swap(s, "    if(v.type==='flat'){ pay=", "    const eq=v.type==='prin'; if(eq){ pay=n>0?v.amt/n+v.amt*r:0; total=n>0?v.amt+v.amt*r*(n+1)/2:NaN; } else if(v.type==='flat'){ pay=")
            s = swap(s, "bal -= (pay-i);", "bal -= eq ? v.amt/n : (pay-i);")
            s = swap(s, "k:T({en:'Monthly payment',id:'Cicilan per bulan',es:'Pago mensual'})", "k:eq?T({en:'First payment',id:'Cicilan pertama',es:'Primer pago'}):T({en:'Monthly payment',id:'Cicilan per bulan',es:'Pago mensual'})")
            s = swap(s, "      rows:[[T({en:'Principal',id:'Pokok pinjaman',es:'Capital'}),'',money(v.amt)],", "      rows:[...(eq?[[T({en:'Last payment',id:'Cicilan terakhir',es:'Último pago'}),'',money(n>0?v.amt/n*(1+r):0)]]:[]),[T({en:'Principal',id:'Pokok pinjaman',es:'Capital'}),'',money(v.amt)],")
            s = swap(s, "const dv=T(a);", "const dv=DEF[key] ?? T(a);")
            s = swap(s, "const s= LANG==='id' ? raw", "const PCT=/^(rate|yrs|tax)$/.test(key) && !!document.querySelector('[data-calc=loan],[data-calc=compound]'), s= DC && window.HLCUR ? (raw.includes(',') ? raw.replace(/\\./g,'').replace(',','.') : !PCT && /^\\d{1,3}(\\.\\d{3})+$/.test(raw) ? raw.replace(/\\./g,'') : raw) : LANG==='id' && !(PCT && !raw.includes(',')) ? raw")
            open(p, 'w', encoding='utf-8').write(s)
    # 공무원연금: 조기수령 표에서 퇴직 전 나이는 뺀다 (퇴직한 뒤에만 받을 수 있음)
    f = os.path.join(ROOT, 'ko', 'gw-pension.html'); a = '`+[0,1,2,3,4,5].map(k=>`<tr><td>${sa-k}세'
    if os.path.exists(f):
        s = open(f, encoding='utf-8').read()
        if a in s:
            open(f, 'w', encoding='utf-8').write(s.replace(a, '`+[0,1,2,3,4,5].filter(k=>!k||sa-k>=ey-by).map(k=>`<tr><td>${sa-k}세'))
        elif 'filter(k=>!k||sa-k>=ey-by)' not in s:
            print('money: gw table changed')
    n = 0
    for page in PAGES:
        f = os.path.join(ROOT, page + '.html')
        if not os.path.exists(f):
            continue
        s = open(f, encoding='utf-8').read()
        if 'window.HLCUR' in s or 'src="/g.js"' not in s:
            continue
        h = re.search(r'<html[^>]*\blang="([^"]+)"', s).group(1).lower()
        k = 'zh-hant' if h.startswith('zh-hant') else h[:2]
        loc, cur, d, tx = L[k]
        assert len(tx) == len(KEYS), k
        t = dict(zip(KEYS, tx)); t.update(zip(('Equal principal (payment falls)', 'First payment', 'Last payment'), PRIN[k])); kind = 'loan' if re.search(r'data-calc="?loan', s) else 'compound'
        df = {'amt': d['amt'], 'rate': d['rate'], 'yrs': d['yrs']} if kind == 'loan' else {'p': d['p'], 'm': d['m'], 'rate': d['crate'], 'yrs': d['cyrs'], 'tax': 0}
        j = lambda x: json.dumps(x, ensure_ascii=False).replace('</', '<\\/')
        s = s.replace('<script src="/g.js">', '<script>window.HLLOC=%s;window.HLCUR=%s;window.HLDEF=%s;window.HLT=%s</script><script src="/g.js">' % (j(loc), j(cur), j(df), j(t)), 1)
        open(f, 'w', encoding='utf-8').write(s); n += 1
    print('money: %d pages labelled' % n)
    b = os.path.join(REPO, 'overlay', 'assets', 'quake3d', 'money-btn.js')
    v = hashlib.sha256(open(b, 'rb').read()).hexdigest()[:10]; c = 0
    for page, kind in CHART.items():
        f = os.path.join(ROOT, page + '.html')
        if not os.path.exists(f):
            continue
        s = open(f, encoding='utf-8').read()
        if 'money-btn.js' in s:
            c += 1; continue
        o = 'x-graph' if 'id="x-graph"' in s else 'penOut' if PENSION.get(page) == 'gw' else 'out'
        if 'id="%s"' % o not in s and 'id=%s' % o not in s or '</body>' not in s:
            print('money: skipped', page); continue
        i = s.rfind('</body>')
        s = s[:i] + '<script src="/assets/quake3d/money-btn.js?v=%s" data-mv="%s"%s defer></script>' % (v, kind, (' data-cc="%s"' % PENSION[page] if page in PENSION else '') + (' data-out="%s"' % o if o != 'out' else '')) + s[i:]
        open(f, 'w', encoding='utf-8').write(s); c += 1
    print('money: %d chart pages' % c)
    # 잠 주기 쪽: 결과에 영어 단위(h, d)가 남아 있던 7개 언어
    for l, (h, d) in {'jp': ('時間', '（{n}日）'), 'tw': ('小時', '（{n} 天）'), 'zh': ('小时', '（{n} 天）'), 'ru': (' ч ', ' ({n} дн.)'), 'hi': (' घं ', ' ({n} दिन)'), 'ar': (' س ', ' ({n} يوم)'), 'de': (' h ', ' ({n} Tag)')}.items():
        f = os.path.join(ROOT, l, 'health', ('schlafrechner' if l == 'de' else 'sleep-calculator') + '.html')
        if os.path.exists(f):
            s = open(f, encoding='utf-8').read()
            open(f, 'w', encoding='utf-8').write(re.sub(r'("plus": ?)" \(\{n\} d\)"', lambda m: m.group(1) + json.dumps(d, ensure_ascii=False), re.sub(r'("h": ?)" h "', lambda m: m.group(1) + json.dumps(h, ensure_ascii=False), re.sub(r'("min": ?)" (分钟?)"', r'\1"\2"', s) if l in ('jp', 'tw', 'zh') else s)))
    # 다시 온 사람 브라우저에 옛 g.js 가 남아 있어 한 번은 'undefined' 가 보인다 → 주소에 버전을 붙인다
    if os.path.exists(p):
        g = hashlib.sha256(open(p, 'rb').read()).hexdigest()[:10]; k = 0
        for dp, _, fn in os.walk(ROOT):
            for x in fn:
                if x.endswith('.html'):
                    f = os.path.join(dp, x); s = open(f, encoding='utf-8', errors='surrogateescape').read()
                    if re.search(r'src="(?:/|\.\./)g\.js"', s):
                        open(f, 'w', encoding='utf-8', errors='surrogateescape').write(re.sub(r'src="(/|\.\./)g\.js"', lambda m: 'src="%sg.js?v=%s"' % (m.group(1), g), s)); k += 1
        print('money: g.js version on %d pages' % k)


if __name__ == '__main__':
    main()
