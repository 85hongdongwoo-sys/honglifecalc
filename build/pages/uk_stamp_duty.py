"""/uk/stamp-duty-calculator.html (2026-12-18) - UK English, Stamp Duty Land Tax (England & Northern Ireland).

Calculator (original, shared /uk/uk.js calcSDLT, used only by this page via body data-page="sdlt"):
  standard bands 0/2/5/10/12 %, FTB 0 % to 300k and 5 % to 500k (no relief above 500k), +5 % of whole price
  for additional dwellings. Bands correct. Bugs/gaps fixed here (page-local, uk.js untouched):
  - the 5 % higher-rates surcharge was charged below GBP 40,000 (higher rates only apply at GBP 40,000 or more);
  - no option for the 2 % non-UK resident surcharge (applies on top of every rate, first-time buyer rates included).
  Fix: body data-page renamed to "sdlt-x" so uk.js skips calcSDLT; an inline script on this page does the maths
  (same input ids price + radio "buyer", new radio "nr"). Band-by-band breakdown added. No other page uses calcSDLT,
  so no patch script.

Checked 18 December 2026 on gov.uk / HMRC:
- gov.uk/stamp-duty-land-tax/residential-property-rates: 0 % to 125k, 2 % to 250k, 5 % to 925k, 10 % to 1.5m, 12 % above;
  example 295k -> 4,750; FTB 0 % to 300k, 5 % 300,001-500,000, none above 500k, example 500k -> 10,000;
  +5 % for more than one property; no extra 5 % if old main home sold (36 months rule); non-resident 183 days / 2 %.
- Budget 2026 OOTLAR Annex A (28 Oct 2026, updated 5 Nov 2026): rates from 1 April 2025 unchanged; additional 5/7/10/15/17 %;
  non-resident +2 points incl. FTB rates; 17 % corporate rate over 500k since 31 Oct 2024; non-residential 0/2/5 %
  (150k/250k). Budget 2026 OOTLAR: no residential rate change; SDLT on assured-tenancy rent removed from 1 May 2026;
  High Value Council Tax Surcharge on homes worth GBP 2m+ from April 2028; Securities Transfer Tax replaces stamp duty on
  shares late 2027.
- gov.uk/guidance/stamp-duty-land-tax-buying-an-additional-residential-property: GBP 40,000 test, property worldwide,
  spouses/civil partners, joint buyers, refund if old main home sold within 3 years, claim within 12 months,
  spouse transfers exempt, companies pay higher rates.
- gov.uk/guidance/rates-of-stamp-duty-land-tax-for-non-uk-residents: 183 days in 12 months, whole UK, any joint buyer
  non-resident -> all; married couple one resident -> both resident; refund 183 days in a 365-day period, amend
  within 2 years. HMRC SDLTM09870: 2 % on each band, FTB rates included.
- gov.uk/stamp-duty-land-tax: thresholds 125k / 300k FTB / 150k non-res; file and pay within 14 days of completion;
  solicitor usually files; penalties and interest if late.
- gov.uk/stamp-duty-land-tax/reliefs-and-exemptions: no return for will, divorce, no payment, freehold < 40k;
  multiple dwellings relief no longer available. gov.uk/guidance/stamp-duty-land-tax-relief-for-land-or-property-transactions:
  FTB = you and everyone buying with you, main residence, price <= 500k; MDR abolished from 1 June 2024.
  SDLTM29811: never owned a dwelling anywhere in the world; no FTB relief on higher-rates transactions.
- gov.uk/stamp-duty-land-tax/shared-ownership-property: market value election, 50 % of 280k -> 4,000; 80 % staircasing.
- revenue.scot: LBTT 0 % to 145k, 2 % to 250k, 5 % to 325k, 10 % to 750k, 12 % above; FTB nil band 175k (saves up to 600);
  ADS 8 % from 5 Dec 2024.
- gov.wales (WRA): LTT main 0 % to 225k, 6 % to 400k, 7.5 % to 750k, 10 % to 1.5m, 12 %; higher 5-17 % from 11 Dec 2024.
Left out (not verified on an official page today): exact late-filing penalty amounts, rounding rule, mortgage lenders'
policies on borrowing the tax, average house prices, inherited-share rules, Northern Ireland-specific detail.
"""
import sys, re
sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top

