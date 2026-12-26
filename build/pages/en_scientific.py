"""/en/scientific-calculator.html (2026-12-15) — English (international), scientific calculator.

Same parser as the other language pages (fixed at deploy by build/patch_sci_calc.py: trig rounding to 0, tan 90° undefined).
Every result below was typed into the patched page in Playwright (DEG unless noted) on 2026-12-15 and cross-checked
with Python math. Calculator code unchanged (no new bug found; behaviour documented instead:
-2^2 = -4, 2^3^2 = 512, implicit multiplication at the same level as × ÷ so 6/2(1+2) = 9, % = ÷100 so 50+10% = 50.1,
sin 30^2 = sin(900°) = 0, n! only for whole numbers up to 170, missing closing bracket is accepted).

Official sources, checked 15 December 2026:
- NIST SP 811 (Guide for the Use of the SI), chapter 5, Table 6: 1° = (π/180) rad, 1′ = (1/60)°, 1″ = (1/60)′.
  https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-5-units-outside-si
- NIST Digital Library of Mathematical Functions §4.2: ln = natural logarithm, log10 = common (Briggs) logarithm,
  log10 z = ln z / ln 10, change of base log_a z = ln z / ln a, e = 2.71828 18284 59045 23536…  https://dlmf.nist.gov/4.2
Not used (pages could not be opened today): DLMF §3.12 (π), §5.4 (Γ(n+1) = n!), §4.14 (trig definitions).
"""
import sys, math; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/en/scientific-calculator.html'
CHK = '15 December 2026'

# Python cross-check of the worked examples (page output in comments)
chk = {
    '2^10 + sin(30)': 2**10 + math.sin(math.radians(30)),          # 1,024.5
    'sqrt(3^2+4^2)': math.hypot(3, 4),                              # 5
    'sqrt(5^2+12^2)': math.hypot(5, 12),                            # 13
    '5*sin(40)': 5 * math.sin(math.radians(40)),                    # 3.2139380484
    'atan(3/4)': math.degrees(math.atan(3 / 4)),                    # 36.8698976458
    '10000*(1+0.05)^10': 10000 * 1.05**10,                          # 16,288.9462678
    '1000*(1+0.04/12)^(12*5)': 1000 * (1 + 0.04 / 12)**60,          # 1,220.99659394
    '100*e^(0.05*10)': 100 * math.exp(0.5),                         # 164.87212707
    'ln(2)/ln(1.07)': math.log(2) / math.log(1.07),                 # 10.2447683511
    'log(2)': math.log10(2),                                        # 0.3010299957
    'ln(10)': math.log(10),                                         # 2.302585093
    'nCr(5,2)': math.comb(5, 2), 'nPr(5,2)': math.perm(5, 2),       # 10, 20
    '20!': math.factorial(20),                                      # 2.43290201e+18
    'sin(30) RAD': math.sin(30),                                    # -0.9880316241
}
for k, v in chk.items():
    print(k, v)

R = lambda *a: list(a)
EX = [
    R('2^10 + sin(30)', 'Power and sine together', '1,024.5', '2¹⁰ = 1,024 and sin 30° = 0.5'),
    R('sqrt(3^2+4^2)', 'Pythagoras, sides 3 and 4', '5', 'the classic 3-4-5 triangle'),
    R('sqrt(5^2+12^2)', 'Pythagoras, sides 5 and 12', '13', 'another whole-number triangle'),
    R('5*sin(40)', 'Height of a 5 m ladder at 40°', '3.2139380484', 'about 3.21 m up the wall'),
    R('atan(3/4)', 'Angle of a slope that rises 3 in 4', '36.8698976458', 'about 36.9°'),
    R('10000*(1+0.05)^10', '10,000 at 5% a year for 10 years', '16,288.9462678', 'about 16,288.95'),
    R('1000*(1+0.04/12)^(12*5)', '1,000 at 4% compounded monthly, 5 years', '1,220.99659394', 'about 1,221.00'),
    R('ln(2)/ln(1.07)', 'Years to double at 7% a year', '10.2447683511', 'a little over 10 years'),
    R('log(1000)', 'Common log', '3', '10³ = 1,000'),
    R('nCr(5,2)', 'Ways to pick 2 from 5', '10', 'order does not matter'),
]

