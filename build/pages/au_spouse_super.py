import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/au/spouse-super-contribution-calculator.html'
def off(c,si):
    base=max(0,3000-max(0,si-37000)); return base, .18*min(c,base)
d=lambda x:f"${x:,.0f}"
CASES=[(3000,25000),(3000,37000),(3000,38000),(3000,39500),(1000,30000),(3000,40000)]
EX=[[d(si),d(c),d(b),'<b>'+d(o)+'</b>'] for c,si in CASES for b,o in [off(c,si)]]
assert off(3000,38000)[1]==360 and off(3000,39500)[1]==90
TAB=[['Offset rate','18% of eligible contributions'],['Maximum contribution that earns the offset','$3,000'],['Maximum offset','$540'],
['Full offset if spouse income is','$37,000 or less'],['Offset reduces','$1 of the $3,000 for each $1 of spouse income above $37,000'],['No offset if spouse income is','$40,000 or more'],
['Spouse age limit','under 75 when the contribution is made'],['Spouse non-concessional cap','$120,000 (2025–26) · $130,000 (2026–27)'],
['Spouse total super balance must be below','$2 million at 30 June 2025 (for 2025–26) · general transfer balance cap $2.1 million from 1 July 2026']]
FAQ=[
("What is the maximum spouse contribution tax offset?","<b>$540</b>. That is 18% of a $3,000 after-tax contribution, when your spouse's income is $37,000 or less."),
("How much do I need to contribute to get the full $540?","$3,000 in the financial year, paid as an after-tax (non-concessional) contribution into your spouse's super fund. Paying more is allowed, but it does not raise the offset."),
("My spouse earns $38,000 – what can I get?","The $3,000 limit drops by $1,000 (38,000 − 37,000) to $2,000. 18% of $2,000 is <b>$360</b>, if you contribute at least $2,000."),
("What counts as my spouse's income?","Their assessable income plus reportable fringe benefits plus reportable employer super contributions. Salary-sacrificed super counts, so check their income statement."),
("Does my spouse have to be under a certain age?","Yes. Your spouse must be under 75 when you make the contribution. You must both be Australian residents and not living separately and apart on a permanent basis."),
("How do I claim the offset?","In your own tax return. In myTax it is under Offsets, 'Super contributions on behalf of your spouse'. You enter the amount you contributed; the ATO works out the offset."),
("Is it better than salary sacrifice?","They do different jobs. Salary sacrifice cuts your own tax on your own super. The spouse offset helps when your partner earns little and has a small super balance. Many couples use both.")]
art='''<h2 id="rules">The rules at a glance</h2>
'''+table(['Rule','Value'],TAB)+'''
<h2 id="ex">Examples</h2>
<div id="examples">'''+table(['Spouse income','You contribute','Amount that earns the offset','Tax offset'],EX)+'''</div>
<p class="note">Worked out with this calculator's formula (the ATO rule).</p>
<h2 id="how">How it works</h2>
<p><b>Example first:</b> Sam's partner earns $39,500. Sam puts $3,000 of after-tax money into the partner's super.</p>
<ol><li>Income over $37,000: 39,500 − 37,000 = $2,500.</li>
<li>Limit: 3,000 − 2,500 = <b>$500</b>.</li>
<li>Offset: 18% × $500 = <b>$90</b>. The other $2,500 still helps the partner's super, but earns no offset.</li></ol>
<p><b>As a formula:</b> offset = 18% × the smaller of (your contribution) and ($3,000 − income above $37,000).</p>
<ul><li><b>Tax offset</b>: an amount taken straight off the tax you owe. It is not a deduction from your income.</li>
<li><b>Non-concessional contribution</b>: super you pay from money that has already been taxed. A spouse contribution is one of these, and it counts towards your spouse's cap.</li>
<li><b>Total super balance</b>: everything your spouse has in super. If it is $2 million or more at 30 June 2025, no offset for 2025–26.</li></ul>
<h3>Tips and common mistakes</h3>
<ul><li><b>Pay before 30 June.</b> The contribution must reach the fund within the financial year you claim it for. Leave a few days for processing.</li>
<li><b>Do not claim a deduction for it.</b> The contribution must not be tax-deductible to you. It must go to a complying super fund or RSA.</li>
<li><b>Splitting is not the same.</b> Moving your employer contributions to your spouse (contribution splitting) does not earn this offset.</li>
<li><b>Low income?</b> If your own tax is small, check you have tax to offset. The ATO pages do not say this offset is refundable.</li></ul>
<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Sources (checked 2 December 2026): <a href="https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/mytax-instructions/2026/tax-offsets/other-tax-offsets/super-contributions-on-behalf-of-your-spouse" rel="nofollow">ATO – myTax 2026, Super contributions on behalf of your spouse</a>; <a href="https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/contributions-caps" rel="nofollow">ATO – Contributions caps</a>; <a href="https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/transfer-balance-cap" rel="nofollow">ATO – Transfer balance cap</a>; Income Tax Assessment Act 1997 s 290-230. General information only, not financial advice.</p>'''
out=build(P,'Spouse Super Contribution Tax Offset Calculator 2025–26 – Up to $540',
 'Work out the spouse super tax offset: 18% of up to $3,000, full $540 if your spouse earns $37,000 or less, nil at $40,000. Examples, rules and caps.',
 art,FAQ)
add_top(out,[('By','Hong Life Calculators'),('Checked','2 Dec 2026'),('Sources','ATO, ITAA 1997')],
 [('form','Calculator'),('rules','The rules'),('ex','Examples'),('how','How it works'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
