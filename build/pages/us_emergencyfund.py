"""US emergency fund calculator (2026-12-07). Formula = page's own calc (target = monthly essentials x months;
months to goal = ceil((target - saved) / monthly saving)). Calc fixed: target already reached with $0 monthly saving
showed '—', empty inputs gave $0 target; added 'savings cover now' row. Official figures checked 7 Dec 2026."""
import sys, json, math; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/us/emergency-fund-calculator.html'
CHK = 'December 7, 2026'

calc = '''function calc(){const e=num('e'),mo=num('mo'),h=num('h'),s=num('s');
 if(e<=0||mo<=0)return big('Emergency fund target','—','Enter your monthly essentials and the months of cover you want');
 const g=e*mo,left=Math.max(0,g-h),m=left?(s>0?Math.ceil(left/s):Infinity):0,mm=(+mo.toFixed(1)).toLocaleString('en-US');
 return big('Emergency fund target',usd(g,0),left?(isFinite(m)?'Reached in '+m+' month'+(m===1?'':'s'):'Add a monthly saving amount to see when'):'You already have it')+kv([['Target ('+mm+' months × '+usd(e,0)+')',usd(g,0)],['Saved so far',usd(h,0)],['Still needed',usd(left,0)],['Months to reach it',left?(isFinite(m)?String(m):'—'):'0','t'],['Your savings cover now',(h/e).toLocaleString('en-US',{maximumFractionDigits:1})+' months of essentials']])}'''


def d(x): return f"${x:,.0f}"
def months(e, mo, h, s):
    g = e * mo; left = max(0, g - h)
    return g, left, (math.ceil(left / s) if left else 0)

# examples table: monthly essentials at common amounts
AMTS = [2000, 2500, 3200, 4000, 5000, 6000]
T = [[d(e), d(e * 3), d(e * 6), d(e * 9), d(e * 12)] for e in AMTS]

EX = [('Single renter, starting from zero', 2000, 3, 0, 250),
      ('Default numbers on this page', 3200, 6, 4000, 400),
      ('Family of four, one paycheck', 5000, 6, 8000, 750),
      ('Freelancer with uneven income', 4000, 9, 12000, 1000)]
EXR = []
for lab, e, mo, h, s in EX:
    g, left, m = months(e, mo, h, s)
    EXR.append([lab, d(e), str(mo), d(h), d(s), d(g), d(left), str(m)])
print(EXR)

# BLS CE 2025 (released Oct 29, 2026)
CE_TOTAL = 81905; CE_H = 27790; CE_F = 10633; CE_T = 13492; CE_HC = 6470
mon = lambda x: round(x / 12)
ess = mon(CE_H) + mon(CE_F) + mon(CE_T) + mon(CE_HC)
print('BLS monthly', mon(CE_TOTAL), mon(CE_H), mon(CE_F), mon(CE_T), mon(CE_HC), ess, ess * 3, ess * 6)
# interest at FDIC national savings rate 0.39% (Nov 2026) on $19,200
i1 = 19200 * 0.0039; i10 = 19200 * 0.039
print(i1, i10)

FAQ = [
 ("How much should be in an emergency fund?",
  "Most guidance lands on <b>3 to 6 months of essential expenses</b>. At $3,200 a month that is $9,600 to $19,200. Pick the low end if you have a steady job, two incomes and no dependents; go higher if you are self-employed, the only earner or work in a field with frequent layoffs."),
 ("Is $10,000 enough for an emergency fund?",
  "It depends on your bills, not on the round number. $10,000 is a little over 3 months if your essentials are $3,000 a month, but only 2 months at $5,000. Divide $10,000 by your monthly essentials to see how many months it buys."),
 ("Should I count my full paycheck or only my bills?",
  "Only the bills you cannot skip: rent or mortgage, utilities, groceries, insurance, transportation to work, child care, medicine and minimum debt payments. Streaming, eating out and retirement contributions can pause in a crisis, so leave them out. That keeps the target lower and easier to reach."),
 ("How long do unemployment benefits last?",
  "The U.S. Department of Labor says benefits can be paid for a maximum of <b>26 weeks in most states</b>, about six months. Some states pay fewer weeks. Benefits replace only part of your earnings, are capped at a state maximum and are subject to federal income tax."),
 ("Is my emergency fund safe in a bank?",
  "Deposits at an FDIC-insured bank are covered up to <b>$250,000</b> per depositor, per bank, for each account ownership category. Credit union accounts get the same $250,000 standard coverage from the NCUA. Coverage is automatic; you do not have to sign up for it."),
 ("Should my emergency fund be in a savings account or invested?",
  "Keep it in deposits you can reach in a day or two: a savings or money market deposit account at an insured bank or credit union. Stocks, mutual funds, Treasury securities and crypto are not FDIC-insured, and stocks can drop in exactly the month you lose your job."),
 ("What interest does a savings account pay right now?",
  "The FDIC's national average rate for savings accounts was <b>0.39%</b> for November 2026. Many online banks pay several times that, so it is worth comparing. On $19,200, the national average earns about $75 a year."),
 ("Should I pay off debt or build an emergency fund first?",
  "Most people do both in stages: first a small cushion of one month of essentials so a car repair does not go on a credit card, then extra payments on high-interest debt, then the rest of the fund. Paying a card at a high interest rate while holding cash at under 1% costs money, but having zero cash usually means new card debt the next time something breaks."),
 ("Does a 401(k) count as an emergency fund?",
  "Not really. Early withdrawals are usually taxed and can carry an extra penalty, and the balance moves with the market. Treat it as a last resort, not part of the 3 to 6 months."),
]

