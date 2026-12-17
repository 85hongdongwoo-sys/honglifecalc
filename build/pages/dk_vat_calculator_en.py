"""Denmark VAT (moms) calculator – English page for expats, freelancers and foreign businesses, enriched 17 Dec 2026.
Written separately from /dk/momsberegner.html (that page is for Danish shoppers and small firms; this one follows an
expat freelancer invoicing Danish, EU and non-EU clients). Not a translation.

Page formula (re-implemented below as vat()): ex VAT -> net = a, gross = a x (1 + r); incl. VAT -> net = a / (1 + r),
gross = a; VAT = gross - net; VAT share = VAT / gross. Ids a, mode, r kept.

Calculator changes (form= / calc= passed to build()):
- Output was printed with the en-DK Intl locale ("1.250,00 kr.", Danish separators) on an English page; it now prints
  "DKK 1,250.00", like the fixed English salary page (build/pages/dk_salary_after_tax_en.py).
- New rate option 0% (exempt supply, EU reverse charge, export / non-EU client): net = gross, VAT 0.
- The 25% formula itself was right. Same calc code is used by /dk/momsberegner.html, /no/vat-calculator.html,
  /no/mva-kalkulator.html, /se/vat-calculator.html, /se/momskalkylator.html (grep of /tmp/hl_orig). No calculation bug in
  any of them. /se/momskalkylator.html has a wrong label on the gross-price row ("Bidrag + lån per studievecka"):
  fixed at deploy by build/patch_se_moms_label.py. The en-NO / en-SE pages print local separators too (cosmetic, not patched).

Official sources, checked 17 December 2026:
- info.skat.dk Den juridiske vejledning 2026-2, D.A.9 Momssatsen ML § 33 (https://info.skat.dk/data.aspx?oid=1921136):
  "Afgiften udgør 25 pct. af afgiftsgrundlaget"; 25% of the base = 20% of the price incl. VAT; one rate, no reduced rate;
  some supplies at 0% (D.A.10).
- JV 2026-2 D.A.14.1.2 (https://info.skat.dk/data.aspx?oid=2049565): no registration if taxable supplies do not exceed
  DKK 50,000 in a calendar year or the preceding calendar year (ML § 71 e); duty arises when the limit is exceeded;
  foreign businesses must always register regardless of turnover (unless they use the small-business scheme).
- JV 2026-2 D.A.14.2.2.2 (https://info.skat.dk/data.aspx?oid=2397878): calendar-year test incl. previous year; exemption
  stops from the supply that takes the year over the limit (example 51,500); voluntary registration possible.
- skat.dk (en) When does your business have to report and pay VAT? (updated 28 Apr 2026)
  https://skat.dk/en-us/businesses/vat/deadlines-filing-vat-returns-and-paying-vat : half-yearly < DKK 5m, quarterly 5-50m,
  monthly > 50m; newly registered -> quarterly; Q3 2026 due 1 Dec 2026, Q4 2026 due 1 Mar 2027, H2 2026 due 1 Mar 2027,
  monthly Nov 2026 due 28 Dec 2026, Dec 2026 due 25 Jan 2027; EU sales without VAT Q4 2026 due 25 Jan 2027; OSS Q4 2026 due 31 Jan 2027.
- skat.dk start-up guide (updated 16 Nov 2026)
  https://skat.dk/erhverv/guides-og-webinarer-til-start-ups/start-up-med-skat/for-virksomheder/moms/del-1-bliv-klar :
  new businesses normally quarterly; due 2 months and 1 day after the quarter; missed return -> provisional assessment, DKK 1,400.
- skat.dk (en) Sale of goods and services in the EU (updated 24 Aug 2026)
  https://skat.dk/en-us/businesses/vat/vat-on-international-trade/vat-on-sales-to-businesses/trading-with-eu-countries/sale-of-goods-and-services-in-the-eu :
  B2B services: buyer pays VAT in own country, invoice must state reverse charge + buyer's VAT number, report "EU sales
  exclusive of VAT" by the 25th; exceptions: Danish property, hotel stays, events/restaurant services in Denmark.
- skat.dk (en) Selling goods and services outside the EU (updated 24 Aug 2026)
  https://skat.dk/en-us/businesses/vat/vat-on-international-trade/vat-on-sales-to-businesses/trading-with-non-eu-countries/selling-goods-and-services :
  normally no Danish VAT on B2B services to non-EU; exceptions consultancy, advertising, hiring out labour used in DK;
  report value in box C; document the buyer is a business.
- skat.dk Momsfradrag for forplejning og hotel (updated 4 Nov 2025)
  https://skat.dk/erhverv/moms/fradrag-for-moms/udgifter-du-kan-faa-momsfradrag-for/momsfradrag-for-forplejning-og-hotel :
  hotel room 100% of VAT, breakfast/restaurant 25%, travel/conference restaurant 25%, staff party 25%, entertainment 0%.
- JV 2026-2 D.A.5 Momsfritagelser uden fradragsret (https://info.skat.dk/data.aspx?oid=1921132): list of ML § 13 stk. 1 exemptions.
- skat.dk Intro til lønsumsafgift (updated 18 Sep 2025) https://skat.dk/erhverv/loensumsafgift/intro-til-loensumsafgift :
  businesses selling VAT-exempt services (doctors, dentists, physios, psychologists, banks, taxis); register above DKK 80,000 / 12 months.
- info.skat.dk A.B.3.3.1.6 Forenklede fakturaer (https://info.skat.dk/data.aspx?oid=2068791): simplified invoice under
  DKK 3,000; VAT may be stated as 20% of the total incl. VAT; full invoice if a business buyer asks, services to
  private persons of DKK 5,000+ incl. VAT, distance sales to the EU.
- SKM2026.86.SR (https://info.skat.dk/data.aspx?oid=2460662): author's royalties VAT-exempt (not used on this page).
- retsinformation.dk LOV nr 1001 af 17/11/2026 "Lov om ændring af momsloven (Indførelse af nulmoms på bøger)"
  (https://www.retsinformation.dk/eli/lta/2026/1001): law exists; full text (start date, scope) not readable today.
Left out (not verified on an official page today): start date and scope of zero VAT on books (press reports say
1 July 2027 – not used), 0% on newspapers, EU SME scheme EUR 100,000 limit, OSS EUR 10,000 threshold, VAT return box
names other than box C, lønsumsafgift rates, H1 deadline, how long a new business stays quarterly.
Blocked today: skat.dk/erhverv/moms, svmn.dk book fact sheet, ft.dk L 36 B pages, retsinformation PDF.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/dk/vat-calculator.html'
CHK = '17 December 2026'
R = 0.25


def vat(a, r=R, ex=True):
    net = a if ex else a / (1 + r)
    gross = a * (1 + r) if ex else a
    return net, gross - net, gross


def k(x, d=2):
    return f'DKK {x:,.{d}f}'


# tables
T1 = []
for a in [100, 500, 750, 1000, 5000, 10000, 50000, 100000]:
    n, v, g = vat(a)
    T1.append([k(a), k(v), k(g)])
T2 = []
for a in [100, 249, 1000, 4995, 12500, 50000]:
    n, v, g = vat(a, ex=False)
    T2.append([k(a), k(n), k(v)])

# worked examples
HR = vat(750)                       # hourly rate
MO = vat(140 * 750)                 # a month for a Danish client
assert MO == (105000, 26250, 131250)
LAP = vat(14995, ex=False)          # laptop bought incl. moms
assert round(LAP[0], 2) == 11996 and round(LAP[1], 2) == 2999
ROOM = vat(1250, ex=False)          # hotel room incl.
BRK = vat(150, ex=False)            # breakfast incl.
BRK_DED = BRK[1] * 0.25
assert round(ROOM[1], 2) == 250 and round(BRK[1], 2) == 30 and round(BRK_DED, 2) == 7.5
# quarter: three months of Danish invoices, purchases incl. VAT
Q_SALES = 3 * 140 * 750
Q_OUT = vat(Q_SALES)[1]
Q_BUY_GROSS = 14995 + 3 * 1500 + 3 * 299
Q_IN = vat(Q_BUY_GROSS, ex=False)[1]
Q_PAY = Q_OUT - Q_IN
assert Q_OUT == 78750 and round(Q_IN, 2) == 4078.4 and round(Q_PAY, 2) == 74671.6
# side job crossing DKK 50,000 in December
SIDE = 4500
assert SIDE * 11 == 49500 and SIDE * 12 == 54000
DEC = vat(SIDE)
# "subtract 25%" mistake
WRONG = 1250 * 0.75
assert vat(1250, ex=False)[0] == 1000 and WRONG == 937.5

ex_rows = [
    ['Hourly rate to a Danish company', 'DKK 750 + VAT', k(HR[0]), k(HR[1]), k(HR[2])],
    ['140 hours for a Danish client', 'DKK 105,000 + VAT', k(MO[0]), k(MO[1]), k(MO[2])],
    ['Same work for a German company', 'reverse charge, 0%', k(105000), k(0), k(105000)],
    ['Same work for a US company', 'outside the EU, 0%', k(105000), k(0), k(105000)],
    ['Laptop bought in a Danish shop', 'DKK 14,995 incl.', k(LAP[0]), k(LAP[1]), k(LAP[2])],
    ['Hotel room on a work trip', 'DKK 1,250 incl.', k(ROOM[0]), k(ROOM[1]), k(ROOM[2])],
    ['Hotel breakfast', 'DKK 150 incl.', k(BRK[0]), k(BRK[1]), k(BRK[2])],
]

form = ('<form class="card" id="form" onsubmit="return false"><h2>Price</h2><label class="f"><span>Amount (DKK)</span>'
        '<input id="a" inputmode="decimal" value="1,000"></label><label class="f"><span>The amount…</span>'
        '<select id="mode" style="width:100%;max-width:100%;min-width:0;text-overflow:ellipsis">'
        '<option value="ex" selected>Amount excludes VAT – add VAT</option>'
        '<option value="in">Amount includes VAT – take VAT out</option></select></label>'
        '<label class="f"><span>VAT rate</span><select id="r" style="width:100%;max-width:100%;min-width:0;text-overflow:ellipsis">'
        '<option value="25" selected>25% – Danish standard rate</option>'
        '<option value="0">0% – exempt, EU reverse charge or non-EU client</option></select></label></form>')

calc = r"""function calc(){const a=num('a'),r=+$('r').value/100,ex=$('mode').value==='ex';
 const m=x=>'DKK '+new Intl.NumberFormat('en-GB',{minimumFractionDigits:2,maximumFractionDigits:2}).format(x);
 const net=ex?a:a/(1+r),gross=ex?a*(1+r):a,v=gross-net;
 return big(ex?'Price including VAT':'Price excluding VAT',m(ex?gross:net),'VAT '+m(v)+' at '+pc(r,0))+kv([['Net price (excl. VAT)',m(net)],['VAT '+pc(r,0),m(v),'neg'],['Gross price (incl. VAT)',m(gross)],['VAT share of the gross price',pc(gross?v/gross:0,2)]])}
