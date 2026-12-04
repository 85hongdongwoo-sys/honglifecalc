import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/tw/root-exponent-calculator.html'

form='''<form class="card" id="form" onsubmit="return false"><div class="pr" style="border:0;margin:0;padding:0"><h3>√ 化簡結果</h3><div class="row2"><span>√</span><input id="sq" inputmode="decimal" value="72" aria-label="根號內的數"></div><small class="f">例：72 → 6√2</small></div><div class="pr"><h3>ⁿ√ n 次方根</h3><div class="row2"><input id="rn" inputmode="decimal" value="3" aria-label="根指數 (n)" style="max-width:80px"><span>√</span><input id="rx" inputmode="decimal" value="27" aria-label="數字"></div><small class="f">先填根指數（3 = 立方根），再填數字。</small></div><div class="pr"><h3>xⁿ 次方</h3><div class="row2"><input id="pb" inputmode="decimal" value="2" aria-label="底數"><span>^</span><input id="pe" value="10" aria-label="指數"></div><small class="f">指數可以是分數：輸入 2/3 就是 8^(2/3)。</small></div><div class="pr"><h3>log<sub>b</sub>(x) 對數</h3><div class="row2"><span>log</span><input id="lb" value="2" aria-label="底數" style="max-width:80px"><span>(</span><input id="lx" inputmode="decimal" value="8" aria-label="真數"><span>)</span></div><small class="f">底數 10 是常用對數；輸入 e 是自然對數 (ln)。</small></div></form>'''

calc='''function calc(){const rows=[];
  const x=P($('sq').value);
  if(isFinite(x)){if(x<0)rows.push(['√'+F(x),'—（沒有實數解）']);else if(Number.isInteger(x)&&x<=1e12){const [o,r]=sqs(x);rows.push(['√'+F(x),(r==1?F(o):(o==1?'√'+r:F(o)+'√'+r))+(r==1?'':' ≈ '+F(Math.sqrt(x))),'t'])}else rows.push(['√'+F(x),F(Math.sqrt(x)),'t'])}
  const n=P($('rn').value),rx=P($('rx').value);
  if(isFinite(n)&&n!=0&&isFinite(rx)){let v=rx<0?(Number.isInteger(n)&&n%2!=0?-Math.pow(-rx,1/n):NaN):Math.pow(rx,1/n);rows.push(['<sup>'+F(n)+'</sup>√'+F(rx),isFinite(v)?F(v):'—（沒有實數解）','t'])}
  const b=P($('pb').value),pe=ex($('pe').value);
  if(isFinite(b)&&isFinite(pe)){let v=Math.pow(b,pe);const m=/^\\s*(-?\\d+)\\s*\\/\\s*(\\d+)\\s*$/.exec($('pe').value);if(b<0&&m&&+m[2]%2==1)v=Math.sign(Math.pow(-1,+m[1]))*Math.pow(-b,pe);rows.push([F(b)+'^'+$('pe').value.trim(),isFinite(v)?F(v):'—（沒有實數解）','t'])}
  const lb=$('lb').value.trim().toLowerCase()=='e'?Math.E:ex($('lb').value),lx=ex($('lx').value);
  if(isFinite(lb)&&isFinite(lx)&&lb>0&&lb!=1&&lx>0)rows.push(['log'+($('lb').value.trim().toLowerCase()=='e'?'e':F(lb))+'('+F(lx)+')',F(Math.log(lx)/Math.log(lb)),'t']);
  const r0=rows.length?String(rows[0][1]):'—';return big(L.res,r0.startsWith('—')?'—':r0,r0.startsWith('—（')?'在實數範圍內沒有答案':'')+kv(rows)}'''

R=lambda *a:list(a)
ex_sq=[R('√12','√(4 × 3)','2√3','3.4641'),R('√18','√(9 × 2)','3√2','4.2426'),R('√48','√(16 × 3)','4√3','6.9282'),
       R('√50','√(25 × 2)','5√2','7.0711'),R('√72','√(36 × 2)','6√2','8.4853'),R('√200','√(100 × 2)','10√2','14.1421')]
ex_mix=[R('立方根','∛64','4 × 4 × 4 = 64','4'),R('四次方根','⁴√81','3 × 3 × 3 × 3 = 81','3'),
        R('分數指數','8^(2/3)','(∛8)² = 2²','4'),R('分數指數','16^(3/4)','(⁴√16)³ = 2³','8'),
        R('負指數','2^(−3)','1 ÷ 2³ = 1 ÷ 8','0.125'),R('對數','log₂1024','2¹⁰ = 1024','10'),
        R('對數','log₃81','3⁴ = 81','4'),R('常用對數','log 1000','10³ = 1000','3')]

