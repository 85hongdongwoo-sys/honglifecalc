"""/en/calculator.html (2026-12-15) - English, international audience. Basic keypad calculator.

Every example result below was typed on this page's keypad in Playwright on 2026-12-15 (with the deploy
patches applied) and read from the display; the Python checks at the bottom recompute them.
No country-specific official figures are used (sales tax / VAT rates differ by country and state, so the
examples use round rates and say so). Shared keypad bug found: digit typed after % was appended to the
percentage result (50 % 3 -> 0.53); fixed for all 21 keypad pages by build/patch_calc_pctnew_en.py.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/en/calculator.html'
CHK = '15 December 2026'

# (what you want, keys, display result, why)
assert 2 + 3 * 4 == 14 and 8 / 2 * 4 == 16 and 10 - 4 - 3 == 3
basic = [
    ['2 + 3 × 4', '2 + 3 × 4 =', '14', 'The × is done first: 3 × 4 = 12, then 2 + 12'],
    ['8 ÷ 2 × 4', '8 ÷ 2 × 4 =', '16', '× and ÷ have equal rank, so left to right: 4 × 4'],
    ['10 − 4 − 3', '10 − 4 − 3 =', '3', 'Left to right: 6 − 3'],
    ['7 ÷ 3', '7 ÷ 3 =', '2.3333333333', 'Shown to 10 decimal places'],
    ['0.1 + 0.2', '0.1 + 0.2 =', '0.3', 'Tiny binary rounding error is cleaned up'],
    ['1 ÷ 3 × 3', '1 ÷ 3 × 3 =', '1', 'Not 0.9999999999'],
    ['2 × 3, then × 3 twice more', '2 × 3 = = =', '54', 'Each extra = repeats the last step (× 3)'],
]
assert round(50 + 50 * 0.10, 6) == 55 and 200 - 200 * .15 == 170 and 10 * .05 == .5
assert round(85 * .18, 6) == 15.3 and round(85 + 15.3, 6) == 100.3 and round(64.5 * 1.2, 6) == 77.4
assert 150 - 45 == 105 and 100 - 50 - 5 == 45 and round(45 / 1.21, 10) == 37.1900826446
pct = [
    ['Add 10% to 50', '50 + 10 % =', '55', '% after + means "10% of 50" = 5'],
    ['Take 15% off 200', '200 − 15 % =', '170', '15% of 200 = 30, then 200 − 30'],
    ['5% of 10', '10 × 5 % =', '0.5', '% after × just turns 5 into 0.05'],
    ['18% tip on an 85 bill', '85 × 18 % =', '15.3', 'The tip alone'],
    ['Bill plus 18% tip', '85 + 18 % =', '100.3', 'Bill and tip in one go'],
    ['50% off, then another 10% off', '100 − 50 % − 10 % =', '45', 'The second 10% is taken from 50, not from 100'],
    ['Remove a 21% tax that is already included', '45 ÷ 1.21 =', '37.1900826446', 'Divide; do not subtract 21%'],
]

assert round(120 / 4, 6) == 30 and round(64.5 + 12.9, 6) == 77.4 and round(150 * .7, 6) == 105
bills = [
    ['64.50', '15%', '64.5 + 15 % =', '74.175', '74.18'],
    ['64.50', '20%', '64.5 + 20 % =', '77.4', '77.40'],
    ['120', '18%', '120 + 18 % =', '141.6', '141.60'],
    ['38.20', '10%', '38.2 + 10 % =', '42.02', '42.02'],
]
assert round(64.5 * 1.15, 6) == 74.175 and round(120 * 1.18, 6) == 141.6 and round(38.2 * 1.1, 6) == 42.02

keys = [
    ['AC', 'All clear: wipes the current entry and the sum in progress', 'Esc'],
    ['⌫', 'Deletes the last digit you typed (does nothing to a finished result)', 'Backspace'],
    ['%', 'Percent key; what it does depends on the key before it (see below)', '%'],
    ['÷ × − +', 'The four operations', '/ * - +'],
    ['±', 'Switches the number on the display between positive and negative', '-'],
    ['.', 'Decimal point', '. or ,'],
    ['=', 'Shows the result; pressing it again repeats the last operation', 'Enter or ='],
]
order = [
    ['1', 'Parentheses / Brackets', 'P / B', 'Not on this keypad: work the bracket out first, then tap that result in History'],
    ['2', 'Exponents / Orders (powers, roots)', 'E / O', 'Use the scientific calculator'],
    ['3', 'Multiplication and Division', 'MD / DM', 'Equal rank, done left to right'],
    ['4', 'Addition and Subtraction', 'AS', 'Equal rank, done left to right'],
]

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'This calculator follows the order of operations, so 2 + 3 × 4 gives <b>14</b>, not 20. '
       'The % key works like the one on a phone: 50 + 10 % gives 55, 200 − 15 % gives 170, and 10 × 5 % gives 0.5. '
       'You can type with your keyboard too, and your last 30 results stay in History in your own browser.</p>')

FAQ = [
    ('How do you do percentages on a calculator?',
     'To find a percentage of a number, type the number, ×, the percentage, then %: 200 × 15 % gives 30. '
     'To add or take off a percentage, use + or − instead: 200 + 15 % gives 230 and 200 − 15 % gives 170. '
     'If your calculator has no % key, divide the percentage by 100 first: 200 × 0.15 = 30.'),
    ('Why does 2 + 3 × 4 give 14 and not 20?',
     'Because multiplication comes before addition. 3 × 4 = 12 is worked out first, then 2 + 12 = 14. '
     'A cheap pocket calculator that works one key at a time gives 20. If you want 20, press = after the 3 and then × 4.'),
    ('What does AC mean on a calculator?',
     'AC stands for "all clear". It wipes the number on the screen and the sum you were building, so you start from 0. '
     'Some calculators also have C or CE ("clear entry"), which only removes the last number. Here the ⌫ key does that job one digit at a time.'),
    ('Why do some calculators show 0.1 + 0.2 = 0.30000000000000004?',
     'Computers store numbers in binary, and 0.1 cannot be written exactly in binary, just as 1/3 cannot be written exactly as a decimal. '
     'The tiny leftover shows up in some apps and programming languages. This calculator rounds the result to 12 significant digits, so you see 0.3.'),
    ('How do I work out a discount?',
     'Type the price, −, the discount and %. A 59.90 item with 25% off: 59.9 − 25 % gives 44.925, so you pay 44.93. '
     'For two discounts in a row, keep going: 100 − 50 % − 10 % gives 45, because the second 10% comes off the already reduced 50.'),
    ('How do I take tax off a price that already includes it?',
     'Divide by 1 plus the rate. With a 20% tax, 120 ÷ 1.2 = 100. With 21%, 121 ÷ 1.21 = 100. '
     'Subtracting the percentage gives the wrong answer: 120 − 20 % is 96, not 100. Tax rates differ by country and even by state or product, so check the rate on your receipt.'),
    ('What happens if I divide by zero?',
     'You get a dash (—), because dividing by zero has no answer. Press AC before you carry on; a sum that starts from the dash will also show a dash.'),
    ('What does pressing = twice do?',
     'It repeats the last operation on the result. 2 × 3 = gives 6, the next = gives 18, the next 54. It is a quick way to work out repeated growth, '
     'for example 1000 × 1.05 = = = for three years at 5%.'),
    ('Can I use my keyboard?',
     'Yes. Digits, + − * /, the decimal point (comma also works), Enter or = for the result, Backspace for ⌫, Esc for AC and % for percent. '
     'The keyboard is ignored while you are typing in another box on the page.'),
    ('Is my history saved?',
     'The last 30 sums are kept in your browser\'s local storage on this device only; nothing is sent to us. Tap a line to bring that result back to the display, '
     'or clear the list with the button under it. In a private window the list is lost when you close it.'),
    ('How big a number can it handle?',
     'Results are rounded to 12 significant digits. 99,999,999 × 99,999,999 shows 9.9999998e+15, which means 9.9999998 × 10<sup>15</sup>; the exact answer is 9,999,999,800,000,001. '
     'For exact money sums that is more than enough, but for very long whole numbers use a big-number tool.'),
]

SRC = (f'<p class="note">Checked {CHK}: every result on this page was typed on this calculator and read from its display. '
       'Background on binary rounding: <a href="https://docs.python.org/3/tutorial/floatingpoint.html" rel="nofollow">Python documentation – Floating-Point Arithmetic: Issues and Limitations</a>. '
       'Tax and tip rates in the examples are round numbers for practice, not the rate where you live.</p>')

NB = lambda rows, i: [r[:i] + [r[i].replace(' ', '&nbsp;')] + r[i + 1:] for r in rows]
basic = NB(basic, 1); pct = NB(pct, 1); bills = NB(bills, 2)

ART = BOX + f'''<h2 id="order">Which part of a sum gets done first?</h2>
<p>Type 2 + 3 × 4 and press =. The answer is 14. Some people expect 20, and an old pocket calculator would give 20, because it adds 2 and 3 the moment you press ×. This one waits until you press = and then follows the rules you learned at school.</p>
<p>Those rules have different nicknames depending on where you went to school. In the US it is PEMDAS ("Please Excuse My Dear Aunt Sally"). In the UK, India and Australia it is usually BODMAS or BIDMAS, and Canada often says BEDMAS. They all describe the same order:</p>
{table(['Step', 'What', 'Letters', 'On this keypad'], order)}
<p>The part that trips people up is step 3 and step 4. Multiplication does not beat division, and addition does not beat subtraction. They share a rank, and you go from left to right. So 8 ÷ 2 × 4 is 16 (8 ÷ 2 = 4, then 4 × 4), not 1. That famous puzzle that goes round social media every year, 6 ÷ 2(1+2), only causes fights because the bracket written right next to the 2 makes people unsure which rule wins. Write it with a × sign and everyone agrees on 9.</p>

<h2 id="examples">Worked examples</h2>
<p>Each line below was typed on the keypad above, key by key, and the result copied from the screen.</p>
<div id="ex-table">{table(['Sum', 'Keys pressed', 'Display', 'Why'], basic)}</div>
<p>Look at the last row. After you get a result, pressing = again repeats the last step. That is handy for compound growth: 1000 × 1.05 = = = shows what 1,000 becomes after three years at 5% a year, and every further = adds one more year.</p>

<h2 id="percent">How the % key works</h2>
<p>The % key confuses more people than any other key, and for a good reason: it does two different jobs. What it does depends on the operator you pressed just before it.</p>
<p>After + or −, it means "this percent of the number before". 50 + 10 % turns the 10 into 5 (10% of 50) and gives 55. After × or ÷, it simply turns the number into a decimal: 10 × 5 % becomes 10 × 0.05 = 0.5. Most phone calculators behave the same way, which is why this one does too.</p>
{table(['What you want', 'Keys pressed', 'Display', 'What happened'], pct)}
<p>On its own, 50 % just shows 0.5. If you then type a new number, it starts fresh rather than being stuck on the end of 0.5.</p>
<p>The last row in that table is a mistake people make on receipts all the time. A price that already includes tax cannot be fixed by subtracting the tax percentage, because the percentage was worked out on the smaller, pre-tax price. Divide instead. If the rate is 21%, divide by 1.21. If it is 8%, divide by 1.08. If you are not sure what rate applies, the receipt usually prints it.</p>

<h2 id="tips">Tips and splitting a bill</h2>
<p>Tipping customs vary a lot. In the US 15 to 20 percent at a sit-down restaurant is common, while in much of Europe and Asia people round up or leave nothing. Whatever you leave, the maths is the same: bill, +, tip rate, %, =.</p>
{table(['Bill', 'Tip', 'Keys', 'Display', 'Rounded to cents'], bills)}
<p>To split the total between friends, press ÷ and the number of people right after the result. 141.6 ÷ 4 = 35.4, so each of four people pays 35.40. With awkward amounts the split may not come out even: 100 ÷ 3 = 33.3333333333. In that case two people pay 33.33 and one pays 33.34, so the bill is covered.</p>
<p>A small trick for tips without the % key: for 10%, move the decimal point one place left (85 becomes 8.50), double it for 20% (17.00), and take half of the 10% figure to add 5%.</p>

<h2 id="discounts">Discounts, sales and "extra 10% off"</h2>
<p>Shops love stacked discounts because they sound bigger than they are. "50% off, then an extra 10% at the till" is not 60% off. The keypad shows why: 100 − 50 % − 10 % = 45. You save 55, so the real discount is 55%.</p>
<p>The same thing happens in reverse with price rises. If something goes up 20% and then down 20%, it does not return to where it started. 100 + 20 % = 120, and 120 − 20 % = 96. The fall is taken from the bigger number, so you end up 4% lower.</p>
<p>To find what percent one number is of another, divide and then multiply by 100: a 15 discount on a 60 item is 15 ÷ 60 × 100 = 25%. For changes between two numbers, there is a separate <a href="/en/percentage-calculator.html">percentage calculator</a> that shows increase and decrease directly.</p>

<h2 id="keys">What each key does</h2>
{table(['Key', 'What it does', 'Keyboard'], keys)}
<p>There is no memory key (M+, MR). The History list below the keypad does the same job: every result is kept, and tapping a line puts that number back on the display so you can keep working with it. That is also how you handle brackets. For (12 + 8) × 3, work out 12 + 8 = 20 first, then press × 3 =.</p>

<h2 id="mistakes">Mistakes that give the wrong answer</h2>
<p>The most common one is pressing an operator and then = with nothing after it. Here 2 + = just gives 2; the dangling + is dropped. Some other calculators double the number instead (2 + = gives 4), so if you move between devices, do not rely on that shortcut.</p>
<p>Second: typing a number after a result. If the screen shows 30 and you type 5, you get a new number 5, not 305. To keep working with 30, press an operator first.</p>
<p>Third: forgetting that ± changes the number on the screen, not the operation. 5 ± + 2 = gives −3, because the 5 became −5. If you only want to subtract, use the − key.</p>
<p>And fourth, the rounding question. Money is usually rounded to two decimal places at the end, not at each step. If you round 74.175 to 74.17 and then split it four ways, you can end up a cent short. Do the whole sum first, then round once.</p>

<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Online Calculator – Percent Key, Order of Operations, History'
DESC = ('Free online calculator with a phone-style % key, PEMDAS/BODMAS order of operations and history. '
        'Worked examples for tips, discounts, tax and splitting bills.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Method', 'every example typed on this calculator')],
            [('form', 'Calculator'), ('order', 'Order of operations'), ('examples', 'Worked examples'), ('percent', 'The % key'),
             ('tips', 'Tips and splitting a bill'), ('discounts', 'Discounts'), ('keys', 'What each key does'),
             ('mistakes', 'Common mistakes'), ('faq', 'FAQ')],
            'On this page', views=None)
    print(out)