"""

FAQ = [
    ('What is the VAT rate in Denmark in 2026?',
     'One rate: 25%. Denmark has no reduced rate for food, hotels or restaurants. Some services are exempt instead, and a few supplies are zero-rated.'),
    ('How do I take moms out of a Danish price?',
     'Divide by 1.25, or multiply by 0.8. DKK 1,250 incl. moms is DKK 1,000 before VAT, so the VAT is DKK 250. That is 20% of the price you paid.'),
    ('Why is the VAT 20% of the shop price and not 25%?',
     'Because the 25% is added to the net price. DKK 100 + DKK 25 = DKK 125, and 25 is one fifth of 125. Skattestyrelsen states the same thing: 25% of the base is 20% of the price including VAT.'),
    ('When does a freelancer in Denmark have to register for VAT?',
     'When taxable sales go over DKK 50,000 in a calendar year. If you went over in the previous calendar year, you must be registered for the whole of this year too.'),
    ('Do I charge Danish VAT to a client in another EU country?',
     'Not for most services to a VAT-registered business. You invoice without Danish VAT, write that reverse charge applies and show the client\'s VAT number. The client pays VAT in their own country.'),
    ('Do I charge VAT to a client in the US or UK?',
     'Usually not for services to a business outside the EU. Keep proof that the client is a business and report the amount in box C. Consultancy, advertising and hired-out staff used in Denmark are exceptions.'),
    ('How often do I file a VAT return?',
     'New businesses normally file every quarter. After that, firms under DKK 5 million a year file every six months, DKK 5–50 million quarterly and above DKK 50 million monthly.'),
    ('When is the VAT for Q4 2026 due?',
     '1 March 2027. Q3 2026 was due on 1 December 2026. Half-yearly filers also have 1 March 2027 for the second half of 2026.'),
    ('Can I deduct VAT on a hotel and meals on a work trip?',
     'The room: yes, all of the VAT. Breakfast and restaurant meals: only 25% of the VAT. Ask the hotel to split room and food on the bill.'),
    ('Is there VAT on books in Denmark?',
     'Yes, 25% as of December 2026. Parliament passed a law on zero VAT for books in November 2026 (Act no. 1001 of 17 November 2026). Check skat.dk for the date it applies before you change any prices.'),
]

art = f'''
<p>Danish prices in shops include moms. Invoices between businesses usually don't. That gap is where most mistakes happen, so the calculator works both ways: add 25% to a net amount, or pull the VAT out of a price that already contains it.</p>

<h2 id="table">Common amounts with 25% moms</h2>
<p>Start with a net amount, the price before VAT. Multiply by 1.25 and you have the gross price.</p>
{table(['Net (excl. VAT)', 'VAT 25%', 'Gross (incl. VAT)'], T1)}
<p>And the other way. These are prices you see on a receipt or a price tag. Divide by 1.25 to get the net price.</p>
{table(['Price incl. moms', 'Net price', 'VAT inside'], T2)}
<p>A quick check: the VAT inside a Danish shop price is always exactly one fifth of it. DKK 4,995 for a sofa contains DKK 999 of moms. If your number is a quarter of the price, you have subtracted 25% instead of dividing by 1.25. On DKK 1,250 that mistake gives {k(WRONG)} instead of DKK 1,000.00.</p>

<h2 id="examples">Seven cases from a freelancer\'s month</h2>
<p>Meet Ana. She moved to Copenhagen, set up a sole proprietorship (enkeltmandsvirksomhed) with a CVR number and works as a web developer at DKK 750 an hour. Here is how VAT looks on her invoices and her own costs.</p>
<div id="ex-table">{table(['Case', 'Starting point', 'Net', 'VAT', 'Total'], ex_rows)}</div>
<h3>Invoicing a Danish company</h3>
<p>Ana bills a Danish agency for 140 hours. Net, that's DKK 105,000. She adds 25% moms, so the invoice total is <b>{k(MO[2])}</b>. The agency pays it all, then gets the {k(MO[1])} back in its own VAT return. For a Danish business client, the VAT is a pass-through. That is why Danish B2B quotes are almost always given "ekskl. moms".</p>
<p>If her client were a private person, the same 140 hours would cost them the full {k(MO[2])}. Private people can't get the VAT back. When you quote a private client, quote the price with moms, or say clearly that moms comes on top.</p>
<h3>A client in Germany: reverse charge</h3>
<p>Next month the same work goes to a company in Berlin with a German VAT number. Ana does not add Danish VAT. The invoice shows DKK 105,000, the client's VAT number and the words "reverse charge". The German company works out and pays German VAT itself. Ana reports the sale under "EU sales exclusive of VAT" in E-tax by the 25th of the month after.</p>
<p>The rule has limits. Services tied to Danish property, a hotel stay in Denmark, or a ticketed event or restaurant service in Denmark keep Danish VAT, even for a foreign business client.</p>
<h3>A client in the US</h3>
<p>For a business client outside the EU, Ana normally charges no Danish VAT either. She saves proof that the buyer is a business, such as a printout of its company registration, and puts the amount in box C of her VAT return. One trap: consultancy, advertising and hired-out staff used by the client in Denmark keep Danish VAT. Pure remote development for a US product is not that.</p>
<p>In the calculator, both foreign cases are the 0% option: the total stays at DKK 105,000.</p>
<h3>Buying a laptop</h3>
<p>Ana buys a new laptop for DKK 14,995 in a shop in Copenhagen. Divide by 1.25: the net price is {k(LAP[0])} and the moms is {k(LAP[1])}. Because she is VAT-registered and the laptop is for work, she can deduct that {k(LAP[1])} as input VAT (købsmoms). A freelancer who is not registered can't. For them the laptop simply costs DKK 14,995.</p>
<h3>A hotel night in Aarhus</h3>
<p>For a client workshop she stays one night: room DKK 1,250, breakfast DKK 150, both including moms. The room's VAT, {k(ROOM[1])}, is fully deductible. For breakfast, the VAT is {k(BRK[1])}, but only a quarter of it counts: {k(BRK_DED)}. Food and drink at restaurants on work trips and conferences follow the same 25% rule. Christmas lunches for staff do too, while entertainment gives no deduction at all.</p>

<h2 id="quarter">One quarter of VAT, start to finish</h2>
<p>A newly registered business normally settles VAT every quarter. Say Ana bills the Danish agency DKK 105,000 net in each of the three months. Her output VAT (salgsmoms) is 25% of DKK 315,000: <b>{k(Q_OUT, 2)}</b>.</p>
<p>Her costs in the same quarter, all incl. moms: the laptop (DKK 14,995), a coworking desk at DKK 1,500 a month and a phone plan at DKK 299 a month. That's DKK {Q_BUY_GROSS:,} in total. The VAT inside is one fifth, {k(Q_IN)}. She pays the difference: {k(Q_PAY)}.</p>
<p>Put that money aside as it comes in. The return is due two months and one day after the quarter ends; for Q3 2026 that was 1 December 2026, and Q4 2026 is due on 1 March 2027. If you don't file, Skattestyrelsen sets a provisional amount, and that costs a DKK 1,400 fee on top.</p>

<h2 id="register">The DKK 50,000 limit</h2>
<p>You don't have to register for VAT while your taxable sales stay at or below <b>DKK 50,000</b> in a calendar year. Since 2025 the test uses calendar years, not a rolling 12 months. You can only stay out this year if you were under the limit last year too. A brand-new business counts last year as zero.</p>
<p>Example: Ana\'s partner proofreads English texts on the side for DKK 4,500 a month, all to Danish clients. After November 2026 her total is DKK 49,500. December\'s invoice takes the year to DKK 54,000. From that sale on, she must charge VAT, so the December invoice becomes {k(DEC[2])} including {k(DEC[1])} of moms. And because 2026 went over the limit, she can\'t use the exemption in 2027 either.</p>
<p>Two more things trip up newcomers. A business based abroad with no Danish establishment has to register in Denmark when it makes taxable sales here, whatever the turnover, unless it uses the EU small-business scheme. And you can register voluntarily below the limit. That makes sense if you sell mostly to businesses and buy expensive equipment, because you then get your input VAT back. If your clients are private people, staying under the limit keeps your prices 20% lower than a registered competitor\'s.</p>

<h2 id="periods">How often you file</h2>
{table(['VAT period', 'Who', 'Next deadlines'], [
    ['Half-yearly', 'Taxable sales under DKK 5 million a year, returns filed and paid on time', 'H2 2026: 1 March 2027'],
    ['Quarterly', 'DKK 5–50 million a year, and newly registered businesses', 'Q3 2026: 1 Dec 2026 · Q4 2026: 1 March 2027'],
    ['Monthly', 'Over DKK 50 million a year (or on request)', 'Nov 2026: 28 Dec 2026 · Dec 2026: 25 Jan 2027'],
])}
<p>EU sales without VAT have their own monthly or quarterly list, due on the 25th (Q4 2026: 25 January 2027). The One Stop Shop (OSS) return, used for sales to private customers in other EU countries, is separate too; Q4 2026 is due on 31 January 2027.</p>

<h2 id="exempt">What has no moms at all</h2>
<p>Some activities are exempt. That's different from 0%: an exempt business charges no VAT, but it also can't deduct VAT on what it buys. The main groups in the VAT Act (momsloven § 13) are health care, social care, teaching, renting out and selling real property, insurance, financial services, passenger transport, postal services, lotteries and gambling, undertakers, and some cultural and sports activities.</p>
<p>So a private doctor, a driving school or a landlord renting a flat doesn't add 25%. Many exempt businesses pay a different tax instead, lønsumsafgift, which is based on wages and profit. Doctors, dentists, physiotherapists, psychologists, banks and taxi firms are typical examples; registration starts when the base passes DKK 80,000 in 12 months.</p>
<p>If you teach English or yoga as a freelancer, check the exemption rules carefully before you send your first invoice. Whether teaching is exempt depends on what is taught and to whom, and the line is not always where you would guess. When in doubt, ask Skattestyrelsen for a binding answer (bindende svar) first.</p>

<h2 id="receipts">Receipts and invoices</h2>
<p>For a sale under DKK 3,000 a simplified invoice is enough: your name, address, CVR number, a running invoice number, date, what was sold, the total and the VAT. The VAT can be shown as "20% of the total including VAT". A business client can still ask for a full invoice. Services to private people of DKK 5,000 or more including VAT always need a full invoice.</p>
<p>Keep the invoices from your own purchases too. They are your proof for every krone of input VAT you deduct.</p>

<h2 id="books">What changes for books</h2>
<p>In November 2026 the Danish parliament passed a law introducing zero VAT on books (Act no. 1001 of 17 November 2026). As of December 2026, the official VAT guide still describes one rate of 25% with no exception for books, so a DKK 299.95 novel still contains about DKK 60 of moms. If you sell books, wait for Skattestyrelsen\'s guidance on the start date and on which formats are covered before you reprice. Nothing else about the 25% rate has changed for 2026.</p>
<h2 id="faq" style="margin-top:22px">FAQ</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://info.skat.dk/data.aspx?oid=1921136" rel="nofollow">Skattestyrelsen – Den juridiske vejledning 2026-2, D.A.9 VAT rate (ML § 33)</a>; <a href="https://info.skat.dk/data.aspx?oid=2049565" rel="nofollow">D.A.14.1.2 Registration</a>; <a href="https://info.skat.dk/data.aspx?oid=2397878" rel="nofollow">D.A.14.2.2.2 DKK 50,000 small-business rule</a>; <a href="https://skat.dk/en-us/businesses/vat/deadlines-filing-vat-returns-and-paying-vat" rel="nofollow">skat.dk – VAT periods and deadlines</a>; <a href="https://skat.dk/erhverv/guides-og-webinarer-til-start-ups/start-up-med-skat/for-virksomheder/moms/del-1-bliv-klar" rel="nofollow">skat.dk – start-up guide, VAT</a>; <a href="https://skat.dk/en-us/businesses/vat/vat-on-international-trade/vat-on-sales-to-businesses/trading-with-eu-countries/sale-of-goods-and-services-in-the-eu" rel="nofollow">skat.dk – sales to EU businesses</a>; <a href="https://skat.dk/en-us/businesses/vat/vat-on-international-trade/vat-on-sales-to-businesses/trading-with-non-eu-countries/selling-goods-and-services" rel="nofollow">skat.dk – sales outside the EU</a>; <a href="https://skat.dk/erhverv/moms/fradrag-for-moms/udgifter-du-kan-faa-momsfradrag-for/momsfradrag-for-forplejning-og-hotel" rel="nofollow">skat.dk – VAT deduction for meals and hotels</a>; <a href="https://info.skat.dk/data.aspx?oid=1921132" rel="nofollow">D.A.5 VAT exemptions (ML § 13)</a>; <a href="https://skat.dk/erhverv/loensumsafgift/intro-til-loensumsafgift" rel="nofollow">skat.dk – lønsumsafgift</a>; <a href="https://info.skat.dk/data.aspx?oid=2068791" rel="nofollow">A.B.3.3.1.6 Simplified invoices</a>; <a href="https://www.retsinformation.dk/eli/lta/2026/1001" rel="nofollow">Retsinformation – Act no. 1001 of 17/11/2026 (zero VAT on books)</a>. Examples are calculated with this page\'s formula. General information, not tax advice.</p>'''

TITLE = 'Denmark VAT Calculator 2026 – 25% Moms, Reverse Charge & DKK 50,000'
DESC = 'Add or remove 25% Danish moms. 2026 rules for freelancers: DKK 50,000 registration limit, EU reverse charge, VAT periods and deadlines, worked invoices.'

out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'Skattestyrelsen, momsloven, Retsinformation')],
        [('form', 'Calculator'), ('table', 'Common amounts'), ('examples', 'Freelancer cases'), ('quarter', 'One VAT quarter'),
         ('register', 'The DKK 50,000 limit'), ('periods', 'VAT periods & deadlines'), ('exempt', 'Exempt activities'),
         ('receipts', 'Receipts and invoices'), ('books', 'Books'), ('faq', 'FAQ')],
        views=('#ex-table', 'en'))
print(out)
print(HR, MO, LAP, ROOM, BRK, BRK_DED, Q_OUT, Q_IN, Q_PAY, DEC)