P = '/uk/stamp-duty-calculator.html'
CHK = '18 December 2026'
INF = float('inf')
STD = [(125000, 0), (250000, .02), (925000, .05), (1500000, .10), (INF, .12)]
FTB = [(300000, 0), (500000, .05)]


def bands(p, B):
    t, lo = 0, 0
    for hi, r in B:
        if p > lo:
            t += (min(p, hi) - lo) * r
        lo = hi
    return t


def sdlt(p, t='std', nr=False):
    ftb = t == 'ftb' and p <= 500000
    base = bands(p, FTB if ftb else STD)
    add = p * .05 if t == 'add' and p >= 40000 else 0
    ns = p * .02 if nr else 0
    return dict(base=base, add=add, ns=ns, tot=base + add + ns, ftb=ftb)


def g(x):
    return '£' + f'{Decimal(repr(x)).quantize(Decimal("1"), ROUND_HALF_UP):,}'


def T(p, t='std', nr=False): return g(sdlt(p, t, nr)['tot'])


def eff(p, t='std', nr=False):
    return f"{sdlt(p, t, nr)['tot'] / p * 100:.2f}%"


form = '''<form class="card" id="form" onsubmit="return false"><h2>Your numbers</h2><label class="f"><span>Property price</span><div class="money"><input id="price" inputmode="decimal" value="350,000"></div></label><label class="f"><span>Buyer type</span><div class="seg"><label><input type="radio" name="buyer" value="std" checked>Moving home</label><label><input type="radio" name="buyer" value="ftb">First-time buyer</label><label><input type="radio" name="buyer" value="add">Additional / buy-to-let</label></div></label><label class="f"><span>Are you a UK resident?</span><div class="seg"><label><input type="radio" name="nr" value="0" checked>Yes, UK resident</label><label><input type="radio" name="nr" value="1">No (adds 2%)</label></div><small>Non-UK resident = in the UK for fewer than 183 days in the 12 months before you buy.</small></label></form>'''

JS = r'''<script>(function(){'use strict';
const $=id=>document.getElementById(id);
const num=id=>{const e=$(id);if(!e)return 0;const v=parseFloat(String(e.value).replace(/[,£%\s]/g,''));return isFinite(v)&&v>0?v:0};
const val=n=>{const c=document.querySelector('input[name="'+n+'"]:checked');return c?c.value:''};
const gbp=x=>'£'+Math.round(x).toLocaleString('en-GB');
const pc=r=>(Math.round(r*1000)%10?(r*100).toFixed(1):(r*100).toFixed(0))+'%';
const kv=rows=>'<div class="kv">'+rows.map(r=>'<div class="'+(r[2]||'')+'">'+r[0]+'</div><div class="'+(r[2]||'')+'">'+r[1]+'</div>').join('')+'</div>';
const big=(l,v,s)=>'<div class="big"><span>'+l+'</span><b>'+v+'</b>'+(s?'<em>'+s+'</em>':'')+'</div>';
const STD=[[125000,0],[250000,.02],[925000,.05],[1500000,.10],[Infinity,.12]],FTB=[[300000,0],[500000,.05]];
function run(p,B){let t=0,lo=0;const rows=[];for(const [hi,r] of B){if(p>lo){const x=(Math.min(p,hi)-lo)*r;t+=x;rows.push([(lo===0?'Up to '+gbp(hi):hi===Infinity?'Over '+gbp(lo):gbp(lo+1)+' – '+gbp(hi))+' at '+pc(r),gbp(x)])}lo=hi}return {t,rows}}
function calc(){const p=num('price'),t=val('buyer')||'std',nr=val('nr')==='1',ftb=t==='ftb'&&p<=500000,b=run(p,ftb?FTB:STD);
 const add=t==='add'&&p>=40000?p*.05:0,ns=nr?p*.02:0,tot=b.t+add+ns;
 let rows=b.rows.slice();rows.push([ftb?'First-time buyer rates':'Standard rates',gbp(b.t),'t']);
 if(t==='add')rows.push(['Higher rates for additional dwellings (+5%)',p>=40000?gbp(add):'£0 – under £40,000']);
 if(nr)rows.push(['Non-UK resident surcharge (+2%)',gbp(ns)]);
 rows.push(['Total SDLT',gbp(tot),'t']);
 if(t==='ftb'&&!ftb)rows.push(['First-time buyer relief','Not available above £500,000','neg']);
 if(t==='ftb'&&ftb){const s=run(p,STD).t;rows.push(['Saving from first-time buyer relief',gbp(s-b.t)])}
 if(t==='add'&&p>=40000)rows.push(['If it were your only home',gbp(b.t+ns)]);
 let h=big('Stamp Duty to pay',gbp(tot),p?'Effective rate '+(tot/p*100).toFixed(2)+'% of '+gbp(p):'')+kv(rows);
 h+='<p class="note">Residential rates from 1 April 2025, England and Northern Ireland. The return and payment are due within 14 days of completion. Scotland (LBTT) and Wales (LTT) have their own taxes.</p>';
 $('out').innerHTML=h}
const f=$('form');const go=()=>{try{calc()}catch(e){console.error(e)}};f.addEventListener('input',go);f.addEventListener('change',go);go();
})();</script>'''