FAQ=[
("根號怎麼化簡？","找出根號裡最大的完全平方數，把它開出來放到根號外面。例：72 = 36 × 2，√36 = 6，所以 √72 = 6√2（約 8.4853）。"),
("√2 等於多少？","√2 ≈ 1.4142。小數會一直寫下去而且不循環，所以它是無理數。考試要「最簡根式」時，答案寫 6√2，不寫 8.49。"),
("分數指數 8^(2/3) 是什麼意思？","分母是根指數，分子是次方。8^(2/3) = (∛8)² = 2² = 4。在計算機的指數欄輸入 2/3 即可。"),
("負指數怎麼算？","取倒數：2^(−3) = 1 ÷ 2³ = 1 ÷ 8 = 0.125。負指數不會讓答案變成負數。"),
("負數可以開根號嗎？","平方根不行（在實數範圍內），因為任何數平方後都不是負數。奇數次方根可以：∛(−8) = −2，因為 (−2)³ = −8。"),
("對數是什麼？用白話說明","對數在問：底數要幾次方才會等於這個數？log₂8 = 3，因為 2³ = 8。log 1000 = 3，因為 10³ = 1000（沒寫底數就是以 10 為底的常用對數）。"),
("任何數的 0 次方是多少？","都是 1（0⁰ 除外，沒有定義）。例如 5⁰ = 1。原因：2³ ÷ 2³ = 2³⁻³ = 2⁰，而 8 ÷ 8 = 1。"),
]

art='''<h2 id="ex">根式化簡範例</h2>
<div id="examples">'''+table(['根號','拆成','最簡根式','小數（約）'],ex_sq)+'''</div>
<p class="note">四捨五入到小數第 4 位。所有答案都由本計算機算出。</p>
<h2 id="more">更多範例：次方根、次方與對數</h2>
'''+table(['種類','算式','為什麼','答案'],ex_mix)+'''
<h2 id="step">一步一步算</h2>
<ul><li><b>√72。</b>72 = 36 × 2。因為 √36 = 6，所以答案是 <b>6√2</b>。換成小數：6 × 1.4142 ≈ 8.4853。</li>
<li><b>∛27。</b>哪個數自己乘 3 次等於 27？3 × 3 × 3 = 27，答案是 <b>3</b>。</li>
<li><b>8^(2/3)。</b>先算 8 的立方根，得 2；再平方：2² = <b>4</b>。</li>
<li><b>log₂8。</b>2 要乘幾次才會得到 8？2 × 2 × 2 = 8，共 3 次，答案是 <b>3</b>。</li></ul>
<h2 id="how">原理（簡單說明）</h2>
<ul><li><b>次方</b>：一個數自己連乘幾次。2¹⁰ = 2 × 2 × … × 2（10 個）= 1024。大的數叫<b>底數</b>，右上角的小數字叫<b>指數</b>。</li>
<li><b>根號</b>：次方的反運算。√9 = 3，因為 3² = 9。根號左上角的小數字叫<b>根指數</b>：2 是平方根（通常不寫），3 是立方根。</li>
<li><b>完全平方數</b>：一個整數乘自己，例如 4、9、16、25、36、49、64、81、100。背起來化簡會快很多。</li>
<li><b>化簡</b>：把最大的完全平方數開到外面：√(a² × b) = a√b。</li>
<li><b>分數指數</b>：x^(m/n) = (ⁿ√x)^m，分母就是根指數。</li>
<li><b>對數</b>：log<sub>b</sub>x = y 代表 b^y = x。計算機用 log x ÷ log b 計算，所以任何底數都能算（換底公式）。</li></ul>
<h2 id="mistake">常見錯誤</h2>
<ul><li><b>√(a + b) 不等於 √a + √b。</b>√(9 + 16) = √25 = 5，但 √9 + √16 = 3 + 4 = 7。</li>
<li><b>沒開到最大的平方數。</b>√72 = 2√18 雖然沒錯，但 18 裡還有 9，最簡根式是 6√2。</li>
<li><b>−3² 和 (−3)² 搞混。</b>−3² = −9，(−3)² = 9。要算負數的次方，請在「底數」欄輸入 −3。</li>
<li><b>對數的真數要大於 0。</b>log₂0 和 log₂(−4) 都沒有答案，底數也不能是 1。</li></ul>
<h2 id="faq" style="margin-top:22px">常見問題</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">2026 年 12 月 4 日檢查。範例用本計算機的公式計算，並以手算核對。只顯示實數範圍內的答案（不含虛數）。</p>'''

out=build(P,'平方根與次方計算機－根號化簡、立方根、分數指數、對數',
 '根號化簡（√72 = 6√2）、立方根、分數指數與負指數、對數一次算好，附逐步範例與常見錯誤說明。',
 art,FAQ,form=form,calc=calc)
add_top(out,[('作者','Hong Life 計算機'),('檢查日期','2026 年 12 月 4 日'),('方法','本計算機的公式')],
 [('form','計算機'),('ex','根式化簡範例'),('more','次方與對數範例'),('step','一步一步算'),('how','原理'),('mistake','常見錯誤'),('faq','常見問題')],'本頁目錄',('#examples','tw'))
print(out)
