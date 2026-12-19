"""/ae/vat-calculator.html (2026-12-19) — English for UAE residents, amounts AED 1,234.56.

Original calc: add mode gross = a × 1.05; remove mode net = a ÷ 1.05; VAT = gross − net. Correct (5 % standard rate). Kept.
Calculator extended (ids a, m kept; default AED 1,000 "add" → AED 1,050.00 as before): new option m = "refund" (tourist
refund estimate for one tax-free transaction): amount = VAT-inclusive price; net = a ÷ 1.05; VAT = a − net; eligible
only if net ≥ AED 250; refund = VAT − 13 % of VAT − AED 3.60 (FTA service page, updated 25 Aug 2026). No other page
shares this calc (only /ae/ VAT page uses r=.05 with "Remove VAT from a VAT-inclusive price" in en-AE).

Official sources checked 2026-12-19:
- FTA, Registration for VAT (https://tax.gov.ae/en/taxes/vat/vat.topics/registration.for.vat.aspx, updated 6 Apr 2026):
  mandatory AED 375,000 (taxable supplies + imports, previous 12 months or expected next 30 days; not for foreign
  businesses), voluntary AED 187,500 (supplies, imports or taxable expenses).
- FTA, VAT registration service (https://tax.gov.ae/en/services/vat.registration.aspx, updated 19 Aug 2026): apply within
  30 days of becoming required; late → penalty; fee free; ~20 business days; TRN 15 digits; certificate in e-Services.
- FTA, VAT deregistration (https://tax.gov.ae/en/services/vat.deregistration.aspx, updated 24 Sep 2026): apply within
  30 business days of the obligation; free; processing 30 business days.
- FTA, Filing VAT returns (https://tax.gov.ae/en/taxes/vat/vat.topics/filing.vat.returns.and.making.payments.aspx):
  file and pay within 28 days from the end of the tax period.
- FTA, VAT refund for tourists (https://tax.gov.ae/en/services/tourist.VAT.refunds.aspx, updated 25 Aug 2026):
  min AED 250 excl. VAT per transaction; deduction 13 % of VAT + AED 3.60 per tax-free transaction; validate within
  90 days of the invoice date; leave within 6 hours of validation; 18+, non-resident, tourist visa; cash max AED 35,000;
  card refund no limit, usually within 9 calendar days.
- u.ae, VAT (https://u.ae/en/information-and-services/finance-and-investment/taxation/vat/valueaddedtaxvat):
  5 %, since 1 January 2018, Federal Decree-Law No. 8 of 2017, Cabinet Decision 52 of 2017 (executive regulation).
- u.ae, Zero-rated and exempt supplies (Articles 45 and 46 examples)
  (https://u.ae/-/media/Information-and-services/Finance-and-Investment/VAt-guidelines/Zero-VAT-rated-supplies-En.pdf).
- MoF news (https://mof.gov.ae/en/news/ministry-of-finance-to-implement-vat-law-amendments-starting-january-2026):
  Federal Decree-Law No. 16 of 2025, in force 1 January 2026: no self-invoice for reverse charge, 5-year limit to
  reclaim excess refundable tax, FTA can deny input tax in tax-evasion arrangements.
- MoF news (Cabinet Decision No. 127 of 2024): reverse charge for gold, silver, platinum, palladium, diamonds, pearls,
  other precious stones and jewellery where metal/stone value is higher, between VAT-registered businesses.
Left out (not verified on an official page today): penalty amounts, tax-period lengths (monthly/quarterly), simplified
tax invoice threshold, investment-gold purity rule, designated/free zone rules, e-invoicing dates, which goods are
excluded from the tourist scheme, any VAT on specific items (iPhone/cars are simply standard-rated sales, no special rule
was verified), corporate tax.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/ae/vat-calculator.html'
CHK = '19 December 2026'
R = 0.05


def d(x, dp=2):
    return f'AED {x:,.{dp}f}'


def add(a):
    return a, a * R, a * (1 + R)


def rem(a):
    n = a / (1 + R)
    return n, a - n, a


def refund(a):
    n, v, g = rem(a)
    if n < 250:
        return n, v, 0.0
    return n, v, max(0.0, v * 0.87 - 3.60)


# worked examples
X1 = add(1000)               # 1,050
X2 = rem(1050)               # 1,000 / 50
X3 = rem(236.25)             # restaurant bill
X4 = rem(4299)               # phone with VAT
X5 = add(15000)              # freelancer invoice
X6 = refund(2100)            # tourist
X7 = refund(262.5)           # net exactly 250
X8 = refund(250)             # below
X9 = add(120000)             # car
OUT, INP = 400000 * R, 250000 * R
assert round(X1[2], 2) == 1050 and round(X2[1], 2) == 50 and round(X6[2], 2) == 83.40 and X8[2] == 0

form = ('<form class="card" id="form" onsubmit="return false"><h2>Your details</h2><label class="f"><span>Amount (AED)</span>'
        '<input id="a" inputmode="decimal" value="1,000"></label><label class="f"><span>What do you want to do?</span><select id="m">'
        '<option value="add" selected>Add VAT to a net price</option><option value="remove">Remove VAT from a VAT-inclusive price</option>'
        '<option value="refund">Tourist refund estimate (VAT-inclusive receipt)</option></select></label></form>')

calc = ("function calc(){const a=num('a'),r=.05,m=$('m').value;"
        "if(m==='refund'){const net=a/(1+r),v=a-net,ok=net>=250,ded=ok?v*.13:0,fee=ok?3.6:0,ref=ok?Math.max(0,v-ded-fee):0;"
        "return big('Estimated tourist VAT refund',mf(ref,2),ok?'87% of the VAT minus AED 3.60':'Under AED 250 before VAT: not eligible')"
        "+kv([['Price before VAT',mf(net,2)],['VAT paid (5%)',mf(v,2)],['FTA deduction (13% of VAT)',mf(ded,2)],"
        "['Fee per tax-free transaction',mf(fee,2)],['Refund',mf(ref,2),'tot']])}"
        "const add=m==='add';const net=add?a:a/(1+r),gross=add?a*(1+r):a,v=gross-net;"
        "return big(add?'Price including VAT':'Price before VAT',mf(add?gross:net,2),pc(r,1)+' VAT')"
        "+kv([['Net (before VAT)',mf(net,2)],['VAT '+pc(r,1),mf(v,2)],['Gross (including VAT)',mf(gross,2),'tot']])}\n")

amts = [100, 250, 500, 1000, 2500, 5000, 10000, 50000, 100000]
T_ADD = table(['Net price', 'VAT 5%', 'Total with VAT'], [[d(a), d(a * R), d(a * 1.05)] for a in amts])
T_REM = table(['Price on the receipt (incl. VAT)', 'Price before VAT', 'VAT inside'],
              [[d(a), d(a / 1.05), d(a - a / 1.05)] for a in [105, 262.50, 525, 1050, 2100, 5250, 10500]])
T_REF = table(['Receipt (incl. VAT)', 'VAT paid', 'Refund estimate'],
              [[d(a), d(refund(a)[1]), d(refund(a)[2]) if refund(a)[2] else 'not eligible (under AED 250 before VAT)']
               for a in [250, 262.50, 500, 1050, 2100, 5250, 10500, 21000]])
T_FIG = table(['Rule', 'Figure (2026)'], [
    ['Standard VAT rate', '5%'],
    ['VAT in force since', '1 January 2018'],
    ['Mandatory registration threshold', 'AED 375,000 of taxable supplies and imports (past 12 months, or expected in the next 30 days)'],
    ['Voluntary registration threshold', 'AED 187,500 of supplies, imports or taxable expenses'],
    ['Deadline to apply once required', '30 days'],
    ['Registration and deregistration fee', 'Free'],
    ['VAT return and payment due', 'Within 28 days after the end of the tax period'],
    ['Deregistration application', 'Within 30 business days of the obligation'],
    ['Tourist refund: minimum spend', 'AED 250 before VAT per tax-free transaction'],
    ['Tourist refund: deduction', '13% of the VAT + AED 3.60 per transaction'],
    ['Tourist refund: cash limit', 'AED 35,000'],
])
T_CAT = table(['Type', 'VAT charged', 'Examples (from the law’s Articles 45 and 46)'], [
    ['Standard-rated', '5%', 'Most goods and services: shopping, restaurants, phones, cars, hotel stays, professional services'],
    ['Zero-rated', '0% (business can still reclaim its input VAT)', 'Exports; international transport of goods and passengers; first sale or rent of a new residential building; certain healthcare and education services; certain investment precious metals; certain trains, trams, ships and aircraft'],
    ['Exempt', 'No VAT, and the business cannot reclaim input VAT', 'Most financial services and life insurance; residential buildings other than the zero-rated first supply (e.g. ordinary rent of a flat); bare land; local passenger transport'],
])

ART = f'''<h2 id="howmuch">How much is VAT in the UAE?</h2>
<p>VAT in the UAE is <b>5%</b>. It has been charged since 1 January 2018 under Federal Decree-Law No. 8 of 2017, and the Federal Tax Authority (FTA) runs it. The rate did not change in 2025 or 2026. The 2026 amendments to the law changed paperwork for businesses, not the rate you see on a receipt.</p>
<p>So an item priced AED 100 before VAT costs AED 105 at the till. A receipt that says AED 105 hides AED 5 of VAT. That is the whole idea; the calculator just does it for any amount.</p>

<h2 id="formula">How to calculate VAT in the UAE (the formula)</h2>
<p>There are only two directions.</p>
<h3>Adding VAT to a net price</h3>
<p>Multiply by 1.05. AED 1,000 × 1.05 = <b>AED 1,050</b>. The VAT part is AED 1,000 × 0.05 = AED 50.</p>
<h3>Removing VAT from a price that already includes it</h3>
<p>Divide by 1.05. AED 1,050 ÷ 1.05 = AED 1,000, and the VAT is the difference, AED 50. A quick way to get only the VAT: price × 5 ÷ 105, which is the same as dividing by 21. AED 1,050 ÷ 21 = AED 50.</p>
<p>The common mistake is to take 5% off a VAT-inclusive price. AED 1,050 × 5% = AED 52.50, which is too much, because the 5% was charged on AED 1,000, not on AED 1,050. This is the "reverse VAT calculator" people look for, and the second option in the calculator above does it.</p>
<p>In Excel or Google Sheets, with the amount in cell A2: VAT to add = <code>=A2*5%</code>, total = <code>=A2*1.05</code>, net from a gross price = <code>=A2/1.05</code>, VAT inside a gross price = <code>=A2-A2/1.05</code>. Round to fils with <code>=ROUND(…,2)</code>.</p>

<h2 id="tables">VAT on common amounts</h2>
<div id="hl-vat">{T_ADD}</div>
<p>And the other way round, when the receipt already includes VAT:</p>
{T_REM}
<p class="note">Calculated with this page’s formula: total = net × 1.05; net = total ÷ 1.05.</p>

<h2 id="examples">Worked examples from daily life</h2>
<h3>A restaurant bill in Dubai</h3>
<p>Your bill shows AED 236.25 including VAT. Divide by 1.05: the food costs {d(X3[0])} and the VAT is <b>{d(X3[1])}</b>. If you want to split the bill fairly, split the total, not the net, because each person paid part of the VAT.</p>
<h3>A phone at AED 4,299</h3>
<p>Say the price tag of AED 4,299 includes VAT. Of that, the VAT is {d(X4[1])} and the price before VAT is {d(X4[0])}. A phone is a normal standard-rated sale; there is no special VAT rule for electronics.</p>
<h3>A car for AED 120,000 before VAT</h3>
<p>Add 5%: VAT {d(X9[1], 0)}, total <b>{d(X9[2], 0)}</b>. Before you compare two quotes, check whether each one includes VAT; a 5% gap on a car is several thousand dirhams.</p>
<h3>A freelancer’s invoice</h3>
<p>A VAT-registered designer charges AED 15,000 for a project. The tax invoice shows AED 15,000 + {d(X5[1], 0)} VAT = <b>{d(X5[2], 0)}</b>. The client pays AED 15,750; the designer passes the AED 750 to the FTA in the next VAT return. A freelancer who is not registered must not add VAT at all.</p>
<h3>A quarter of business</h3>
<p>A small shop sold AED 400,000 of goods before VAT in one tax period and bought AED 250,000 of stock and services before VAT. It collected {d(OUT, 0)} of VAT on sales (output tax) and paid {d(INP, 0)} on purchases (input tax). It pays the difference, <b>{d(OUT - INP, 0)}</b>, within 28 days after the period ends. If input tax were higher than output tax, the business would have excess tax it can ask to get back.</p>

<h2 id="registration">VAT registration threshold: AED 375,000 and AED 187,500</h2>
<p>A business in the UAE <b>must</b> register when its taxable supplies and imports went above <b>AED 375,000</b> in the past 12 months, or when it expects to go above that in the next 30 days. Taxable supplies are sales that carry VAT at 5% or 0%. It then has 30 days to apply; applying late brings a penalty.</p>
<p>A business <b>may</b> register voluntarily once its supplies, imports or taxable expenses pass <b>AED 187,500</b>. Why would anyone choose to? Mainly to reclaim the VAT it pays on its own costs. A start-up spending heavily on fit-out and equipment before it sells much can get that VAT back only if it is registered.</p>
<p>Here is how the 12-month test works with real numbers. Sales of AED 32,000 a month are AED 384,000 over 12 months: above AED 375,000, so registration is required. Sales of AED 30,000 a month are AED 360,000: below the mandatory line but above AED 187,500, so registration is optional. A one-off contract can also trigger the 30-day test, even if the past year was quiet.</p>
<p>Registration is done online through the FTA’s e-Services (you sign in with UAE Pass). It is free, and the FTA says it takes about 20 business days after a complete application. You receive a 15-digit Tax Registration Number (TRN), and the VAT certificate appears in your dashboard. You can download it there again at any time. Foreign businesses do not get the AED 375,000 threshold: if they make taxable supplies in the UAE and nobody in the UAE accounts for the VAT, they must register.</p>
<p>When a business stops making taxable supplies, or falls below the thresholds, it may need to deregister. The FTA expects that application within 30 business days of the reason arising. Deregistration is also free.</p>

<h2 id="types">Standard-rated, zero-rated and exempt</h2>
<p>Not everything carries 5%. The law has two other groups, and they work differently for the business even though the shopper pays nothing extra in both.</p>
{T_CAT}
<p>The difference between zero-rated and exempt matters to businesses. A zero-rated school or exporter charges 0% but can still reclaim the VAT it paid on its costs. An exempt landlord of residential flats charges no VAT and cannot reclaim the VAT on its costs. For a tenant of a flat, the answer is simpler: ordinary residential rent has no VAT.</p>
<p>Gold is a common question. Certain investment precious metals are zero-rated. Since Cabinet Decision No. 127 of 2024, sales of gold, silver, platinum, palladium, diamonds and other precious stones, and jewellery made mostly of them, between two VAT-registered businesses use the reverse charge: the seller does not charge VAT and the buyer reports it in its own return. That rule covers sales between registered businesses only.</p>

<h2 id="refund">VAT refund for tourists</h2>
<p>Visitors can get part of the VAT back on goods they take out of the country. The rules on the FTA’s service page (updated August 2026):</p>
<p>You must be 18 or older, not a UAE resident, and in the country on a tourist visa. Buy from a shop in the Tax Refund for Tourists scheme, and spend at least AED 250 before VAT in one tax-free transaction. Validate the purchase at the airport, seaport or land border within 90 days of the invoice date, then leave the UAE within 6 hours of validating. The FTA deducts <b>13%</b> of the VAT plus AED 3.60 for each tax-free transaction. You can take the money in cash (up to AED 35,000), on a card (no limit; usually within 9 calendar days) or through some digital wallets.</p>
<p>On a AED 2,100 receipt the VAT is {d(X6[1])}. Minus 13% ({d(X6[1] * 0.13)}) and AED 3.60, you get back about <b>{d(X6[2])}</b>. Choose "Tourist refund estimate" in the calculator to try other receipts.</p>
{T_REF}
<p>Small purchases hardly pay off. At the minimum (AED 262.50 with VAT, AED 250 before) the VAT is AED 12.50, and the refund is about {d(X7[2])}. If you are a UAE resident, the scheme is not for you, even when you fly out with the goods.</p>

<h2 id="file">Filing and paying VAT</h2>
<p>A registered business files a VAT return for every tax period and pays what it owes within 28 days after the period ends. Both are done online with the FTA, signing in with UAE Pass. The return compares the VAT charged on sales (output tax) with the VAT paid on purchases (input tax), as in the shop example above.</p>
<p>Three changes took effect on 1 January 2026 with Federal Decree-Law No. 16 of 2025. Businesses using the reverse charge no longer have to issue themselves a tax invoice; they keep the supporting documents instead. A request to get back excess refundable tax now has a five-year time limit. And the FTA can refuse input tax if a purchase is part of a tax-evasion arrangement, so businesses are expected to check that their suppliers are genuine.</p>

<h2 id="mistakes">Mistakes people make with UAE VAT</h2>
<p><b>Taking 5% off a gross price.</b> AED 210 × 5% is AED 10.50, but the VAT inside AED 210 is AED 10. Always divide by 1.05 first.</p>
<p><b>Charging VAT without a TRN.</b> Only a registered business may put VAT on an invoice. If a supplier adds 5% and shows no TRN, ask for it; you can check a TRN with the FTA’s verification service before you pay.</p>
<p><b>Counting only sales for the threshold.</b> The mandatory test adds taxable supplies and imports. A trader with AED 300,000 of local sales and AED 100,000 of imports is over the line.</p>
<p><b>Assuming all rent has VAT.</b> Ordinary residential rent is exempt; only the first supply of a new residential building is zero-rated.</p>
'''

FAQ = [
    ('How much is VAT in the UAE in 2026?',
     'VAT in the UAE is 5% in 2026, the same rate as when it started on 1 January 2018. AED 100 before VAT becomes AED 105.'),
    ('How do I calculate 5% VAT in the UAE?',
     'To add VAT, multiply the net price by 1.05 (AED 1,000 → AED 1,050). To find the VAT inside a price that already includes it, divide by 21 (AED 1,050 ÷ 21 = AED 50), or divide by 1.05 to get the net price.'),
    ('What is AED 1,000 plus VAT?',
     'AED 1,050: AED 1,000 net plus AED 50 VAT at 5%.'),
    ('How much VAT is in AED 1,050?',
     'AED 50. Divide AED 1,050 by 1.05 to get the net price of AED 1,000.'),
    ('What is the VAT registration threshold in the UAE?',
     'Registration is mandatory when taxable supplies and imports exceed AED 375,000 in the past 12 months or are expected to in the next 30 days. Voluntary registration is possible above AED 187,500. You must apply within 30 days, and registration is free.'),
    ('How much VAT refund do tourists get in the UAE?',
     'The FTA deducts 13% of the VAT plus AED 3.60 per tax-free transaction. On a AED 2,100 receipt (AED 100 VAT) the refund is about AED 83.40. The minimum spend is AED 250 before VAT, and goods must be validated within 90 days.'),
    ('Is there VAT on rent in the UAE?',
     'Ordinary residential rent is exempt, so there is no VAT. The first sale or rent of a new residential building is zero-rated. Commercial property is not on the law’s zero-rated or exempt lists, so check the tax invoice for VAT.'),
    ('Is there VAT on gold in the UAE?',
     'Certain investment precious metals are zero-rated. Between VAT-registered businesses, gold, precious stones and jewellery use the reverse charge (Cabinet Decision No. 127 of 2024).'),
    ('When is the VAT return due in the UAE?',
     'A registered business must file its VAT return and pay within 28 days after the end of each tax period, through the FTA’s online services.'),
    ('When did VAT start in the UAE?',
     'On 1 January 2018, under Federal Decree-Law No. 8 of 2017 and its executive regulation, Cabinet Decision No. 52 of 2017.'),
    ('Which supplies are zero-rated or exempt?',
     'Zero-rated: exports, international transport, first sale or rent of new residential buildings, certain healthcare and education services, certain investment precious metals. Exempt: most financial services, other residential buildings, bare land, local passenger transport.'),
]

SRC = (f'<p class="note" style="overflow-wrap:anywhere">Sources (checked {CHK}): '
       '<a href="https://tax.gov.ae/en/taxes/vat/vat.topics/registration.for.vat.aspx" rel="nofollow">FTA – Registration for VAT</a>; '
       '<a href="https://tax.gov.ae/en/services/vat.registration.aspx" rel="nofollow">FTA – VAT registration service</a>; '
       '<a href="https://tax.gov.ae/en/services/vat.deregistration.aspx" rel="nofollow">FTA – VAT deregistration</a>; '
       '<a href="https://tax.gov.ae/en/taxes/vat/vat.topics/filing.vat.returns.and.making.payments.aspx" rel="nofollow">FTA – Filing VAT returns and making payments</a>; '
       '<a href="https://tax.gov.ae/en/services/tourist.VAT.refunds.aspx" rel="nofollow">FTA – VAT refund for tourists</a>; '
       '<a href="https://u.ae/en/information-and-services/finance-and-investment/taxation/vat/valueaddedtaxvat" rel="nofollow">UAE Government portal – Value Added Tax</a>; '
       '<a href="https://u.ae/-/media/Information-and-services/Finance-and-Investment/VAt-guidelines/Zero-VAT-rated-supplies-En.pdf" rel="nofollow">u.ae – Zero-rated and exempt supplies</a>; '
       '<a href="https://mof.gov.ae/en/news/ministry-of-finance-to-implement-vat-law-amendments-starting-january-2026" rel="nofollow">Ministry of Finance – VAT law amendments from January 2026</a>; '
       '<a href="https://mof.gov.ae/en/news/the-cabinet-issues-a-decision-on-the-application-of-the-reverse-charge-mechanism-for-precious-metals-and-stones-among-vat-registered-businesses-in-the-uae/" rel="nofollow">Ministry of Finance – Cabinet Decision No. 127 of 2024</a>. '
       'Examples are calculated with this page’s formula. For information only; the FTA’s rules and your tax invoice prevail.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'UAE VAT Calculator 2026 – Add or Remove 5% VAT, Tourist Refund'
DESC = 'Add or remove 5% UAE VAT in AED, find the VAT in a price and estimate a tourist refund. 2026 FTA rules: AED 375,000 registration threshold, returns in 28 days'
SUMMARY = ('VAT in the UAE is <b>5%</b> in 2026: multiply a net price by 1.05 to add it (AED 1,000 → AED 1,050), '
           'or divide a VAT-inclusive price by 1.05 to remove it. Businesses must register once taxable supplies and imports pass '
           'AED 375,000 a year, and tourists get back the VAT minus 13% and AED 3.60 per tax-free transaction.')

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form, calc=calc)
    add_top(out, [('By', 'Hong Life Calculators editorial team'), ('Checked', CHK), ('Sources', 'FTA, u.ae, Ministry of Finance')],
            [('form', 'Calculator'), ('howmuch', 'How much is VAT'), ('formula', 'Formula and Excel'), ('tables', 'VAT on common amounts'),
             ('examples', 'Worked examples'), ('registration', 'Registration threshold'), ('types', 'Zero-rated and exempt'),
             ('refund', 'Tourist refund'), ('file', 'Filing and paying'), ('mistakes', 'Common mistakes'), ('faq', 'FAQ')],
            'On this page', views=('#hl-vat', 'en'))
    print(out)
    for k, v in [('X1', X1), ('X2', X2), ('X3', X3), ('X4', X4), ('X5', X5), ('X6', X6), ('X7', X7), ('X8', X8), ('X9', X9)]:
        print(k, [round(x, 2) for x in v])