# ---- tables
PR = [250000, 300000, 350000, 400000, 450000, 500000, 600000]
T_EX = table(['House price', 'Moving home', 'First-time buyer', 'Second home / buy-to-let'],
             [[g(p), T(p), T(p, 'ftb') if p <= 500000 else T(p) + ' (no relief)', T(p, 'add')] for p in PR])
T_STD = table(['Price band', 'Standard rate', 'Second home rate', 'Tax on the full band (standard)'],
              [['Up to £125,000', '0%', '5%', '£0'], ['£125,001 – £250,000', '2%', '7%', '£2,500'],
               ['£250,001 – £925,000', '5%', '10%', '£33,750'], ['£925,001 – £1.5 million', '10%', '15%', '£57,500'],
               ['Over £1.5 million', '12%', '17%', '–']])
T_FTB = table(['Price', 'First-time buyer', 'Moving home', 'Relief worth'],
              [[g(p), T(p, 'ftb') if p <= 500000 else T(p), T(p), g(sdlt(p)['tot'] - sdlt(p, 'ftb')['tot'])]
               for p in [250000, 300000, 400000, 500000, 500001, 525000]])
T_NR = table(['Price', 'UK resident', 'Non-UK resident', 'Non-UK resident, second home'],
             [[g(p), T(p), T(p, nr=True), T(p, 'add', True)] for p in [300000, 500000, 1000000]])
T_HI = table(['Price', 'Standard', 'Effective rate', 'Second home', 'Effective rate'],
             [[g(p), T(p), eff(p), T(p, 'add'), eff(p, 'add')] for p in [750000, 925000, 1000000, 1500000, 2000000]])