art = '''<h2 id="examples-h">What 3, 6, 9 and 12 months look like</h2>
<p>Find the row closest to your monthly essentials. The columns are simply that amount multiplied by the months of cover, which is exactly what the calculator does first.</p>
<div id="examples">''' + table(['Monthly essentials', '3 months', '6 months', '9 months', '12 months'], T) + '''</div>
<p class="note">Computed with this calculator's formula: monthly essentials × months of cover.</p>

<h2 id="worked">Four worked examples</h2>
''' + table(['Situation', 'Essentials / month', 'Months', 'Saved', 'Saving / month', 'Target', 'Still needed', 'Months to goal'], EXR) + '''
<p><b>The single renter.</b> Rent, utilities, a phone plan, groceries and a bus pass come to $2,000. With a stable job and no kids, three months is a fair first goal: <b>$6,000</b>. Saving $250 from each month gets there in 24 months. Two years sounds slow, but after the first eight months there is already a $2,000 cushion, which is enough for many smaller surprises.</p>
<p><b>The default numbers.</b> $3,200 a month for six months is <b>$19,200</b>. With $4,000 already saved, $15,200 is left, and $400 a month closes the gap in 38 months. Raise the monthly amount to $600 and it drops to 26 months. Try it in the calculator: the "Months to reach it" line changes as you type.</p>
<p><b>The family on one paycheck.</b> When one person earns all the money, a job loss stops all of it. $5,000 × 6 = <b>$30,000</b>. Starting from $8,000 and putting away $750 a month, the remaining $22,000 takes 30 months (29.3, rounded up, because a goal is not reached until the last deposit).</p>
<p><b>The freelancer.</b> Income that swings from month to month needs a deeper buffer. Nine months at $4,000 is <b>$36,000</b>. With $12,000 in the bank and $1,000 a month going in, it takes 24 months. Many freelancers keep the fund and the tax set-aside in separate accounts so one does not quietly eat the other.</p>

<h2 id="average">How US households actually spend</h2>
<p>If you have no idea what your essentials are, national data gives a starting point. The Bureau of Labor Statistics Consumer Expenditure Survey, released October 29, 2026, found that the average household ("consumer unit") spent <b>$81,905</b> in 2025, up 4.3% from 2024.</p>
''' + table(['Category (2025)', 'Per year', 'Per month', 'Share of spending'], [
    ['Housing', d(CE_H), d(mon(CE_H)), '33.9%'],
    ['Transportation', d(CE_T), d(mon(CE_T)), '16.5%'],
    ['Food', d(CE_F), d(mon(CE_F)), '13.0%'],
    ['Healthcare', d(CE_HC), d(mon(CE_HC)), '7.9%'],
    ['All spending', d(CE_TOTAL), d(mon(CE_TOTAL)), '100%']]) + f'''
<p>Housing, transportation, food and healthcare together come to about <b>{d(ess)}</b> a month. That would put a three-month fund near {d(ess * 3)} and a six-month fund near {d(ess * 6)}. Treat it as a rough check only: averages mix renters and owners, big cities and small towns. Your own bank statements from the last three months are a far better guide.</p>
<p class="note">Monthly figures are the BLS yearly averages divided by 12 and rounded.</p>

<h2 id="where">Where to keep the money</h2>
<p>An emergency fund has one job: be there, in full, on a bad day. That rules out anything that can lose value or takes a week to sell. In practice that means a deposit account.</p>
<ul><li><b>Savings or money market deposit account at an FDIC-insured bank.</b> Insurance covers $250,000 per depositor, per bank, for each ownership category. Your checking, savings and CDs in your own name at one bank are added together against that limit.</li>
<li><b>Share account at a federally insured credit union.</b> The NCUA's Share Insurance Fund covers individual accounts up to $250,000.</li>
<li><b>Joint accounts</b> are insured separately from single accounts, at $250,000 per co-owner. A couple with a joint savings account is covered up to $500,000 at that bank.</li></ul>
<p>Not covered by the FDIC: stocks, bonds, mutual funds (including money market mutual funds), Treasury bills and notes, and crypto. Some of those are fine places for long-term money. They are a poor home for rent money you might need next month.</p>
<p>One practical tip: open the savings account at a different bank from your checking. A transfer takes a day or two, which is fast enough for a real emergency and slow enough to stop impulse spending.</p>

<h3>Does the interest rate matter?</h3>
<p>Less than people think, but it is not nothing. The FDIC national average for savings accounts was <b>0.39%</b> in November 2026. On $19,200 that is about ${i1:,.0f} a year. An account paying ten times that, 3.9%, would earn about ${i10:,.0f}. Getting the fund built matters far more than the rate, but once it is built, moving it out of a near-zero account is an easy win.</p>

<h2 id="jobloss">If you lose your job: how unemployment benefits fit in</h2>
<p>Unemployment insurance is run by each state under federal rules. The Department of Labor says benefits can be paid for a maximum of <b>26 weeks</b> in most states, are based on a percentage of your earnings over a recent 52-week period, and are capped at a state maximum. Some states have a one-week waiting period, and payments usually start two to three weeks after you file. Benefits count as taxable income on your federal return.</p>
<p>Two lessons follow. First, file right away: the weeks before the first check are paid from your fund. Second, the fund does not have to replace all your spending. Say benefits cover $1,600 of $3,200 in monthly essentials. Then a $19,200 fund only has to fill a $1,600 gap, and it lasts 12 months instead of 6. Your state's unemployment agency has an estimator; plug its number into the gap.</p>
<p>Benefits only apply if you lost work through no fault of your own and meet your state's work and wage rules. If you quit, freelance or run a business, plan as if there is no check at all. That is the main reason freelancers aim for 6 to 12 months.</p>

<h2 id="how">How the calculator works</h2>
<p>Three steps, all simple arithmetic:</p>
<ol><li><b>Target</b> = essential monthly expenses × months of cover.</li>
<li><b>Still needed</b> = target − what you have saved. If you already have more than the target, this is $0.</li>
<li><b>Months to reach it</b> = still needed ÷ what you can save each month, rounded up to a whole month.</li></ol>
<p>The calculator also shows how many months your current savings already cover (saved ÷ monthly essentials). It ignores interest, which at today's average savings rate changes the result by less than a month in most cases.</p>

<h2 id="changes">What changes the right number of months</h2>
<p>Going from 3 to 6 months doubles the target, so it helps to know which side you are on.</p>
<ul><li><b>Toward 3 months:</b> two incomes in the household, a stable government or union job, good disability coverage, no dependents, a low-deductible health plan.</li>
<li><b>Toward 6 months or more:</b> one income supports the family, commission or gig income, a high-deductible health plan, an older car or house that needs repairs, a job in an industry with seasonal or frequent layoffs.</li></ul>
<p>Our honest view: if 6 months feels impossible, set the first goal at one month and celebrate it. Even a $3,000 cushion means a broken car or a surprise bill no longer has to go on a credit card.</p>

<h3>Common mistakes</h3>
<p>Counting retirement accounts as the emergency fund is the big one, since early withdrawals are usually taxed and penalized. Another is keeping the fund in the same checking account you spend from, where it slowly disappears. And after you use part of it, set the automatic transfer back up the same week; a fund that is never refilled is only good for one emergency.</p>

<h2 id="faq" style="margin-top:22px">Questions people ask</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sources (checked {CHK}): <a href="https://www.fdic.gov/resources/deposit-insurance/understanding-deposit-insurance" rel="nofollow">FDIC – Understanding deposit insurance</a>; <a href="https://www.fdic.gov/resources/deposit-insurance/brochures/deposits-at-a-glance" rel="nofollow">FDIC – Deposit insurance at a glance</a>; <a href="https://ncua.gov/consumers/share-insurance-coverage" rel="nofollow">NCUA – Share insurance coverage</a>; <a href="https://fred.stlouisfed.org/series/SNDR" rel="nofollow">FDIC national rate for savings, November 2026 (via Federal Reserve Bank of St. Louis, FRED)</a>; <a href="https://www.bls.gov/news.release/cesan.nr0.htm" rel="nofollow">BLS – Consumer Expenditures 2025</a>; <a href="https://oui.doleta.gov/unemploy/uifactsheet.asp" rel="nofollow">U.S. Department of Labor – State unemployment insurance benefits</a>. Examples computed with this calculator's formula. General information, not financial advice.</p>'''

TITLE = 'Emergency Fund Calculator 2026 – How Much to Save (3–6 Months)'
DESC = 'Work out a 3- to 6-month emergency fund from your essential bills, how long it takes to build, where to keep it (FDIC $250,000) and how 26 weeks of jobless benefits fit in.'
SUM = '<b>Quick answer:</b> aim for <b>3 to 6 months of essential expenses</b>. At $3,200 a month that is $9,600 to <b>$19,200</b>. Keep it in an FDIC- or NCUA-insured account (covered up to $250,000 per depositor, per bank, per ownership category). Unemployment benefits last up to 26 weeks in most states and replace only part of your pay.'

sp = '/home/claude/honglifecalc/build/summaries.json'
sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
out = build(P, TITLE, DESC, art, FAQ, calc=calc)
add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'FDIC, NCUA, BLS, U.S. Department of Labor')],
        [('form', 'Calculator'), ('examples-h', '3 to 12 months by budget'), ('worked', 'Worked examples'), ('average', 'Average US spending'),
         ('where', 'Where to keep it'), ('jobloss', 'Unemployment benefits'), ('how', 'How it works'), ('changes', 'How many months?'), ('faq', 'FAQ')],
        'On this page', ('#examples', 'en'))
print(out)