FUNCS = table(['Type this', 'What it does', 'Example', 'Result'], [
    ['sin( cos( tan(', 'Sine, cosine, tangent of an angle', 'cos(60)', '0.5'],
    ['asin( acos( atan(', 'The angle that has this sine, cosine or tangent', 'asin(0.5)', '30'],
    ['sinh( cosh( tanh(', 'Hyperbolic functions (no angle mode)', 'cosh(0)', '1'],
    ['ln(', 'Natural logarithm, base e', 'ln(e)', '1'],
    ['log(', 'Common logarithm, base 10', 'log(1000)', '3'],
    ['logb(b,x)', 'Logarithm with any base b', 'logb(2,8)', '3'],
    ['sqrt( or √(', 'Square root', '√(144)', '12'],
    ['cbrt(', 'Cube root', 'cbrt(27)', '3'],
    ['root(n,x)', 'n-th root of x (odd roots of negatives work)', 'root(3,-8)', '-2'],
    ['^', 'Power', '2^-1', '0.5'],
    ['!', 'Factorial of a whole number', '5!', '120'],
    ['nCr(n,r) nPr(n,r)', 'Combinations and permutations', 'nPr(5,2)', '20'],
    ['exp( or e^', 'e to a power', 'e^2', '7.3890560989'],
    ['abs(', 'Distance from zero', 'abs(-5)', '5'],
    ['π or pi', '3.14159…', '2pi', '6.2831853072'],
    ['%', 'Divides the number in front by 100', '10%', '0.1'],
])

ORDER = table(['Step', 'What is worked out', 'Example', 'Result'], [
    ['1', 'Brackets and functions', 'sin(30)^2', '0.25'],
    ['2', 'Factorial ! and percent % (right after the number)', '3+5!', '123'],
    ['3', 'Powers ^, from right to left', '2^3^2', '512'],
    ['4', 'Minus sign in front of a number', '-2^2', '-4'],
    ['5', '× and ÷ (and numbers written side by side), left to right', '8/2/2', '2'],
    ['6', '+ and −, left to right', '10-4+1', '7'],
])

TRIG = table(['Angle', 'sin', 'cos', 'tan'], [
    ['0°', '0', '1', '0'],
    ['30°', '0.5', '0.8660254038', '0.5773502692'],
    ['45°', '0.7071067812', '0.7071067812', '1'],
    ['60°', '0.8660254038', '0.5', '1.7320508076'],
    ['90°', '1', '0', '— (undefined)'],
    ['180°', '0', '-1', '0'],
])

ERR = table(['You typed', 'You get', 'Why'], [
    ['1/0', '— Check the input', 'Nothing times 0 gives 1, so there is no answer'],
    ['tan(90)', '— Check the input', 'cos 90° = 0, so tan 90° would divide by zero'],
    ['asin(2)', '— Check the input', 'A sine is always between -1 and 1'],
    ['sqrt(-1)', '— Check the input', 'No real number squared gives -1'],
    ['log(0)', '— Check the input', 'No power of 10 equals 0'],
    ['3.5!', '— Check the input', 'Factorial here is for whole numbers only'],
    ['171!', '— Check the input', 'The answer is too big for the calculator (170! is the last one)'],
])

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Type a whole expression, such as <b>2^10 + sin(30)</b>, and the answer appears as you type: here <b>1,024.5</b>. '
       'Angles are in degrees unless you switch to RAD. <code>log</code> is base 10, <code>ln</code> is base e, '
       'and powers are worked out before the minus sign, so -2^2 gives -4.</p>')

FAQ = [
    ('Why does sin(30) not give 0.5?',
     'The calculator is in RAD mode. In radians, 30 means 30 radians, and sin(30) is -0.9880316241. Tick DEG and you get 0.5. '
     'School triangle questions almost always use degrees; calculus and physics formulas usually use radians.'),
    ('What is the difference between log and ln?',
     'log is the common logarithm with base 10, so log(1000) = 3. ln is the natural logarithm with base e (about 2.71828), so ln(e) = 1. '
     'They are linked: log x = ln x ÷ ln 10. If a textbook writes log without a base, check which one it means; in many science and finance books it is ln.'),
    ('Why is -2^2 equal to -4 and not 4?',
     'The power is worked out first and the minus sign after it, the same rule used in algebra: -2² means -(2²). '
     'If you want the square of minus two, write (-2)^2, which gives 4.'),
    ('How do I type a square root or a cube root?',
     'Use sqrt(16) or the √ key for square roots. For a cube root, type cbrt(27) or root(3,27); both give 3. '
     'root(n,x) works for any n, and odd roots of negative numbers are allowed: root(3,-8) = -2.'),
    ('How do I convert degrees to radians?',
     'Multiply by π and divide by 180, because 1° = π/180 rad. So 90° is 90*pi/180 = 1.5707963268. '
     'To go back, multiply by 180 and divide by π: 1 rad is about 57.2957795131°.'),
    ('What does 6/2(1+2) give, 1 or 9?',
     'This calculator gives 9. A number written next to a bracket is treated as an ordinary multiplication, and × and ÷ are worked out left to right: '
     '6 ÷ 2 = 3, then 3 × 3 = 9. Some handheld calculators give 1 instead. The honest fix is to add brackets so nobody has to guess: 6/(2(1+2)) = 1.'),
    ('Why does the % key give 50.1 for 50+10%?',
     'On this scientific calculator, % simply divides the number in front of it by 100, so 10% is 0.1 and 50 + 0.1 = 50.1. '
     'To add ten percent of 50, type 50*1.1 or 50+50*10%, which both give 55. The basic calculator on this site uses the phone-style % key instead.'),
    ('What is the biggest factorial it can show?',
     '170! is the largest, about 7.25741562e+306. 171! is bigger than the largest number the calculator can store, so it shows "Check the input". '
     'Factorials only work for whole numbers 0 and up; 0! is 1.'),
    ('How do I write a number like 2 × 10³?',
     'Type 2e3 (no spaces) and you get 2,000. Small numbers work the same way: 1e-8. Very large or very small answers are shown in that same e-notation.'),
    ('Is there a memory or Ans key?',
     'Each answer you confirm with = or Enter goes into the history list under the result. Click a line there to put that expression back in the box. '
     'The history stays in your browser only.'),
]