ART = f'''<h2 id="rates">How much stamp duty will I pay in 2026?</h2>
<p>On a <b>£350,000</b> house in England you pay {T(350000)} if you are moving home, {T(350000, 'ftb')} as a first-time buyer and {T(350000, 'add')} if it is a second home or buy-to-let. Stamp Duty Land Tax (SDLT) is the tax a buyer pays to HMRC when they buy land or property in England or Northern Ireland. The seller pays nothing.</p>
<p>The rates below have applied since 1 April 2025, when the temporary higher thresholds ended. The Budget on 28 October 2026 left them as they are, so they are still the rates for every purchase completing in December 2026 and into 2027.</p>
{T_STD}
<p class="note">Second home rate = standard rate plus 5 percentage points (the higher rates for additional dwellings), as listed by HM Treasury for purchases from 1 April 2025.</p>

<h2 id="how">How is stamp duty calculated?</h2>
<p>Take a £295,000 house bought by someone moving home. HMRC's own example gives <b>£4,750</b>: nothing on the first £125,000, 2% on the next £125,000 (£2,500) and 5% on the last £45,000 (£2,250).</p>
<p>That is the whole trick. Stamp duty works in slices, like income tax. Each rate only hits the part of the price that sits inside its band, so crossing a threshold never makes the whole price more expensive. Going from £250,000 to £250,001 adds 5p, not thousands. In short: SDLT = the sum of (the slice of the price in each band × that band's rate).</p>
<p>The price that counts is what HMRC calls the consideration. Usually that is simply the agreed price. It can also include other things you give for the property, such as taking over the seller's debt or mortgage, or doing work for them.</p>

<h2 id="examples">Stamp duty on a £300k, £400k or £500k house</h2>
<p>These are the prices people ask about most. All figures come from the calculator above.</p>
<div id="ex-table">{T_EX}</div>
<p>A few things stand out. Up to £300,000 a first-time buyer pays nothing at all. At £400,000 the gap between a first home and a second home is {g(sdlt(400000, 'add')['tot'] - sdlt(400000, 'ftb')['tot'])}. And at £600,000 first-time buyer relief has gone, so a first-time buyer pays the same {T(600000)} as anyone moving home.</p>
<h3>Four buyers, worked through</h3>
<p><b>Moving home, £425,000.</b> 0% on £125,000, 2% on £125,000 (£2,500), 5% on £175,000 (£8,750). Total {T(425000)}, which is {eff(425000)} of the price.</p>
<p><b>First-time buyers, £450,000.</b> 0% on the first £300,000, 5% on the remaining £150,000. Total {T(450000, 'ftb')}. Without the relief it would be {T(450000)}.</p>
<p><b>Buy-to-let flat, £200,000.</b> Standard rates give {T(200000)}. The extra 5% on the whole price adds £10,000, so the landlord pays {T(200000, 'add')}.</p>
<p><b>Moving home from abroad, £500,000.</b> A buyer who spent most of the past year outside the UK pays the standard {T(500000)} plus 2% of £500,000 (£10,000): {T(500000, nr=True)}.</p>

<h2 id="ftb">Stamp duty for first-time buyers</h2>
<p>First-time buyers pay nothing on the first <b>£300,000</b> and 5% on the part between £300,001 and £500,000. The most a first-time buyer can pay with the relief is £10,000, on a home of exactly £500,000.</p>
<p>Above £500,000 the relief disappears completely. It does not shrink bit by bit. A first-time buyer at £500,001 pays the standard rates on the whole price, about £15,000. That is a £5,000 jump for £1 more. If you are near that line, it is worth negotiating hard to stay at or under £500,000.</p>
{T_FTB}
<p>Who counts as a first-time buyer? You, and everyone buying with you, must never have owned a home before, anywhere in the world. You must also plan to live in it as your main home. So if you buy with a partner who once owned a flat, even abroad, neither of you gets the relief. Buying a share through shared ownership can still qualify if the full market value is £500,000 or less. The relief cannot be used on a purchase that falls under the higher rates.</p>

<h2 id="second-home">Stamp duty on a second home or buy-to-let</h2>
<p>If you will own more than one home after the purchase, you usually pay the higher rates: the standard rates plus <b>5%</b> of the whole price. The surcharge rose from 3% to 5% on 31 October 2024. On a £300,000 buy-to-let that means {T(300000, 'add')} instead of {T(300000)}.</p>
<p>The test is wider than people expect:</p>
<ul>
<li>Homes anywhere in the world count, not just in the UK. A flat you own in Spain makes a London purchase a second home.</li>
<li>Married couples and civil partners are treated as one buyer. If either of you already owns a home, the whole purchase pays the higher rates, unless you are permanently separated.</li>
<li>When several people buy together, one of them owning another home is enough to put the whole purchase on the higher rates.</li>
<li>Property worth under £40,000 is ignored, both the one you buy and ones you already own. So is a home with a lease that someone else holds with more than 21 years left.</li>
<li>Companies pay the higher rates on any home of £40,000 or more. Above £500,000 a flat 17% on the whole price can apply instead.</li>
</ul>
<h3>Buying before you have sold</h3>
<p>This catches a lot of people moving home. If your old home has not sold by the day you complete on the new one, you own two homes that day and the higher rates apply. You can get the extra 5% back if you sell your old main home within 3 years of buying the new one. The claim must reach HMRC within 12 months of the sale or of the filing date of the new return, whichever is later. On a £450,000 move that refund is {g(sdlt(450000, 'add')['add'])}, so it is worth putting a reminder in the diary.</p>
<p>If your old home is sold by the time you complete on the new one, the surcharge never applies. My advice: if you can line up the chain so the sale completes first or on the same day, do it, rather than paying thousands up front and waiting for a refund.</p>

<h2 id="non-resident">Non-UK residents: the extra 2%</h2>
<p>Buyers who have not been in the UK for at least 183 days in the 12 months before the purchase pay another 2% on top of every other rate, first-time buyer rates included. Days anywhere in the UK count, not only in England.</p>
{T_NR}
<p>If any one joint buyer is non-resident, all of them are treated as non-resident. Married couples and civil partners are the exception: if one of you is UK resident and you are not separated, you are both treated as resident. If you spend 183 days in the UK in any continuous 365-day period, from 364 days before to 365 days after the purchase, you can claim the 2% back by amending the return within 2 years.</p>

<h2 id="pay">When stamp duty is due and how it is paid</h2>
<p>You must send an SDLT return to HMRC and pay within <b>14 days</b> of completion. Completion is the day the money moves and you get the keys, not exchange of contracts. Late returns and late payment bring penalties and interest.</p>
<p>In practice your solicitor or conveyancer files the return and pays the tax for you on completion day, then adds it to their bill. That means the money has to be with them before completion, alongside your deposit. Some buyers borrow a little more to cover it; whether that works is up to your mortgage lender and your loan-to-value, so ask them early rather than at the end.</p>
<p>You do not need to file a return, and pay nothing, when no money changes hands, when a home is left to you in a will, when it is transferred because of a divorce or the end of a civil partnership, or when you buy a freehold for less than £40,000.</p>

<h2 id="special">Shared ownership, new builds and expensive homes</h2>
<p>A new build pays the same rates as an older home. There is no separate new-build stamp duty.</p>
<p>With shared ownership you have a choice. You can pay SDLT on the full market value straight away, called a market value election, and then pay nothing more as you buy more shares. GOV.UK's example: a 50% share of a £280,000 home costs £140,000, and the tax on the full value is £4,000. Or you can pay only on what you buy now and file again once your share goes above 80%.</p>
<p>At the top end the rates get steep. On a £2 million home the effective rate is over 7%.</p>
{T_HI}
<p>Multiple dwellings relief, which let people buying several homes at once pay less, was abolished for purchases completing on or after 1 June 2024.</p>

<h2 id="scotland-wales">Scotland and Wales: different taxes</h2>
<p>Stamp duty does not apply in Scotland or Wales. Each has its own tax with its own bands, run by its own tax authority.</p>
<p><b>Scotland</b> charges Land and Buildings Transaction Tax (LBTT), collected by Revenue Scotland: 0% up to £145,000, 2% to £250,000, 5% to £325,000, 10% to £750,000 and 12% above. First-time buyers get a nil band of £175,000, which saves up to £600. The Additional Dwelling Supplement on second homes is 8% of the price since 5 December 2024.</p>
<p><b>Wales</b> charges Land Transaction Tax (LTT), collected by the Welsh Revenue Authority: 0% up to £225,000, then 6%, 7.5%, 10% and 12%. There is no first-time buyer relief, and the higher rates for additional homes run from 5% to 17%. Our <a href="ltt-calculator.html">LTT calculator</a> does the Welsh sums.</p>

<h2 id="changes">Is stamp duty changing?</h2>
<p>Not for home buyers right now. The Budget on 28 October 2026 kept the residential rates and first-time buyer relief exactly as they have been since April 2025. Nothing on GOV.UK announces a plan to scrap or abolish SDLT.</p>
<p>Two changes announced a year earlier, at Budget 2025, are still on the way. A High Value Council Tax Surcharge on homes worth £2 million or more starts in April 2028. That is a yearly charge, separate from stamp duty. And stamp duty on shares, a different tax, is due to be replaced by a Securities Transfer Tax in late 2027. Since 1 May 2026, the rent under an assured tenancy no longer counts for SDLT, so ordinary tenants do not need a return.</p>

<h2 id="what-if">What changes if…</h2>
<p><b>…I knock £10,000 off a £410,000 price?</b> Moving home, you save 5% of £10,000, so £500 of tax. A first-time buyer saves the same £500.</p>
<p><b>…I buy at £500,000 instead of £510,000 as a first-time buyer?</b> You pay {T(500000, 'ftb')} instead of {T(510000)}. That £10,000 off the price saves {g(sdlt(510000)['tot'] - sdlt(500000, 'ftb')['tot'])} in tax as well.</p>
<p><b>…my partner already owns a flat?</b> No first-time buyer relief, and if you keep the flat after buying, the higher rates apply. On £350,000 that moves the bill from {T(350000, 'ftb')} to {T(350000, 'add')}.</p>
<p><b>…I live abroad but my spouse lives in the UK?</b> You are both treated as UK resident for the purchase, so no 2% surcharge.</p>
'''

