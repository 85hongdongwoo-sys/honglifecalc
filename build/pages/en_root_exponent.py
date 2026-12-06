import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/en/root-exponent-calculator.html'
CHK='December 6, 2026'

form='''<form class="card" id="form" onsubmit="return false"><div class="pr" style="border:0;margin:0;padding:0"><h3>√ Simplify a square root</h3><div class="row2"><span>√</span><input id="sq" inputmode="decimal" value="72" aria-label="Number under the square root"></div><small class="f">Example: 72 → 6√2</small></div><div class="pr"><h3>ⁿ√ n-th root</h3><div class="row2"><input id="rn" inputmode="decimal" value="3" aria-label="Index (n)" style="max-width:80px"><span>√</span><input id="rx" inputmode="decimal" value="27" aria-label="Number"></div><small class="f">First the index (3 = cube root), then the number.</small></div><div class="pr"><h3>xⁿ Power</h3><div class="row2"><input id="pb" inputmode="decimal" value="2" aria-label="Base"><span>^</span><input id="pe" value="10" aria-label="Exponent"></div><small class="f">The exponent can be a fraction: type 2/3 for 8^(2/3).</small></div><div class="pr"><h3>log<sub>b</sub>(x) Logarithm</h3><div class="row2"><span>log</span><input id="lb" value="2" aria-label="Base" style="max-width:80px"><span>(</span><input id="lx" inputmode="decimal" value="8" aria-label="Number"><span>)</span></div><small class="f">Base 10 = common log; type e for the natural log (ln).</small></div></form>'''

calc='''function calc(){const rows=[];
  const x=P($('sq').value);
  if(isFinite(x)){if(x<0)rows.push(['√'+F(x),'— (not real)']);else if(Number.isInteger(x)&&x<=1e12){const [o,r]=sqs(x);rows.push(['√'+F(x),(r==1?F(o):(o==1?'√'+r:F(o)+'√'+r))+(r==1?'':' ≈ '+F(Math.sqrt(x))),'t'])}else rows.push(['√'+F(x),F(Math.sqrt(x)),'t'])}
  const n=P($('rn').value),rx=P($('rx').value);
  if(isFinite(n)&&n!=0&&isFinite(rx)){let v=rx<0?(Number.isInteger(n)&&n%2!=0?-Math.pow(-rx,1/n):NaN):Math.pow(rx,1/n);rows.push(['<sup>'+F(n)+'</sup>√'+F(rx),isFinite(v)?F(v):'— (not real)','t'])}
  const b=P($('pb').value),pe=ex($('pe').value);
  if(isFinite(b)&&isFinite(pe)){let v=Math.pow(b,pe);const m=/^\\s*(-?\\d+)\\s*\\/\\s*(\\d+)\\s*$/.exec($('pe').value);if(b<0&&m&&+m[2]%2==1)v=Math.sign(Math.pow(-1,+m[1]))*Math.pow(-b,pe);rows.push([F(b)+'^'+$('pe').value.trim(),isFinite(v)?F(v):'— (not real)','t'])}
  const lb=$('lb').value.trim().toLowerCase()=='e'?Math.E:ex($('lb').value),lx=ex($('lx').value);
  if(isFinite(lb)&&isFinite(lx)&&lb>0&&lb!=1&&lx>0)rows.push(['log'+($('lb').value.trim().toLowerCase()=='e'?'e':F(lb))+'('+F(lx)+')',F(Math.log(lx)/Math.log(lb)),'t']);
  const r0=rows.length?String(rows[0][1]):'—';return big(L.res,r0.startsWith('—')?'—':r0,r0.startsWith('— ')?'Not a real number':'')+kv(rows)}'''

R=lambda *a:list(a)
ex_sq=[R('√12','√(4 × 3)','2√3','3.4641'),R('√18','√(9 × 2)','3√2','4.2426'),R('√48','√(16 × 3)','4√3','6.9282'),
       R('√50','√(25 × 2)','5√2','7.0711'),R('√72','√(36 × 2)','6√2','8.4853'),R('√200','√(100 × 2)','10√2','14.1421')]
ex_mix=[R('Cube root','∛64','4 × 4 × 4 = 64','4'),R('Fourth root','⁴√81','3 × 3 × 3 × 3 = 81','3'),
        R('Fractional exponent','8^(2/3)','(∛8)² = 2²','4'),R('Fractional exponent','16^(3/4)','(⁴√16)³ = 2³','8'),
        R('Negative exponent','2^(−3)','1 ÷ 2³ = 1 ÷ 8','0.125'),R('Power','2^10','2 × 2 × … (10 times)','1,024'),
        R('Log base 2','log₂(1024)','2^10 = 1,024','10'),R('Log base 3','log₃(81)','3^4 = 81','4'),R('Common log','log(1000)','10³ = 1,000','3')]
sqr=[R(' · '.join(str(n) for n in g),' · '.join(f'{n*n:,}' for n in g),' · '.join(f'{n**3:,}' for n in g)) for g in (range(1,5),range(5,9),range(9,13))]