SRC = (f'<p class="note">Sources (checked {CHK}): '
       '<a href="https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-5-units-outside-si" rel="nofollow">NIST SP 811, Guide for the Use of the SI, chapter 5 (1° = π/180 rad)</a>; '
       '<a href="https://dlmf.nist.gov/4.2" rel="nofollow">NIST Digital Library of Mathematical Functions §4.2, logarithms and the number e</a>. '
       'Every example result on this page was typed into this calculator and checked against a second calculation.</p>')

ART = BOX + f'''<h2 id="how">How to type a calculation</h2>
<p>Write the sum the way you would on paper and the result updates on every key. You can use the on-screen keys or your own keyboard. Press = or Enter when you want to keep a result in the history list.</p>
<p>A few habits make life easier. Put the number for a function inside brackets: sin(30), not sin 30. Use * for times and / for divide if you are typing on a keyboard; the × and ÷ keys do the same thing. Write powers with ^, so 3 squared is 3^2. Spaces do not matter.</p>
<p>You can also leave out the times sign in the obvious places. 2pi, 2(3) and 2sin(30) are read as 2 × π, 2 × 3 and 2 × sin 30°. A missing closing bracket at the end is accepted too, so (1+2 still gives 3, but it is better to close every bracket you open.</p>

<h2 id="functions">Functions and keys</h2>
<p>Everything the calculator understands is in this list. The results come straight from the calculator in DEG mode.</p>
{FUNCS}

<h2 id="order">Which part is worked out first</h2>
<p>The calculator follows the usual order of operations that schools teach as BODMAS or PEMDAS. Here is the order it really uses, including the less obvious cases:</p>
{ORDER}
<p>Two rows trip people up. Powers stack from the right: 2^3^2 is 2 to the power of 9, which is 512, not 8 squared. And a minus sign at the start belongs to the whole power, so -2^2 is -4. When in doubt, add brackets. They never hurt.</p>
<p>One more subtle point: sin 30^2 without brackets means sin(30²) = sin 900°, which is 0. If you mean the square of sin 30°, type sin(30)^2 and you get 0.25.</p>

<h2 id="deg-rad">Degrees or radians?</h2>
<p>A full turn is 360 degrees or 2π radians. The two are tied together by one rule from the SI: <b>1° = π/180 rad</b>. A radian is the angle you get when you walk along a circle a distance equal to its radius. It looks odd at first, but it makes formulas in calculus and physics much simpler.</p>
<p>The DEG/RAD switch changes how sin, cos and tan read their input, and how asin, acos and atan give their answer. It does not touch anything else. Use DEG for triangles, building plans, ramps and navigation. Use RAD when a formula has π in it, such as sin(pi/6), which gives 0.5 in RAD mode, or cos(pi), which gives -1.</p>
<p>These are the values you meet most in school. Each one was read from the calculator in DEG mode:</p>
{TRIG}
<p>The calculator cleans up tiny rounding leftovers, so cos(90) shows 0 and sin(180) shows 0 instead of a number like 6e-17. tan(90) and tan(270) have no value, so you see "Check the input".</p>

<h2 id="examples">Worked examples</h2>
<p>Each line was typed into the calculator above. You can copy the left column into the box to try it yourself.</p>
<div id="ex-table">{table(['Type this', 'What it is', 'Result', 'In plain words'], EX)}</div>
<h3>A ladder against a wall</h3>
<p>A 5 m ladder leans at 40° to the ground. How high does it reach? The ladder is the long side, the height is the side opposite the angle, and the sine links the two. 5*sin(40) gives 3.2139380484, so about 3.21 m. If the foot of the ladder is what you want, use cos: 5*cos(40) gives about 3.83 m.</p>
<h3>Pythagoras</h3>
<p>For a right-angled triangle with short sides a and b, the long side is √(a² + b²). With 3 and 4 that is sqrt(3^2+4^2) = 5. A TV sold as 55 inches is measured the same way, corner to corner. To find a missing short side, subtract instead: sqrt(13^2-5^2) gives 12.</p>
<h3>Compound growth</h3>
<p>Money that grows by the same percentage every year follows start × (1 + rate)^years. 10,000 at 5% for 10 years is 10000*(1+0.05)^10, which is 16,288.95 after rounding to cents. If interest is added every month, divide the rate by 12 and multiply the years by 12: 1,000 at 4% for 5 years becomes 1000*(1+0.04/12)^(12*5) = 1,221.00. These are pure maths; a real account also depends on fees and tax.</p>
<h3>How long until it doubles?</h3>
<p>Logs answer "how many times" questions. To find how many years it takes for money to double at 7% a year, solve 1.07^n = 2. Taking the natural log of both sides gives n = ln(2) ÷ ln(1.07), which is 10.24 years. The old "rule of 72" (72 ÷ 7 ≈ 10.3) is a quick guess; the calculator gives the exact figure.</p>
<h3>Continuous growth</h3>
<p>Some science and finance formulas use e instead of (1 + r). 100*e^(0.05*10) gives 164.87212707. That is a little more than the yearly version, 100*1.05^10 = 162.89, because the growth is added all the time instead of once a year.</p>

<h2 id="logs">Logarithms without the headache</h2>
<p>A logarithm asks: what power do I need? log(1000) = 3 because 10³ = 1,000. log(2) is 0.3010299957, so 10 to the power 0.301 is about 2. ln does the same job with e as the base, so ln(10) = 2.302585093.</p>
<p>If you need another base, use logb. logb(2,8) = 3 because 2³ = 8. This is handy for computer topics, where base 2 is everywhere: logb(2,1024) is 10, so 1,024 needs 10 bits. Without logb you can divide two logs: ln(8)/ln(2) or log(8)/log(2) give the same 3.</p>

<h2 id="counting">Factorials, combinations and permutations</h2>
<p>5! means 5 × 4 × 3 × 2 × 1 = 120. It counts how many ways you can line up five different things. 0! is 1 by definition, which keeps the formulas below tidy.</p>
<p>nCr counts choices where order does not matter. Picking 2 people from 5 for a team: nCr(5,2) = 10. nPr counts choices where order matters, like a winner and a runner-up from 5 runners: nPr(5,2) = 20. A lottery that draws 6 numbers from 49 has nCr(49,6) = 13,983,816 possible tickets, which is why winning is so rare.</p>
<p>Factorials grow fast. 20! is already 2.43290201e+18, and 170! is the last one the calculator can hold.</p>

<h2 id="errors">When you see "Check the input"</h2>
<p>The result shows a dash and "Check the input" when there is no real answer or the expression cannot be read. The common cases:</p>
{ERR}
<p>Very small rounding effects are hidden for you: 0.1+0.2 shows 0.3 and 1/3*3 shows 1. Results are shown to about 12 significant digits, which is more than any school or practical job needs.</p>

<h2 id="mistakes">Mistakes we see most often</h2>
<p>The number one problem is the angle mode. If a triangle answer looks wild, look at DEG/RAD before anything else.</p>
<p>Next comes the minus sign. -3^2 is -9 here and in algebra books. Squaring a negative number needs brackets: (-3)^2 = 9.</p>
<p>Third, log and ln get mixed up. A pH or decibel formula uses log (base 10). Growth and decay formulas in science usually use ln. Using the wrong one gives an answer off by a factor of about 2.3.</p>
<p>Finally, percent. On this calculator 15% is just 0.15. To take 15% off a price of 80, type 80*(1-15%) or 80*0.85; both give 68.</p>
<h2 id="faq" style="margin-top:22px">Questions people ask</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Scientific Calculator Online – sin, cos, tan, log, ln, roots, powers'
DESC = ('Free scientific calculator: sin, cos, tan in degrees or radians, log and ln, roots, powers, factorials and nCr, '
        'with worked examples.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    out = build(P, TITLE, DESC, ART, FAQ)
    add_top(out, [('By', 'Hong Life Calculators'), ('Checked', CHK), ('Sources', 'NIST SP 811, NIST DLMF')],
            [('form', 'Calculator'), ('how', 'How to type'), ('functions', 'Functions and keys'), ('order', 'Order of operations'),
             ('deg-rad', 'Degrees or radians'), ('examples', 'Worked examples'), ('logs', 'Logarithms'), ('counting', 'Factorials and nCr'),
             ('errors', 'Error messages'), ('mistakes', 'Common mistakes'), ('faq', 'FAQ')],
            'On this page', views=('#ex-table', 'en'))
    print(out)