FAQ = [
    ('How much stamp duty on a £300k house?',
     f'Nothing for a first-time buyer, {T(300000)} when moving home (2% of £125,000 plus 5% of £50,000) and {T(300000, "add")} for a second home or buy-to-let.'),
    ('How much stamp duty on a £400k house?',
     f'{T(400000)} when moving home, {T(400000, "ftb")} for a first-time buyer and {T(400000, "add")} for a second home.'),
    ('How much stamp duty on a £500k house?',
     f'{T(500000)} when moving home and {T(500000, "ftb")} for a first-time buyer, the most anyone pays with the relief. A second home costs {T(500000, "add")}.'),
    ('Do first-time buyers pay stamp duty?',
     'Not on homes up to £300,000. Between £300,001 and £500,000 they pay 5% on the part above £300,000. Above £500,000 there is no relief and standard rates apply to the whole price.'),
    ('How much stamp duty on a second home?',
     'The standard rates plus 5% of the whole price: 5%, 7%, 10%, 15% and 17% across the bands. A £250,000 second home costs £15,000.'),
    ('Do you pay stamp duty when selling a house?',
     'No. Only the buyer pays SDLT. When you sell one home and buy another, you pay stamp duty on the one you buy.'),
    ('When is stamp duty due?',
     'Within 14 days of completion. Your solicitor or conveyancer usually files the SDLT return and pays HMRC on completion day.'),
    ('Is stamp duty refundable?',
     'In two common cases. If you paid the higher rates because your old main home had not sold, you can reclaim the extra 5% when you sell it within 3 years. Non-UK residents can reclaim the 2% surcharge if they spend 183 days in the UK within the allowed window.'),
    ('Do you pay stamp duty on inherited property?',
     'No, not when the home is left to you in a will. You do not need to send a return either.'),
    ('Do you pay stamp duty in Scotland?',
     'No. Scotland has Land and Buildings Transaction Tax instead, with a 0% band up to £145,000, and Wales has Land Transaction Tax with a 0% band up to £225,000.'),
    ('Is stamp duty being scrapped?',
     'No. The Budget on 28 October 2026 did not change residential SDLT, and the rates from 1 April 2025 still apply.'),
]

