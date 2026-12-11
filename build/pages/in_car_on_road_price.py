"""India car on-road price calculator (enriched 2026-12-11). Indian English, Rs with lakh grouping.

Page formula (re-implemented below as orp()): road tax = rate % x base, where base is the ex-showroom price (most state
RTOs) or, if the user picks it, the price without GST (BH series, Rule 51B CMVR); GST inside the ex-showroom price =
price x g / (100 + g) (shown for information only, it is already in the price); TCS = 1% of the ex-showroom price when it
is above Rs 10 lakh and the TCS box is ticked; on-road = ex-showroom + road tax + insurance + other charges + TCS; the
page also shows the cost after the TCS is set off against income tax (on-road - TCS).

Calc changes vs original (input ids x, rt, ins, o, tcs kept): the TCS box is now ticked by default (the original made
the buyer tick it, so a Rs 12 lakh car showed no TCS by default although the dealer must collect it); added GST slab
select (g) to show the GST already inside the price, road-tax base select (rb) for BH-series cars, and a fuller
breakdown (insurance, other charges, cost after TCS credit). Original formula otherwise unchanged.

Official sources checked 11 December 2026:
- PIB, Ministry of Heavy Industries, 4 Sep 2025 (PRID 2163763) and 8 Sep 2025 (PRID 2164720): small cars 28% -> 18%
  (petrol < 1200 cc and length not over 4 m; diesel < 1500 cc and length not over 4 m); large cars flat 40% with no cess.
- PIB, MoRTH (PRID 2165916): small cars 18%, large cars "28% + cess" -> 40% flat, effective 22 September 2025.
- PIB Ministry of Finance document (static.pib.gov.in doc202594628501.pdf): revised rates apply from 22 Sep 2025.
- GST Council, "GST rate on all Electric Vehicles reduced from 12% to 5%" (27 Jul 2019, page live 11/12/2026).
- Income Tax Department, section 394 Income-tax Act 2025 page: Table Sl. 6, sale consideration exceeding ten lakh
  rupees of a motor vehicle, seller collects 1%; Income-tax Act 2025 in force from 1 April 2026 (incometaxindia.gov.in
  press page); TCS page: Rs 10 lakh limit per vehicle, on full consideration, credit in year of collection.
- MoRTH draft G.S.R. 441(E), 14 Jun 2023 (static.pib.gov.in doc2023620214501.pdf) carrying the private-car third-party
  base premiums of G.S.R. 394(E), 25 May 2022 (in force 1 June 2022): 1-year <=1000 cc 2,094 / 1000-1500 cc 3,416 /
  >1500 cc 7,897; new-car 3-year 6,521 / 10,640 / 24,596; EV 1-year <=30 kW 1,780 / 30-65 kW 2,904 / >65 kW 6,712;
  EV 3-year 5,543 / 9,044 / 20,907; 7.5% discount for hybrid electric vehicles; 50% for vintage cars. IRDAI
  policyholder.gov.in rules list shows the 2022 Rules (25-05-2022) as the current, non-archived rules; no later
  private-car revision found (news reports of a proposed hike, no notification).
- Karnataka LA Bill No. 12 of 2026 (prsindia.org copy of bill text, 25 Mar 2026): existing Part A5 lifetime tax on new
  non-transport motor cars 13% (cost up to 5 lakh), 14% (5-10 lakh), 17% (10-20 lakh), 18% (above 20 lakh); bill proposes
  EV rates 5% / 8% / 10% (up to 10 lakh / 10-25 lakh / above 25 lakh), commencement by gazette notification.
- Maharashtra LA Bill No. 24 of 2025 (prsindia.org): one-time tax cap raised from Rs 20 lakh to Rs 30 lakh; battery
  vehicles costing over Rs 30 lakh taxed at 6%; CNG/LPG entries up by one point.
- G.S.R. 594(E), 26 Aug 2021, Rule 51B CMVR (copy on transport.py.gov.in) and PIB 28 Aug 2021 / 21 Jul 2022: BH series,
  tax on invoice price excluding GST, 8% below 10 lakh, 10% 10-20 lakh, 12% above 20 lakh, +2% diesel, -2% electric,
  levied for two years or multiples of two; for defence, Central/State Govt and PSU staff, private companies with offices
  in four or more States/UTs.
Left out (could not verify on an official site today): Delhi, Maharashtra individual-rate, Tamil Nadu and other state
road-tax slabs, Karnataka cess, RTO registration / smart-card / hypothecation fees, FASTag price, own-damage premium,
GST rate on motor insurance, hybrid-specific GST, whether the Karnataka EV bill has been notified.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/in/car-on-road-price-calculator.html'
CHK = '11 December 2026'


def jsround(x):
    import math
    return math.floor(x + 0.5)


def ind(x):
    s = str(int(jsround(abs(x))))
    if len(s) > 3:
        h, t = s[:-3], s[-3:]
        parts = []
        while len(h) > 2:
            parts.insert(0, h[-2:]); h = h[:-2]
        if h: parts.insert(0, h)
        s = ','.join(parts) + ',' + t
    return ('−' if x < 0 else '') + '₹' + s


def orp(x, rt=10, ins=35000, o=10000, tcs=True, g=18, rb='x'):
    gst = x * g / (100 + g)
    base = x - gst if rb == 'n' else x
    r = base * rt / 100
    t = x * 0.01 if tcs and x > 1000000 else 0
    tot = x + r + ins + o + t
    return dict(gst=gst, base=base, r=r, t=t, tot=tot, net=tot - t)


D = orp(850000)

# common ex-showroom prices at the default 10% road tax, ₹35,000 insurance, ₹10,000 extras
com_rows = []
for x in [500000, 700000, 850000, 1000000, 1050000, 1500000, 2000000, 3000000]:
    a = orp(x)
    com_rows.append([ind(x), ind(a['r']), ind(a['t']) if a['t'] else '–', ind(a['tot']), ind(a['net'])])

# Karnataka bands (lifetime tax only)
def ka(x):
    return 13 if x <= 500000 else 14 if x <= 1000000 else 17 if x <= 2000000 else 18

E1 = orp(650000, rt=ka(650000), ins=30000, o=8000)
E2 = orp(1200000, rt=ka(1200000), ins=45000, o=15000)
E3 = orp(2500000, rt=ka(2500000), ins=90000, o=25000, g=40)
E4 = orp(1000000, rt=0, ins=32000, o=10000, g=5)
E5 = orp(1000000, rt=8, ins=40000, o=10000, rb='n')
E5x = orp(1000000, rt=8, ins=40000, o=10000)
# 10 lakh boundary
B1 = orp(1000000); B2 = orp(1001000)

ka_rows = []
for x in [450000, 650000, 950000, 1200000, 1800000, 2500000]:
    k = ka(x)
    ka_rows.append([ind(x), f'{k}%', ind(x * k / 100)])

form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><p style="margin:0 0 8px"><a href="/hi/car-on-road-price-calculator.html" hreflang="hi">हिन्दी में देखें</a></p><label class="f"><span>Ex-showroom price</span><div class="money"><input id="x" inputmode="decimal" value="8,50,000"></div><small>The price on the dealer’s quote. GST is already inside it.</small></label><label class="f"><span>GST slab of this car (already in the price)</span><select id="g"><option value="18" selected>18% – small car (petrol under 1,200 cc / diesel under 1,500 cc, up to 4 m)</option><option value="40">40% – bigger car or SUV</option><option value="5">5% – electric car</option></select></label><label class="f"><span>Road tax / registration (% of price)</span><input id="rt" inputmode="decimal" value="10"><small>Your state’s rate. Karnataka, for example: 13% up to ₹5 lakh, 14% up to ₹10 lakh, 17% up to ₹20 lakh, 18% above.</small></label><label class="f"><span>Road tax is charged on</span><select id="rb"><option value="x" selected>Ex-showroom price (most state RTOs)</option><option value="n">Price without GST (BH-series number)</option></select></label><label class="f"><span>First-year insurance</span><div class="money"><input id="ins" inputmode="decimal" value="35,000"></div><small>Use the insurer’s quote. It includes 3-year third-party cover for a new car.</small></label><label class="f"><span>FASTag, handling, accessories</span><div class="money"><input id="o" inputmode="decimal" value="10,000"></div></label><label class="chk"><input type="checkbox" id="tcs" checked> Add 1% TCS when the price is above ₹10 lakh (you get it back against income tax)</label></form>'''

calc = '''function calc(){const x=num('x'),g=$('g')?+$('g').value:18,gst=x*g/(100+g),base=($('rb')&&$('rb').value=='n')?x-gst:x,r=base*num('rt')/100,ins=num('ins'),o=num('o'),t=$('tcs').checked&&x>1000000?x*.01:0,tot=x+r+ins+o+t;
 const rows=[['Ex-showroom price',R(x)],['GST already inside it ('+g+'%)',R(gst)],[L.r+(base!==x?' (on '+R(base)+')':''),R(r)],['Insurance',R(ins)],['FASTag, handling, accessories',R(o)],['TCS (1%)',t?R(t):(x>1000000?'not added':'none – price ₹10 lakh or less')]];
 if(t)rows.push(['Cost after TCS credit',R(tot-t),'pos']);
 return big(L.p,R(tot),x>0?'≈ '+(tot/x*100-100).toFixed(1)+'% above ex-showroom':'')+kv(rows)}'''

TB = lambda i, h, r: f'<div id="{i}">{table(h, r)}</div>'

art = f'''
<p>The on-road price of a car in India is the ex-showroom price plus your state’s road tax and registration, the first insurance premium and small extras such as FASTag – and 1% TCS if the car costs more than <b>₹10 lakh</b>. Since 22 September 2025 GST inside the ex-showroom price is 18% for small cars and 40% for bigger ones, with no cess. On an ₹8,50,000 car with 10% road tax, ₹35,000 insurance and ₹10,000 extras, you pay about <b>{ind(D['tot'])}</b>.</p>

<h2 id="breakup">What goes into the on-road price</h2>
<p>Take a common quote. A hatchback is listed at ₹8,50,000 ex-showroom. The RTO wants 10% road tax, so that is {ind(D['r'])}. The insurer charges ₹35,000 for the first year. FASTag, number plates and the dealer’s small charges come to ₹10,000. Add it all up and the car costs {ind(D['tot'])} on the road – about {(D['tot'] / 850000 * 100 - 100):.1f}% more than the price in the advert.</p>
<p>Each line comes from a different place, and that is why quotes from two cities rarely match.</p>
{table(['Part of the price', 'Who sets it', 'Rule in 2026 (checked {})'.format(CHK)], [
    ['Ex-showroom price', 'Car maker and dealer', 'Includes GST: 18% for small cars, 40% for other cars, 5% for electric cars'],
    ['Road tax (lifetime or one-time tax)', 'Your state transport department', 'A % of the vehicle cost, different in every state; paid once at registration'],
    ['Registration and number plate', 'RTO under the Motor Vehicles Act', 'Small fixed fees, shown on the Parivahan / VAHAN receipt'],
    ['Insurance', 'Insurer; third-party part fixed by MoRTH with IRDAI', 'New car: 3-year third-party cover, e.g. ₹10,640 base premium for 1,000–1,500 cc'],
    ['TCS', 'Income-tax Act, 2025, section 394', '1% of the price if it is more than ₹10 lakh; credited back to you'],
    ['FASTag, accessories, handling', 'Dealer / bank', 'Accessories are optional – you can refuse them'],
])}

<h2 id="gst">GST on cars after September 2025</h2>
<p>You do not pay GST as a separate line. It is already inside the ex-showroom price. Still, the slab tells you a lot about why two cars of similar size can be lakhs apart.</p>
<p>From 22 September 2025, after the 56th GST Council meeting, small cars moved from 28% to <b>18%</b>. A small car here means a petrol car under 1,200 cc, or a diesel car under 1,500 cc, and in both cases no longer than 4 metres. Everything bigger – mid-size sedans, most SUVs, luxury cars – now pays a flat 40%. Before, those cars paid 28% plus a compensation cess on top. The cess is gone, so many big cars actually got cheaper. Electric cars stay at 5%, a rate the GST Council fixed in 2019.</p>
<p>Want to know how much GST sits inside your price? Divide by (100 + rate) and multiply by the rate. For an ₹8,50,000 small car: 8,50,000 × 18 ÷ 118 = {ind(D['gst'])}. For a ₹25 lakh SUV at 40%: 25,00,000 × 40 ÷ 140 = {ind(E3['gst'])}. The calculator shows this line too, only for information – it is not added again.</p>

<h2 id="road-tax">Road tax: the biggest number that changes by state</h2>
<p>Road tax is a state subject. Each state has its own Motor Vehicles Taxation Act and decides the rate, the price bands and any concessions. For a private car most states take it once, at the time of first registration, for the life of the vehicle – that is why you hear the terms “lifetime tax” or “one-time tax”. The amount is printed on the registration receipt you get from the VAHAN system.</p>
<p>Karnataka is a good example of how bands work, because its rates are written into law. The table below is from the current Part A5 schedule of the Karnataka Motor Vehicles Taxation Act, as reproduced in the 2026 amendment bill. It shows the lifetime tax only; any cess and the RTO’s registration fees come on top.</p>
{table(['Ex-showroom price', 'Karnataka lifetime tax rate', 'Tax (before cess and fees)'], ka_rows)}
<p>Notice the jump at the band edges. A car at ₹9,50,000 pays 14%, but one at ₹10,50,000 pays 17%. Dealers know this, and so should you: a ₹30,000 accessory pack billed into the invoice can push the price over a band: a car billed at ₹9,90,000 pays ₹1,38,600 at 14%, but at ₹10,20,000 it pays ₹1,73,400 at 17% – ₹34,800 more tax for a ₹30,000 pack.</p>
<p>Other states follow the same idea with different numbers. Maharashtra, for instance, raised the ceiling on its one-time tax from ₹20 lakh to ₹30 lakh in 2025 and started taxing battery cars costing above ₹30 lakh at 6%. Many states also give electric cars a full or partial waiver, and some charge more for diesel or for cars registered in a company’s name. Check your own state transport department’s website or ask the dealer for the RTO line before you sign; then type that rate into the calculator.</p>

<h3 id="bh">BH-series number plate</h3>
<p>If you work for the defence forces, a Central or State government, a PSU, or a private company with offices in four or more states, you can choose a BH (Bharat) series number. It was created so that people who move often do not have to re-register their car in every new state. The tax rules are different: it is charged on the invoice price without GST, at 8% below ₹10 lakh, 10% from ₹10 to 20 lakh and 12% above ₹20 lakh. Diesel cars pay 2% more and electric cars 2% less. You pay it in blocks of two years instead of once. In the calculator, choose “Price without GST” and enter the BH rate.</p>

<h2 id="insurance">Insurance: the fixed part and the part you can bargain</h2>
<p>Car insurance in India has two pieces. Third-party cover pays for damage or injury you cause to others; it is compulsory, and its base premium is fixed by the Ministry of Road Transport and Highways in consultation with IRDAI. Own-damage cover pays for your own car; insurers price it themselves, which is why one quote can be ₹30,000 and another ₹42,000.</p>
<p>A new private car is sold with a three-year third-party policy paid upfront. These are the base premiums set by the Motor Vehicles (Third Party Insurance Base Premium and Liability) Rules, 2022, in force since 1 June 2022. We found no later revision for private cars as of {CHK}.</p>
{table(['Car', 'Third-party, 1 year', 'Third-party, 3 years (new car)'], [
    ['Petrol/diesel up to 1,000 cc', '₹2,094', '₹6,521'],
    ['1,000 cc to 1,500 cc', '₹3,416', '₹10,640'],
    ['Above 1,500 cc', '₹7,897', '₹24,596'],
    ['Electric up to 30 kW', '₹1,780', '₹5,543'],
    ['Electric 30 kW to 65 kW', '₹2,904', '₹9,044'],
    ['Electric above 65 kW', '₹6,712', '₹20,907'],
])}
<p>GST is added on top of these, and hybrid electric cars get 7.5% off the third-party premium. The rest of your insurance bill is own-damage cover and add-ons such as zero depreciation, engine protect and roadside assistance. You do not have to buy the dealer’s policy. Getting two outside quotes before delivery often saves a few thousand rupees.</p>

<h2 id="tcs">TCS on cars above ₹10 lakh</h2>
<p>TCS means tax collected at source. When a car’s sale price is more than ₹10 lakh, the dealer must collect 1% of the full price from you and deposit it with the Income Tax Department. From 1 April 2026 this rule sits in section 394 of the Income-tax Act, 2025 (it used to be section 206C(1F) of the old Act); the rate and the ₹10 lakh limit did not change.</p>
<p>It is not an extra cost in the long run. The amount shows up in your Form 26AS / AIS against your PAN, and you claim it in your income tax return for that tax year. If you owe tax, it reduces the tax; if you don’t, it comes back as a refund.</p>
<p>The limit is per car and it is “more than” ₹10 lakh. A car at exactly ₹10,00,000 has no TCS, total {ind(B1['tot'])} with the default inputs. Raise the price by just ₹1,000 and TCS of {ind(B2['t'])} appears on the whole amount, taking the total to {ind(B2['tot'])}. That is why the calculator also shows “cost after TCS credit”.</p>

<h2 id="examples">Worked examples at common prices</h2>
<p>First, a quick grid at the calculator’s default settings – 10% road tax, ₹35,000 insurance and ₹10,000 extras – so you can see how the total grows with the price.</p>
{TB('ex-table', ['Ex-showroom', 'Road tax 10%', 'TCS 1%', 'On-road price', 'After TCS credit'], com_rows)}
<p>Now five buyers with their own numbers. The insurance and extras are typical quotes, not fixed amounts.</p>
{table(['Buyer', 'Ex-showroom', 'Road tax', 'Insurance + extras', 'TCS', 'On-road'], [
    ['Small petrol hatchback, Bengaluru (14%)', ind(650000), ind(E1['r']), ind(38000), '–', ind(E1['tot'])],
    ['Compact SUV, Bengaluru (17%)', ind(1200000), ind(E2['r']), ind(60000), ind(E2['t']), ind(E2['tot'])],
    ['Large SUV at 40% GST, Bengaluru (18%)', ind(2500000), ind(E3['r']), ind(115000), ind(E3['t']), ind(E3['tot'])],
    ['Electric car, state with full EV waiver (0%)', ind(1000000), '₹0', ind(42000), '–', ind(E4['tot'])],
    ['₹10 lakh petrol car on BH series (8% on price without GST)', ind(1000000), ind(E5['r']), ind(50000), '–', ind(E5['tot'])],
])}
<p>A few things stand out. The ₹12 lakh compact SUV pays {ind(E2['r'])} in road tax – {E2['r'] / E1['r']:.1f} times the hatchback’s amount for {1200000 / 650000:.1f} times the price, because it crosses into the 17% band. The big SUV’s TCS of {ind(E3['t'])} looks large, but it is money you get back. And the BH buyer pays {ind(E5['r'])} on a price of {ind(E5['base'])} without GST, compared with {ind(E5x['r'])} if the same 8% were charged on the full ex-showroom price.</p>

<h2 id="save">Where people overpay</h2>
<p>Most of the price is fixed. Some of it is not.</p>
<ul>
<li><b>Accessories bundled into the price.</b> They can push you into a higher road-tax band or over the ₹10 lakh TCS limit. Ask for a quote with accessories on a separate bill, or buy them later.</li>
<li><b>Dealer insurance.</b> The third-party premium is the same everywhere, but own-damage and add-ons are not. Compare at least two quotes.</li>
<li><b>“Handling” or “logistics” charges.</b> Ask what they are for. If the dealer can’t explain a line, ask for it to be removed.</li>
<li><b>Extended warranty and AMC packs.</b> Useful for some people, but they are optional.</li>
</ul>
<p>One honest bit of advice: get the on-road quote in writing, line by line, from two dealers before paying the booking amount. The gap is usually in insurance and extras, not in tax.</p>

<h2 id="what-if">What changes if…</h2>
<h3>…I register the car in my company’s name?</h3>
<p>Some states charge a higher road tax rate for cars owned by companies or firms. The GST and TCS rules stay the same. Enter the company rate your RTO gives you.</p>
<h3>…I buy in one state and register in another?</h3>
<p>Road tax is paid where the car is registered, not where you buy it. A car bought in a cheaper state but registered at home pays your home state’s rate. If you later move to another state with a normal number, you re-register there and can apply for a refund of part of the old state’s tax under that state’s rules.</p>
<h3>…I pick the diesel or CNG version?</h3>
<p>The GST slab can change, because a diesel car under 1,500 cc and up to 4 m stays at 18%, while a petrol car with a 1,500 cc engine of the same length goes to 40%. Some states also add an extra rate for diesel. Fuel type matters more than people expect.</p>
<h3>…the car is electric?</h3>
<p>GST is 5%, the third-party premium is lower, and many states waive or cut road tax. Karnataka’s 2026 bill, for example, proposes 5%, 8% and 10% on electric cars by price band, once notified. Check your state’s current EV policy.</p>
'''

FAQ = [
    ('What is included in the on-road price of a car in India?', 'Ex-showroom price (which already includes GST), road tax and registration charged by your state RTO, the first insurance premium, FASTag and small dealer charges, plus 1% TCS if the car costs more than ₹10 lakh.'),
    ('How much is the on-road price of an ₹8.5 lakh car?', f'With 10% road tax, ₹35,000 insurance and ₹10,000 extras, about {ind(D["tot"])}. With 14% road tax (Karnataka band for ₹5–10 lakh) the road tax alone would be {ind(850000 * 0.14)}.'),
    ('What is the GST on cars in 2026?', 'Since 22 September 2025: 18% for small cars (petrol under 1,200 cc or diesel under 1,500 cc, length up to 4 m), a flat 40% for other cars with no compensation cess, and 5% for electric cars. GST is already inside the ex-showroom price.'),
    ('Is TCS charged on a car below ₹10 lakh?', f'No. TCS of 1% applies only when the sale price is more than ₹10 lakh. At exactly ₹10,00,000 there is none; at ₹10,01,000 it is {ind(B2["t"])}, on the full price.'),
    ('Can I get the 1% TCS on my car back?', 'Yes. It is deposited against your PAN, shows in Form 26AS / AIS, and you claim it in your income tax return for that tax year. It reduces your tax or is refunded.'),
    ('Is road tax calculated on the ex-showroom price?', 'In most states the RTO uses the vehicle’s cost, which is usually the ex-showroom invoice price. For BH-series registration the law says the invoice price excluding GST.'),
    ('How much is third-party insurance for a new car?', 'The base premium for a new private car’s 3-year third-party cover is ₹6,521 up to 1,000 cc, ₹10,640 for 1,000–1,500 cc and ₹24,596 above 1,500 cc, plus GST. These rates have applied since 1 June 2022.'),
    ('Which state has the lowest road tax for cars?', 'It depends on the price band and fuel, and states change rates often. Compare the rate printed by your state transport department or VAHAN rather than lists on websites. Road tax is paid where the car is registered.'),
    ('What is the BH series road tax?', '8% of the invoice price without GST below ₹10 lakh, 10% from ₹10–20 lakh, 12% above ₹20 lakh; diesel 2% more, electric 2% less. It is paid in two-year blocks.'),
    ('Can I refuse accessories and dealer insurance?', 'Yes. Both are optional. Third-party cover is compulsory, but you can buy it, with own-damage cover, from any insurer and show the policy at delivery.'),
]

art += '<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://pib.gov.in/PressReleasePage.aspx?PRID=2163763" rel="nofollow">PIB, Ministry of Heavy Industries – GST on small and large cars</a>; <a href="https://pib.gov.in/PressReleasePage.aspx?PRID=2165916" rel="nofollow">PIB, Ministry of Road Transport &amp; Highways – new rates from 22 Sept 2025</a>; <a href="https://gstcouncil.gov.in/gst-rate-all-electric-vehicles-reduced-12-5-and-charger-or-charging-stations-evs-18-5" rel="nofollow">GST Council – 5% GST on electric vehicles</a>; <a href="https://www.incometaxindia.gov.in/w/section-394-6" rel="nofollow">Income Tax Department – section 394, Income-tax Act 2025</a>; <a href="https://www.incometaxindia.gov.in/w/income-tax-act-2025-comes-into-force-from-1st-april-2026" rel="nofollow">Income Tax Department – Act in force from 1 April 2026</a>; <a href="https://www.incometaxindia.gov.in/w/tax-collection-at-source-tcs-" rel="nofollow">Income Tax Department – TCS</a>; <a href="https://static.pib.gov.in/WriteReadData/specificdocs/documents/2023/jun/doc2023620214501.pdf" rel="nofollow">MoRTH – third-party base premium tables (G.S.R. 441(E), carrying the 2022 rates)</a>; <a href="https://policyholder.gov.in/web/guest/rules" rel="nofollow">IRDAI policyholder portal – Third Party Insurance Base Premium and Liability Rules, 2022</a>; <a href="https://prsindia.org/files/bills_acts/bills_states/karnataka/2026/Bill12of2026KA.pdf" rel="nofollow">Karnataka Motor Vehicles Taxation (Amendment) Bill, 2026 – Part A5</a>; <a href="https://prsindia.org/files/bills_acts/bills_states/maharashtra/2025/Bill24of2025MH.pdf" rel="nofollow">Maharashtra Motor Vehicles Tax (Amendment) Bill, 2025</a>; <a href="https://transport.py.gov.in/sites/default/files/BH%20series%20notification.pdf" rel="nofollow">G.S.R. 594(E) – BH series, Rule 51B</a>. Examples calculated with this page’s formula. Estimates only; your dealer’s and RTO’s receipts are final.</p>'''

TITLE = 'Car On-Road Price Calculator India 2026 – Road Tax, GST, TCS'
DESC = 'Work out a car’s on-road price: ex-showroom + state road tax + insurance + 1% TCS above ₹10 lakh. GST 18%/40% from Sept 2025, third-party premiums.'

out = build(P, TITLE, DESC, art, FAQ, form=form)
_h = open(out, encoding='utf-8').read()
_i = _h.index('function calc(){'); _j = _h.index('\nconst run=', _i)
_h = _h[:_i] + calc + _h[_j:]
open(out, 'w', encoding='utf-8').write(_h)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'PIB, GST Council, Income Tax Department, MoRTH/IRDAI, state Acts')],
        [('breakup', 'What goes into the price'), ('gst', 'GST on cars'), ('road-tax', 'Road tax by state'), ('bh', 'BH series'),
         ('insurance', 'Insurance'), ('tcs', 'TCS above ₹10 lakh'), ('examples', 'Worked examples'), ('save', 'Where people overpay'),
         ('what-if', 'What changes if…'), ('faq', 'FAQ')], views=('#ex-table', 'en'))
print(out)
print('default', D)
print('E2', E2, 'E5', E5)