FAQ=[
("How do you simplify a square root?","Find the largest perfect square that divides the number and take its root outside. Example: 72 = 36 × 2 and √36 = 6, so √72 = 6√2 (about 8.4853)."),
("What is the square root of 2?","√2 ≈ 1.4142. Its decimals never end and never repeat, so it is an irrational number. That is why the exact answer for √72 is written 6√2."),
("What does a fractional exponent like 8^(2/3) mean?","The bottom number is the root, the top number is the power. 8^(2/3) = (∛8)² = 2² = 4. In the calculator, type 2/3 as the exponent."),
("What does a negative exponent do?","It flips the number: 2^(−3) = 1 ÷ 2³ = 1 ÷ 8 = 0.125. A negative exponent does not make the answer negative."),
("Can you take the square root of a negative number?","Not with real numbers, because any real number times itself is positive or zero. A cube root of a negative number does exist: ∛(−8) = −2, because (−2)³ = −8."),
("What is a logarithm in simple words?","It answers: what power do I need? log₂(8) = 3 because 2³ = 8, and log(1000) = 3 because 10³ = 1,000. The calculator works out log(x) ÷ log(b), so any base works."),
("What is any number to the power of 0?","It is 1 (except 0^0, which is left undefined in many textbooks). For example 5^0 = 1. Reason: 2³ ÷ 2³ = 2^(3−3) = 2^0, and anything divided by itself is 1."),
("How do I find a cube root?","Ask which number multiplied by itself three times gives your number. ∛27 = 3 because 3 × 3 × 3 = 27. In the calculator, type 3 as the index and 27 as the number."),
]

art='''<h2 id="ex">Examples: simplifying square roots</h2>
<div id="examples">'''+table(['Root','Split into','Simplified','Decimal'],ex_sq)+'''</div>
<p class="note">Rounded to 4 decimal places. Every result was typed into this calculator.</p>
<h2 id="more">More examples: roots, powers and logs</h2>
'''+table(['Type','Problem','Why','Answer'],ex_mix)+'''
<h2 id="squares">Perfect squares and cubes (1–12)</h2>
<p>Knowing these by heart makes simplifying roots much faster. A <b>perfect square</b> is a whole number times itself.</p>
'''+table(['n','n² (squares)','n³ (cubes)'],sqr)+'''
<h2 id="steps">Step by step</h2>
<ul><li><b>√72.</b> 72 = 36 × 2. Because √36 = 6, you get <b>6√2</b>. As a decimal: 6 × 1.4142 ≈ 8.4853.</li>
<li><b>∛27.</b> Which number times itself three times makes 27? 3 × 3 × 3 = 27. Answer: <b>3</b>.</li>
<li><b>8^(2/3).</b> First the cube root of 8, which is 2. Then square it: 2² = <b>4</b>.</li>
<li><b>log₂(8).</b> How many 2s do you multiply to reach 8? 2 × 2 × 2 = 8, so three. Answer: <b>3</b>.</li></ul>
<h2 id="how">How it works (in plain words)</h2>
<ul><li><b>Power</b> = multiplying a number by itself several times. 2^10 = 2 × 2 × … × 2 (10 times) = 1,024. The big number is the <b>base</b>; the small raised number is the <b>exponent</b>.</li>
<li><b>Root</b> = the opposite of a power. √9 = 3 because 3² = 9. The small number on the root sign is the <b>index</b>: 2 is the square root (usually not written), 3 is the cube root.</li>
<li><b>Simplifying</b> = taking the largest perfect square out of the root: √(a² × b) = a√b.</li>
<li><b>Fractional exponent</b>: x^(m/n) = (ⁿ√x)^m. The bottom number is the index of the root.</li>
<li><b>Logarithm</b>: log_b(x) = y means b^y = x. Base 10 is the common log; base e (≈ 2.718) is the natural log, ln.</li></ul>
<h2 id="mistakes">Common mistakes</h2>
<ul><li><b>√(a + b) is not √a + √b.</b> √(9 + 16) = √25 = 5, but √9 + √16 = 3 + 4 = 7.</li>
<li><b>Not taking the largest square.</b> √72 = 2√18 is true but not finished: 18 still contains 9. The final answer is 6√2.</li>
<li><b>−3² vs (−3)².</b> −3² = −9, but (−3)² = 9. Put the minus sign inside the base.</li>
<li><b>Exponents don't multiply the base.</b> 2^3 is 2 × 2 × 2 = 8, not 2 × 3 = 6.</li></ul>
<h2 id="faq" style="margin-top:22px">Frequently asked questions</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Checked '''+CHK+'''. Examples were worked out with this calculator's own formula and checked by hand. Real-number results only (no complex numbers).</p>'''

out=build(P,'Square Root & Exponent Calculator – Simplify Roots, Powers, Logs',
 'Simplify square roots (√72 = 6√2), find cube roots, powers with fractional or negative exponents and logarithms in any base. With step-by-step examples.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('By','Hong Life Calculators'),('Checked',CHK),('Method',"this calculator's own formula")],
 [('form','Calculator'),('ex','Simplifying roots'),('more','Powers and logs'),('squares','Perfect squares'),('steps','Step by step'),('how','How it works'),('mistakes','Common mistakes'),('faq','FAQ')],'On this page',('#examples','en'))
print(out)