SRC = (f'<p class="note">Sources (checked {CHK}): '
       '<a href="https://www.gov.uk/stamp-duty-land-tax/residential-property-rates" rel="nofollow">GOV.UK – SDLT residential property rates</a>; '
       '<a href="https://www.gov.uk/stamp-duty-land-tax" rel="nofollow">GOV.UK – Stamp Duty Land Tax (14-day deadline)</a>; '
       '<a href="https://www.gov.uk/guidance/stamp-duty-land-tax-buying-an-additional-residential-property" rel="nofollow">HMRC – Higher rates of SDLT</a>; '
       '<a href="https://www.gov.uk/guidance/rates-of-stamp-duty-land-tax-for-non-uk-residents" rel="nofollow">HMRC – SDLT for non-UK residents</a>; '
       '<a href="https://www.gov.uk/guidance/stamp-duty-land-tax-relief-for-land-or-property-transactions" rel="nofollow">HMRC – SDLT reliefs (first-time buyers)</a>; '
       '<a href="https://www.gov.uk/stamp-duty-land-tax/reliefs-and-exemptions" rel="nofollow">GOV.UK – SDLT exemptions</a>; '
       '<a href="https://www.gov.uk/stamp-duty-land-tax/shared-ownership-property" rel="nofollow">GOV.UK – SDLT on shared ownership</a>; '
       '<a href="https://www.gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-ootlar/annex-a-rates-and-allowances" rel="nofollow">HM Treasury – Budget 2026 rates and allowances</a>; '
       '<a href="https://www.gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-ootlar/budget-2026-overview-of-tax-legislation-and-rates-ootlar" rel="nofollow">HM Treasury – Budget 2026 overview of tax legislation</a>; '
       '<a href="https://revenue.scot/taxes/land-buildings-transaction-tax/residential-property" rel="nofollow">Revenue Scotland – LBTT residential rates</a>; '
       '<a href="https://revenue.scot/taxes/land-buildings-transaction-tax/additional-dwelling-supplement-ads" rel="nofollow">Revenue Scotland – ADS</a>; '
       '<a href="https://www.gov.wales/land-transaction-tax-rates-and-bands" rel="nofollow">Welsh Revenue Authority – LTT rates and bands</a>. '
       'Examples calculated with the calculator on this page. An estimate, not tax advice: your solicitor and HMRC have the final word.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Stamp duty questions</h2>' + ''.join(f'<h3>{a}</h3><p>{b}</p>' for a, b in FAQ) + SRC

TITLE = 'Stamp Duty Calculator UK 2026 – SDLT for England &amp; NI'
DESC = 'Work out stamp duty in England or Northern Ireland for 2026: 0% to £125,000, first-time buyers 0% to £300,000, 5% extra on second homes, 2% for non-residents.'

if __name__ == '__main__':
    out = build(P, TITLE, DESC, ART, FAQ, form=form)
    s = open(out, encoding='utf-8').read()
    if 'data-page="sdlt-x"' not in s:
        s = s.replace('<body data-page="sdlt">', '<body data-page="sdlt-x">', 1)
        s = s.replace('<script src="uk.js"></script>', '<script src="uk.js"></script>\n' + JS, 1)
    open(out, 'w', encoding='utf-8').write(s)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'GOV.UK, HMRC, HM Treasury')],
            [('form', 'Calculator'), ('rates', 'Rates for 2026'), ('how', 'How it is calculated'), ('examples', '£300k to £600k examples'),
             ('ftb', 'First-time buyers'), ('second-home', 'Second homes'), ('non-resident', 'Non-UK residents'),
             ('pay', 'When and how to pay'), ('special', 'Shared ownership and new builds'), ('scotland-wales', 'Scotland and Wales'),
             ('changes', 'Is stamp duty changing?'), ('what-if', 'What changes if…'), ('faq', 'FAQ')],
            'On this page', ('#ex-table', 'en'))
    print(out)
