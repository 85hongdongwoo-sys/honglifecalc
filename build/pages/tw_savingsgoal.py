import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, faq_html, add_top
import math
P='/tw/savings-goal-calculator.html'
CHK='2026 年 12 月 3 日'

form='''<form class="card" id="form" onsubmit="return false"><h2>輸入資料</h2><label class="f"><span>目標金額（元）</span><input id="T" inputmode="decimal" value="1,000,000"></label><label class="f"><span>目前已有存款（元）</span><input id="C" inputmode="decimal" value="100,000"></label><label class="f"><span>幾年內存到</span><input id="y" inputmode="decimal" value="3"><small>可輸入小數：18 個月 = 1.5 年。</small></label><label class="f"><span>年利率（%）</span><input id="r" inputmode="decimal" value="2"><small>這是範例利率，請改成你帳戶實際的利率；不算利息請填 0。</small></label></form>'''

calc='''function calc(){const T=num('T'),C=num('C'),i=num('r')/1200,n=Math.round(num('y')*12);
 const nt=x=>'NT$'+Math.round(x).toLocaleString('zh-TW');
 const note='<p class="note">假設每月月底存入、利息每月複利、利率不變，未扣利息所得稅與二代健保補充保費。</p>';
 if(n<1)return big(O.need,'–','請輸入至少 1 個月（0.08 年）');
 const g=Math.pow(1+i,n),grow=C*g;
 if(grow>=T)return big('目前存款已經夠了','NT$0','每月不用再存')+kv([['目前存款到期會變成',nt(grow)],['利息',nt(grow-C),'pos'],['月數',n+' 個月']])+note;
 const need=i?(T-grow)*i/(g-1):(T-C)/n,dep=need*n;
 return big(O.need,nt(need),O.per)+kv([['約每週',nt(need*12/52)],[O.tot,nt(dep)],['目前存款',nt(C)],[O.int,nt(Math.max(0,T-C-dep)),'pos'],['月數',n+' 個月']])+note}'''

def need(T,C,y,r):
    i=r/1200;n=round(y*12);g=(1+i)**n
    if C*g>=T: return 0
    return (T-C*g)*i/(g-1) if i else (T-C)/n
nt=lambda x:f"NT${round(x):,}"
rows=[]
for T,y,lab in [(500000,2,'50 萬'),(1000000,3,'100 萬'),(1000000,5,'100 萬'),(3000000,10,'300 萬（買房頭期款）')]:
    a=[need(T,0,y,r) for r in (0,1.5,2)]
    rows.append([lab,f'{y} 年',nt(a[0]),nt(a[1]),nt(a[2]),nt(T-a[2]*y*12)])
D=need(1000000,100000,3,2); Dg=100000*(1+0.02/12)**36
E1=need(1000000,0,3,2); E1i=1000000-E1*36
E5=need(1000000,0,5,2)
H=need(3000000,0,10,2); Hi=3000000-H*120
m2=math.ceil(math.log(1+1000000*(0.02/12)/10000)/math.log(1+0.02/12))
print(rows, round(D), round(Dg), m2)

fig=[['中央銀行重貼現率','年息 2%','央行的政策利率。2026 年 9 月 17 日理監事會決議維持不變。銀行存款利率常跟著它調整。'],
     ['存款保險最高保額','每人在同一家銀行 NT$300 萬','銀行倒閉時，本金加利息最多賠到 300 萬元；新臺幣和外幣存款合併計算。'],
     ['儲蓄投資特別扣除額','每戶每年最多 NT$27 萬','本人、配偶和申報扶養親屬的銀行存款利息，合計 27 萬元以內可全部扣除，等於不用繳所得稅。郵局存簿儲金的免稅利息與分離課稅利息不算在內。'],
     ['二代健保補充保費（利息）','費率 2.11%','單次給付的利息達 20,000 元才扣；未達 20,000 元不扣；單次最多以 1,000 萬元計（2026 年）。']]

FAQ=[
("每月存多少才能存到 100 萬？",f"從 0 元開始、3 年內存到 100 萬：不算利息每月要存 NT$27,778；年利率 2% 每月約 {nt(E1)}。拉長到 5 年，不算利息每月 NT$16,667，年利率 2% 約 {nt(E5)}。"),
("一個月存 1 萬，多久可以存到 100 萬？",f"不算利息要 100 個月，也就是 8 年 4 個月。年利率 2% 時約 {m2} 個月（7 年 9 個月），因為利息幫你多存了一些。"),
("存款保險上限是多少？","每一位存款人在同一家要保銀行，新臺幣加外幣存款的本金和利息，最多保障 NT$300 萬元。錢比較多時，可以分開存在不同銀行。"),
("存款利息要繳稅嗎？","利息算在綜合所得裡，但全家一年的銀行存款利息合計 27 萬元以內，可以用「儲蓄投資特別扣除額」全部扣掉，通常就不用為利息繳稅。例如 1,000 萬元放在年利率 2% 的定存，一年利息約 20 萬元，還在 27 萬元以內。"),
("利息會被扣二代健保補充保費嗎？","會，但只有單次領到的利息達 20,000 元時才扣，費率 2.11%（2026 年）。例如一次領 25,000 元利息，會被扣 NT$528 左右。"),
("想 10 年存到 300 萬買房頭期款，每月要存多少？",f"從 0 元開始，不算利息每月 NT$25,000；年利率 2% 每月約 {nt(H)}，10 年裡利息約幫你存了 {nt(Hi)}。"),
]

art=f'''<h2 id="figures">台灣存錢相關官方數字（2026 年）</h2>
'''+table(['項目','數字','是什麼意思'],fig)+'''
<p class="note">本頁不列各銀行的存款利率，因為每家銀行、每種帳戶都不一樣，而且常常調整。請用你自己帳戶的利率。</p>
<h2 id="ex">每月要存多少？試算範例</h2>
<div id="examples">'''+table(['目標','期間','不算利息，每月','年利率 1.5%，每月','年利率 2%，每月','年利率 2% 的利息'],rows)+f'''</div>
<ul><li>想 <b>2 年存到 50 萬</b>：不算利息每月 NT$20,833，年利率 2% 每月約 NT$20,437。</li>
<li>想 <b>3 年存到 100 萬</b>：年利率 2% 每月約 {nt(E1)}，利息大約幫你存了 {nt(E1i)}。</li>
<li>想 <b>10 年存到 300 萬頭期款</b>：年利率 2% 每月約 {nt(H)}，利息約 {nt(Hi)}，差不多等於 1 年的存款。</li></ul>
<p class="note">以上都從 0 元開始，用本頁計算機的公式試算。1.5% 和 2% 只是範例利率，不是銀行牌告利率。</p>
<h2 id="how">計算機怎麼算？</h2>
<p>先看例子。你想在 3 年內存到 100 萬元，現在已經有 10 萬元，年利率 2%。這 10 萬元放 3 年，會自己長到約 {nt(Dg)}。剩下的差額，每月存 <b>{nt(D)}</b> 就能達成。</p>
<ul><li><b>月利率</b>＝年利率 ÷ 12。年利率 2%，每月約 0.167%。</li>
<li><b>複利</b>：利息也會再生利息。本計算機每月算一次利息。</li>
<li><b>差額</b>＝目標金額 − 目前存款到期時的金額。</li>
<li><b>每月要存</b>＝差額 × i ÷ ((1 + i)<sup>n</sup> − 1)。i 是月利率，n 是月數。</li></ul>
<p>不算利息時就更簡單：（目標金額 − 目前存款）÷ 月數。如果目前存款到期就已經超過目標，每月要存 0 元。</p>
<h2 id="tips">存錢小技巧與常見錯誤</h2>
<ul><li><b>先存再花</b>：發薪日當天就自動轉帳到另一個帳戶，錢就不會不小心花掉。</li>
<li><b>看清楚利率條件</b>：有些高利活存只有一定金額以內、或只在幾個月內有優惠。請填你真正拿得到的利率。</li>
<li><b>一家銀行不要超過 300 萬</b>：超過存款保險上限的部分沒有保障，可以分散到不同銀行。</li>
<li><b>注意單次利息 2 萬元</b>：單次領到的利息達 2 萬元會被扣 2.11% 補充保費，金額大的定存可以考慮按月領息。</li>
<li><b>留一筆緊急預備金</b>：臨時要用錢時，就不必動用存錢目標的帳戶。</li></ul>
'''+faq_html(FAQ,'常見問題').replace('<h2 style="margin-top:22px">','<h2 id="faq" style="margin-top:22px">',1)+f'''
<p class="note">資料來源（查核日期：{CHK}）：<a href="https://www.cbc.gov.tw/tw/cp-302-192864-4319f-1.html" rel="nofollow">中央銀行：理監事聯席會議決議新聞稿（2026 年 9 月 17 日）</a>；<a href="https://www.cdic.gov.tw/main_deposit/faq.aspx?uid=59&amp;pid=59" rel="nofollow">中央存款保險公司：存款保險常見問答</a>；<a href="https://www.etax.nat.gov.tw/etwmain/tax-info/understanding/tax-saving-manual/national/individual-income-tax/k2Jbgrp" rel="nofollow">財政部稅務入口網：綜合所得稅扣除額（儲蓄投資特別扣除額）</a>；<a href="https://www.nhi.gov.tw/ch/dl-10392-b1d1f21fddd64fa6ba3391b3c661db65-1.pdf" rel="nofollow">衛生福利部中央健康保險署：115 年補充保險費資料簡表</a>。範例以本頁計算機公式試算，僅供參考，不構成投資建議。</p>'''

out=build(P,'存錢目標計算機 2026｜每月存多少才能存到 100 萬？',
 '2026 存錢目標試算：輸入目標、已有存款、年數與利率，算出每月要存多少。附 100 萬、300 萬頭期款範例，存款保險 300 萬與利息免稅 27 萬說明。',
 art,FAQ,form=form,calc=calc)
add_top(out,[('作者','Hong Life Calculators'),('查核日期',CHK),('資料來源','中央銀行、中央存款保險、財政部、健保署')],
 [('form','計算器'),('figures','官方數字'),('ex','試算範例'),('how','怎麼算'),('tips','存錢技巧'),('faq','常見問題')],'本頁目錄',('#examples','tw'))
print(out)
