"""JP: 和暦⇄西暦 変換 + 年齢早見表（2026・2027年）。
元号の開始日（2026-12-18 確認）:
  令和 2019-05-01（元号を改める政令 平成31年政令第143号、内閣府）、平成 1989-01-08（国立公文書館・昭和64年政令第1号）、
  昭和 1926-12-25・大正 1912-07-30（国立天文台 暦Wiki「元号」の詔書欄）、明治 = 慶応4年を明治元年とする（同、1868年）。
  改暦: 明治5年12月3日を明治6年1月1日とした（国立天文台 暦Wiki「明治改暦」）。
  年齢: 年齢計算ニ関スル法律（誕生日の前日の終了で加齢）・4月1日生まれの学年（文部科学省）。干支: 六十干支（国立国会図書館「日本の暦」）＋（西暦−4）の余り。
テンプレート: /jp/nissu-keisan.html。出力: overlay/jp/wareki-seireki.html"""
import datetime as dt
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from enrich_lib import ORIG, OUT, TBL_CSS, TOP_CSS, table, faq_html

PATH = '/jp/wareki-seireki.html'
URL = 'https://honglifecalc.com' + PATH
TITLE = '和暦 西暦 変換・早見表｜年齢早見表2027・2026（令和・平成・昭和）'
H1 = '和暦・西暦 変換と年齢早見表（2026・2027年）'
DESC = ('令和＝西暦−2018（2027年は令和9年）、平成＝西暦−1988、昭和＝西暦−1925。和暦と西暦を相互に変換し、'
        '満年齢・数え年・干支・早生まれの学年まで表示。1926〜2027年の年齢早見表つき。')
DATE_JA = '2026年12月18日'

# ---- Python 版の計算（ページの JS と同じ規則。記事の数字はすべてここから出す）----
ERAS = [('明治', 'M', 1868, 1, 1, 45), ('大正', 'T', 1912, 7, 30, 15), ('昭和', 'S', 1926, 12, 25, 64),
        ('平成', 'H', 1989, 1, 8, 31), ('令和', 'R', 2019, 5, 1, None)]
STEM = '甲乙丙丁戊己庚辛壬癸'
BR = '子丑寅卯辰巳午未申酉戌亥'
STEM_Y = ['きのえ', 'きのと', 'ひのえ', 'ひのと', 'つちのえ', 'つちのと', 'かのえ', 'かのと', 'みずのえ', 'みずのと']
BR_Y = ['ね', 'うし', 'とら', 'う', 'たつ', 'み', 'うま', 'ひつじ', 'さる', 'とり', 'いぬ', 'い']
ANIMAL = ['子（ねずみ）', '丑（うし）', '寅（とら）', '卯（うさぎ）', '辰（たつ）', '巳（へび）', '午（うま）', '未（ひつじ）', '申（さる）', '酉（とり）', '戌（いぬ）', '亥（いのしし）']


def nen(n):
    return '元年' if n == 1 else f'{n}年'


def eras_of_year(y):
    """その西暦年にかかる元号（改元の年は2つ）"""
    out = []
    for i, (name, ab, sy, sm, sd, mx) in enumerate(ERAS):
        ny = ERAS[i + 1][2] if i + 1 < len(ERAS) else 9999
        if sy <= y <= ny:
            if y == ny and i + 1 < len(ERAS):
                # 次の元号が y 年の途中から始まる → この元号も y 年の前半に存在
                pass
            out.append(name + nen(y - sy + 1))
    return out


def era_of_date(y, m, d):
    cur = None
    for name, ab, sy, sm, sd, mx in ERAS:
        if (y, m, d) >= (sy, sm, sd):
            cur = (name, y - sy + 1)
    return cur


def to_seireki(era, n):
    for name, ab, sy, sm, sd, mx in ERAS:
        if name == era:
            return sy + n - 1


def eto(y):
    return STEM[(y - 4) % 10] + BR[(y - 4) % 12]


def eto_yomi(y):
    return STEM_Y[(y - 4) % 10] + BR_Y[(y - 4) % 12]


def school_in(y, m, d):
    """小学校入学年（4月）。1/1〜4/1 生まれは早生まれ"""
    return y + 6 if (m, d) <= (4, 1) else y + 7


# 年齢早見表の検算
assert to_seireki('令和', 9) == 2027 and to_seireki('平成', 1) == 1989 and to_seireki('昭和', 64) == 1989
assert eto(2026) == '丙午' and eto(1984) == '甲子' and eto(2027) == '丁未'
assert era_of_date(1989, 1, 7) == ('昭和', 64) and era_of_date(1989, 1, 8) == ('平成', 1)
assert era_of_date(2019, 4, 30) == ('平成', 31) and era_of_date(2019, 5, 1) == ('令和', 1)
assert school_in(2019, 4, 1) == 2025 and school_in(2019, 4, 2) == 2026
assert eras_of_year(1989) == ['昭和64年', '平成元年'] and eras_of_year(1926) == ['大正15年', '昭和元年']

CSS = '''<style id="wk-css">
.f small{display:block;color:var(--muted,#5B6B82);font-size:12.5px;margin-top:4px}
.app>#form,.app>#out{min-width:0;max-width:100%}
.wk-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px}.wk-row .f{min-width:0}
.wk-q{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 2px}
.wk-q button{font:inherit;font-size:13px;border:1px solid var(--line,#E3E7EE);background:#fff;border-radius:999px;padding:5px 11px;cursor:pointer;color:inherit}
.wk-q button:hover{border-color:#B8862B}
.wk-alt{font-size:14px;margin:6px 0 10px;color:#3a3a3c}
.wk-warn{background:#FFF8E6;border:1px solid #F0DDA8;border-radius:10px;padding:8px 11px;font-size:13.5px;margin:8px 0}
.wk-sch{width:100%;border-collapse:collapse;font-size:13.5px;margin-top:8px}.wk-sch th,.wk-sch td{padding:6px 5px;border-bottom:1px solid var(--line,#E3E7EE);text-align:left}
.help table.hy{width:100%;border-collapse:collapse;font-size:13.5px}.help table.hy th,.help table.hy td{padding:5px 6px;border-bottom:1px solid var(--line,#E3E7EE);text-align:left;white-space:nowrap}.help table.hy td:nth-child(2){white-space:normal}
.help table.hy thead th{position:sticky;top:0;background:#F7F8FB}.help table.hy tr.ch td{background:#FBF5E8}.help table.hy tr.now td{font-weight:700}
.help .hy-wrap{max-height:560px;overflow:auto;border:1px solid var(--line,#E3E7EE);border-radius:10px}
.help .hy-jump{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}.help .hy-jump a{font-size:13px;border:1px solid var(--line,#E3E7EE);border-radius:999px;padding:3px 10px;text-decoration:none}
@media(max-width:600px){.wk-row{grid-template-columns:minmax(0,1fr)}.help table.hy{font-size:12.5px}.help table.hy th,.help table.hy td{padding:5px 4px}}
</style>'''

ERA_OPTS = ''.join(f'<option value="{v}"{" selected" if v == "昭和" else ""}>{v}</option>' for v in ['西暦', '令和', '平成', '昭和', '大正', '明治'])
MO = '<option value="">—</option>' + ''.join(f'<option value="{i}">{i}月</option>' for i in range(1, 13))
DY = '<option value="">—</option>' + ''.join(f'<option value="{i}">{i}日</option>' for i in range(1, 32))
FORM = f'''<form class="card" id="form" onsubmit="return false"><h2>年（生年）を入力</h2>
<div class="wk-row"><label class="f"><span>暦</span><select id="era">{ERA_OPTS}</select></label>
<label class="f"><span>年</span><input id="yr" inputmode="numeric" value="50" autocomplete="off"><small>「元」や全角数字でも入力できます。</small></label></div>
<div class="wk-row"><label class="f"><span>月（わかれば）</span><select id="mo">{MO}</select></label>
<label class="f"><span>日（わかれば）</span><select id="dy">{DY}</select></label></div>
<small style="display:block;color:var(--muted,#5B6B82);font-size:12.5px">月日を入れると、改元の年の元号・今日の満年齢・早生まれと学年（入学・卒業年）もわかります。</small>
<div class="wk-q" aria-label="よく使う年"><button type="button" data-e="西暦" data-y="2027">2027年</button><button type="button" data-e="西暦" data-y="2026">2026年</button><button type="button" data-e="令和" data-y="1">令和元年</button><button type="button" data-e="平成" data-y="1">平成元年</button><button type="button" data-e="昭和" data-y="64">昭和64年</button><button type="button" data-e="令和" data-y="31">令和31年</button></div>
</form><section class="card" id="out" aria-live="polite"></section>'''

JS = r'''<script>
(function(){'use strict';
const $=id=>document.getElementById(id);
const kv=rows=>'<div class="kv">'+rows.map(r=>'<div>'+r[0]+'</div><div>'+r[1]+'</div>').join('')+'</div>';
const big=(l,v,s)=>'<div class="big"><span>'+l+'</span><b>'+v+'</b>'+(s?'<em>'+s+'</em>':'')+'</div>';
// [元号, 開始年, 月, 日, 最終年]
const ERAS=[['明治',1868,1,1,45],['大正',1912,7,30,15],['昭和',1926,12,25,64],['平成',1989,1,8,31],['令和',2019,5,1,0]];
const STEM='甲乙丙丁戊己庚辛壬癸',BR='子丑寅卯辰巳午未申酉戌亥';
const SY=['きのえ','きのと','ひのえ','ひのと','つちのえ','つちのと','かのえ','かのと','みずのえ','みずのと'],BY=['ね','うし','とら','う','たつ','み','うま','ひつじ','さる','とり','いぬ','い'];
const AN=['ねずみ','うし','とら','うさぎ','たつ','へび','うま','ひつじ','さる','とり','いぬ','いのしし'];
const nen=n=>n===1?'元年':n+'年';
const md=(a,b,c,d)=>a*100+b<c*100+d?-1:a*100+b>c*100+d?1:0;
function erasOfYear(y){const o=[];ERAS.forEach((e,i)=>{const ny=i+1<ERAS.length?ERAS[i+1][1]:9999;if(e[1]<=y&&y<=ny)o.push(e[0]+nen(y-e[1]+1))});return o}
function eraOfDate(y,m,d){let c=null;ERAS.forEach(e=>{if(y>e[1]||(y===e[1]&&md(m,d,e[2],e[3])>=0))c=[e[0],y-e[1]+1]});return c}
function jst(){const n=new Date(Date.now()+9*3600e3);return{y:n.getUTCFullYear(),m:n.getUTCMonth()+1,d:n.getUTCDate()}}
function parseYr(s){s=String(s).replace(/[０-９]/g,c=>String.fromCharCode(c.charCodeAt(0)-65248)).replace(/\s/g,'');if(/^元(年)?$/.test(s))return 1;s=s.replace(/年$/,'');return /^\d{1,7}$/.test(s)?parseInt(s,10):NaN}
function run(){const era=$('era').value,n=parseYr($('yr').value),m=+$('mo').value||0,dd=+$('dy').value||0,T=jst();
 if(!isFinite(n)||n<1){$('out').innerHTML=big('西暦・和暦','—','年を数字で入力してください');return}
 let y,warn='';const old=x=>x<1873;
 if(era==='西暦'){y=n}else{const e=ERAS.find(x=>x[0]===era);y=e[1]+n-1;if(e[4]&&n>e[4])warn=era+'は'+e[4]+'年までです（'+era+n+'年という年はありません。計算上は西暦'+y+'年にあたります）。'}
 if(y<1868||y>2100){$('out').innerHTML=big('西暦・和暦','—','1868〜2100年の範囲で入力してください');return}
 const list=erasOfYear(y);
 if(old(y)){// 明治5年まで：旧暦なので月日は換算しない
  const lab=list[0];let h=big(era==='西暦'?'和暦':'西暦',era==='西暦'?lab:y+'年',era==='西暦'?'西暦 '+y+'年':'= '+lab);
  let w='明治5年までは旧暦（太陰太陽暦）です。旧暦の明治5年12月3日が明治6年1月1日（1873年1月1日）になったので、明治5年以前は西暦の年だけを表示し、月日は換算しません。';
  if(y===1872&&m===12&&dd>=3&&era!=='西暦')w='明治5年12月3日〜31日という日はありません（明治5年12月3日が1873年1月1日になりました）。'+w;
  if(warn)w=warn+' '+w;h+='<div class="wk-warn">'+w+'</div>';
  const st=(y-4)%10,br=(y-4)%12;h+=kv([['干支（えと）',STEM[st]+BR[br]+'（'+SY[st]+BY[br]+'）・'+AN[br]+'年'],[T.y+'年の満年齢',(T.y-y)+'歳（誕生日前は'+(T.y-y-1)+'歳）']]);
  $('out').innerHTML=h;return}
 const okDate=m&&dd&&new Date(Date.UTC(y,m-1,dd)).getUTCDate()===dd;
 let head,sub='';
 if(okDate){const c=eraOfDate(y,m,dd);head=(c?c[0]+nen(c[1]):'')+m+'月'+dd+'日';sub='西暦 '+y+'年'+m+'月'+dd+'日';
  if(era!=='西暦'&&c&&c[0]!==era)warn=era+nen(n)+m+'月'+dd+'日という日はありません（'+head+'）。'}
 else{head=era==='西暦'?list.join(' ／ '):era+nen(n);sub='西暦 '+y+'年'+(era==='西暦'?'':' ／ '+list.join('・'))}
 let h=big(era==='西暦'?'和暦':'西暦',era==='西暦'?head:(okDate?y+'年'+m+'月'+dd+'日':y+'年'),era==='西暦'?sub:(okDate?head:'= '+list.join(' ／ ')));
 if(list.length>1&&!okDate){const e=ERAS.find(x=>x[1]===y);h+='<p class="wk-alt">'+y+'年は改元の年です：<b>'+e[2]+'月'+e[3]+'日から'+e[0]+'元年</b>、それより前は'+list[0]+'。月日を入れると1つに決まります。</p>'}
 if(m&&dd&&!okDate)warn+=(warn?' ':'')+y+'年'+m+'月'+dd+'日という日付はありません。';
 if(warn)h+='<div class="wk-warn">'+warn+'</div>';
 const st=(y-4)%10,br=(y-4)%12,a1=T.y,a2=T.y+1,NB='—（まだ生まれていない）';
 const ag=a=>y>a?NB:(a-y)+'歳（誕生日前は'+(a===y?'まだ生まれていない':(a-y-1)+'歳')+'）';
 const rows=[['干支（えと）',STEM[st]+BR[br]+'（'+SY[st]+BY[br]+'）・'+AN[br]+'年']];
 if(y<=a2){rows.push([a1+'年の満年齢',ag(a1)]);rows.push([a2+'年の満年齢',ag(a2)]);
  rows.push(['数え年',(y<=a1?a1+'年 '+(a1-y+1)+'歳 ／ ':'')+a2+'年 '+(a2-y+1)+'歳'])}
 if(okDate){const b=(T.y*1e4+T.m*100+T.d)-(y*1e4+m*100+dd);rows.push(['今日（'+T.y+'/'+T.m+'/'+T.d+'）の満年齢',b>=0?'<b>'+Math.floor(b/1e4)+'歳</b>':NB]);
  if(y<1941){h+=kv(rows)+'<p class="wk-alt">学制が現在と異なるため、早生まれ・学年・入学卒業年は表示しません。</p>';$('out').innerHTML=h;return}
  const haya=md(m,dd,4,1)<=0,s=haya?y+6:y+7;
  if(y===1941&&haya){h+=kv(rows)+'<p class="wk-alt">学制が現在と異なるため、早生まれ・学年・入学卒業年は表示しません。</p>';$('out').innerHTML=h;return}
  rows.push(['早生まれ',haya?'<b>はい</b>（1月1日〜4月1日生まれ）':'いいえ（4月2日〜12月31日生まれ）']);
  rows.push(['同じ学年の生まれ',(haya?y-1:y)+'年4月2日〜'+(haya?y:y+1)+'年4月1日']);
  h+=kv(rows);
  const E=x=>{const c=eraOfDate(x,4,1);return c?'（'+c[0]+nen(c[1])+'）':''},F=x=>{const c=eraOfDate(x,3,31);return c?'（'+c[0]+nen(c[1])+'）':''};
  h+='<table class="wk-sch"><thead><tr><th>学校</th><th>入学（4月）</th><th>卒業（3月）</th></tr></thead><tbody>'
   +[['小学校',s,s+6],['中学校',s+6,s+9],['高校',s+9,s+12],['大学（4年制）',s+12,s+16]].map(r=>'<tr><td>'+r[0]+'</td><td>'+r[1]+'年'+E(r[1])+'</td><td>'+r[2]+'年'+F(r[2])+'</td></tr>').join('')+'</tbody></table>'
   +'<p class="f"><small>浪人・留年・飛び級がない場合。履歴書の学歴欄の目安です。</small></p>'}
 else h+=kv(rows);
 $('out').innerHTML=h}
document.querySelectorAll('.wk-q button').forEach(b=>b.addEventListener('click',()=>{$('era').value=b.dataset.e;$('yr').value=b.dataset.y;$('mo').value='';$('dy').value='';run()}));
$('form').addEventListener('input',run);$('form').addEventListener('change',run);run();
})();
</script>'''


# ---- 記事用の表 ----
def hy_table():
    rows = []
    for y in range(1926, 2028):
        w = '／'.join(eras_of_year(y))
        cls = ' class="ch"' if len(eras_of_year(y)) > 1 else (' class="now"' if y in (2026, 2027) else '')
        a26 = f'{2026 - y}歳' if y <= 2026 else '—'
        a27 = f'{2027 - y}歳'
        rows.append(f'<tr id="y{y}"{cls}><td>{y}年</td><td>{w}</td><td>{eto(y)}</td><td>{a26}</td><td>{a27}</td></tr>')
    head = '<tr><th>西暦</th><th>和暦</th><th>干支</th><th>満年齢<br>2026年</th><th>満年齢<br>2027年</th></tr>'
    return '<div class="hy-wrap"><table class="hy"><thead>' + head + '</thead><tbody>' + ''.join(rows) + '</tbody></table></div>'


def reiwa_table():
    rows = []
    for n in range(1, 32):
        y = 2018 + n
        rows.append([f'令和{nen(n)}', f'{y}年', eto(y)])
    # 3列×31行 → 2段組にせず通常の表
    return table(['令和', '西暦', '干支'], rows)


def check_ages():
    # 計算例の数字（Python で計算）
    ex = {}
    ex['s50'] = to_seireki('昭和', 50)
    ex['h12'] = to_seireki('平成', 12)
    return ex


EX = check_ages()
assert EX['s50'] == 1975 and EX['h12'] == 2000
assert eto(1975) == '乙卯' and eto(2000) == '庚辰' and eto(1989) == '己巳' and eto(2019) == '己亥'
assert school_in(2000, 4, 1) == 2006 and school_in(2000, 4, 2) == 2007

FAQ = [
 ('令和は西暦何年からですか？',
  '令和元年は<b>2019年5月1日</b>から始まりました。2019年は1月1日〜4月30日が平成31年、5月1日〜12月31日が令和元年です。'),
 ('2027年は令和何年ですか？2026年は？',
  '2027年は<b>令和9年</b>、2026年は令和8年です。西暦から2018を引くと令和の年数になります（2027−2018＝9）。'),
 ('令和を西暦に直す計算方法と覚え方は？',
  '令和の年数に<b>2018</b>を足します。令和4年なら4＋2018＝2022年。「令和は18を足して20を付ける」（令和4年→4＋18＝22→2022年）と覚えると暗算できます。'),
 ('令和31年は西暦何年ですか？',
  '令和31年は<b>2049年</b>です（31＋2018）。元号は代替わりがあったときだけ改めると元号法で決まっているため、未来の年は「このまま令和が続いた場合」の換算です。'),
 ('平成・昭和を西暦に直すには？',
  '平成は年数に<b>1988</b>、昭和は<b>1925</b>、大正は1911、明治は1867を足します。昭和50年＝50＋1925＝1975年、平成12年＝12＋1988＝2000年です。'),
 ('昭和64年と平成元年はどちらも1989年ですか？',
  'はい。1989年1月1日〜1月7日が昭和64年、<b>1月8日</b>から平成元年です。昭和64年はわずか7日間でした。'),
 ('年齢早見表の満年齢はいつの時点ですか？',
  'その年の誕生日を迎えた後の年齢です。誕生日がまだ来ていなければ1歳引いてください。たとえば1990年生まれは、2027年の誕生日以降は37歳、それまでは36歳です。'),
 ('数え年はどう計算しますか？',
  '生まれた年を1歳とし、元日（1月1日）が来るたびに1歳加えます。式にすると「その年 − 生まれ年 ＋ 1」です。1990年生まれなら2027年の数え年は38歳です。厄年や七五三で使われることがあります。'),
 ('4月1日生まれはなぜ早生まれなのですか？',
  '法律上、年齢は誕生日の前日が終わる時点で1つ増えます。4月1日生まれは3月31日に6歳になるため、その年の4月に小学校へ入学し、4月2日生まれより1学年上になります（文部科学省の説明）。'),
 ('干支は1月1日で変わりますか？',
  'このページと年賀状などの一般的な使い方では、西暦の年（1月1日〜12月31日）で干支を決めています。四柱推命など占いの流派によっては立春で区切ることもあります。'),
 ('書類に「元年」と「1年」どちらを書けばいいですか？',
  '一般的には「元年」と書きます。ただしシステムの入力欄などで数字しか入らない場合は「1」と入れるよう指示されていることが多いので、その書類の記入例に合わせてください。'),
]

SRC = (f'<p class="note">出典（{DATE_JA}確認）：'
       '<a href="https://www.cao.go.jp/others/soumu/gengou/index.html" rel="nofollow">内閣府「新元号『令和』について」（元号を改める政令 平成31年政令第143号）</a>；'
       '<a href="https://www.japaneselawtranslation.go.jp/ja/laws/view/4844" rel="nofollow">元号法（昭和54年法律第43号）</a>；'
       '<a href="https://www.archives.go.jp/naj_news/16/anohi.html" rel="nofollow">国立公文書館「1月8日 平成が始まった日」</a>；'
       '<a href="https://eco.mtk.nao.ac.jp/koyomi/wiki/CEF2BBCB2FB8B5B9E6.html" rel="nofollow">国立天文台 暦Wiki「元号」</a>；'
       '<a href="https://eco.mtk.nao.ac.jp/koyomi/wiki/CEF2BBCB2FC6FCCBDCA4CECEF12F6.CCC0BCA3B0DDBFB7A4C8C2C0CDDBCEF1.html" rel="nofollow">国立天文台 暦Wiki「明治改暦と太陽暦」</a>；'
       '<a href="https://eco.mtk.nao.ac.jp/koyomi/wiki/CDD7C1C72F1C7AFA4C8A4CFA1A92FC7AFCEF0.html" rel="nofollow">国立天文台 暦Wiki「数え年と満年齢」</a>；'
       '<a href="https://www.mext.go.jp/a_menu/shotou/shugaku/detail/1422233.htm" rel="nofollow">文部科学省「4月1日生まれの児童生徒の学年について」</a>；'
       '<a href="https://www.ndl.go.jp/koyomi/chapter3/s1.html" rel="nofollow">国立国会図書館「日本の暦」干支</a>'
       '。'
       '早見表と計算例は、上のツールと同じ規則で計算しました。関連：<a href="/jp/age-calculator.html">満年齢計算</a>・<a href="/jp/nissu-keisan.html">日数計算</a>。</p>')

ANS = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       '<b>結論：</b>西暦を和暦にするには<b>令和＝西暦−2018</b>、平成＝西暦−1988、昭和＝西暦−1925。2027年は<b>令和9年</b>、2026年は令和8年です。'
       '令和は2019年5月1日、平成は1989年1月8日、昭和は1926年12月25日に始まったので、改元の年は月日によって元号が変わります。</p>')

ART = ANS + '''
<h2 id="keisan">和暦と西暦の変換：計算方法は「足す・引く」だけ</h2>
<p>和暦（元号の年）と西暦は、元号ごとに決まった数を足し引きすれば変換できます。まず数字の例から見てください。</p>
''' + table(['元号', '和暦 → 西暦', '西暦 → 和暦', '例'], [
    ['令和', '年数 ＋ 2018', '西暦 − 2018', '令和9年 ＝ 9＋2018 ＝ <b>2027年</b>'],
    ['平成', '年数 ＋ 1988', '西暦 − 1988', '平成12年 ＝ 12＋1988 ＝ 2000年'],
    ['昭和', '年数 ＋ 1925', '西暦 − 1925', '昭和50年 ＝ 50＋1925 ＝ 1975年'],
    ['大正', '年数 ＋ 1911', '西暦 − 1911', '大正12年 ＝ 12＋1911 ＝ 1923年'],
    ['明治', '年数 ＋ 1867', '西暦 − 1867', '明治33年 ＝ 33＋1867 ＝ 1900年'],
]) + '''
<p>足す数は「その元号が始まった西暦年 − 1」です。令和は2019年に始まったので2019−1＝2018。元年（1年目）が2019年になるように、1つ手前の年を足しているわけです。</p>
<h3 id="oboekata">令和・平成・昭和の覚え方（暗算のコツ）</h3>
<ul><li><b>令和</b>：年数に18を足して頭に「20」。令和8年→8＋18＝26→<b>2026年</b>。逆に2030年なら30−18＝令和12年。</li>
<li><b>平成</b>：年数に88を足す。平成7年→7＋88＝95→1995年。平成12年以降は年数から12を引いて頭に「20」（平成20年→08→2008年）。</li>
<li><b>昭和</b>：年数に25を足して頭に「19」。昭和50年→75→1975年。西暦の下2桁から25を引けば昭和になります（1980年→80−25＝昭和55年）。</li></ul>
<p>役所の窓口や病院の問診票で生年を和暦で書くとき、この3つを覚えておけばほとんど困りません。迷ったら上の変換ツールで確認してください。</p>

<h2 id="kaigen">元号が変わった日と「元年」</h2>
<p>元号は年の途中で変わります。そのため改元の年は、1つの西暦年に2つの元号が存在します。これが和暦・西暦の変換で一番まちがえやすいところです。</p>
''' + table(['元号', '始まった日（西暦）', '前の元号の最後の年', '根拠'], [
    ['令和', '<b>2019年5月1日</b>', '平成31年（1月1日〜4月30日）', '元号を改める政令（平成31年政令第143号）'],
    ['平成', '<b>1989年1月8日</b>', '昭和64年（1月1日〜1月7日）', '元号を改める政令（昭和64年政令第1号）'],
    ['昭和', '<b>1926年12月25日</b>', '大正15年（1月1日〜12月24日）', '改元の詔書'],
    ['大正', '<b>1912年7月30日</b>', '明治45年（1月1日〜7月29日）', '改元の詔書'],
    ['明治', '1868年（慶応4年を明治元年とする）', '—', '明治改元の詔'],
]) + '''
<p>「元年」は元号の1年目のことで、「1年」とは書かずに「元年」と書くのが一般的です。昭和元年は1926年12月25日から31日までのわずか<b>7日間</b>、昭和64年も1989年1月1日から7日までの7日間しかありません。この2つの年に生まれた人や、その年の書類を扱うときは、必ず月日まで確認してください。</p>
<p>明治は少し事情が違います。明治改元の詔は旧暦の9月8日に出されましたが、「慶応4年を明治元年とする」とされ、その年の初めまでさかのぼって明治元年になりました。天皇一代につき元号を1つとする「一世一元」もこのとき始まり、現在は昭和54年の元号法が「元号は政令で定める」「皇位の継承があった場合に限り改める」と定めています。</p>
<h3 id="kyureki">明治5年までは旧暦：月日はそのまま西暦にならない</h3>
<p>日本が今の太陽暦（グレゴリオ暦）に切り替えたのは明治6年です。旧暦の<b>明治5年12月3日を明治6年1月1日</b>とし、明治5年12月はわずか2日で終わりました。つまり明治元年〜5年の「○月○日」は旧暦（太陰太陽暦）の日付で、西暦の同じ月日とは一致しません。年だけの対応（明治元年＝1868年）は一般にこの表のとおりに扱いますが、明治初めの戸籍や古文書の月日を正確に西暦へ直したいときは、国立天文台などの旧暦換算表を使ってください。</p>

<h2 id="hayami">年齢早見表 2026年・2027年（満年齢・干支つき）</h2>
<p>1926年（昭和元年）から2027年（令和9年）までの和暦・西暦の対比表です。満年齢は<b>その年の誕生日を迎えた後</b>の年齢で、誕生日前なら1歳引きます。数え年はこの表の満年齢に1を足した数です（誕生日の前後に関係なく、その年の数え年は「満年齢（誕生日後）＋1」）。色のついた行は改元の年です。</p>
<div class="hy-jump"><a href="#y1926">昭和元年〜</a><a href="#y1950">1950年〜</a><a href="#y1970">1970年〜</a><a href="#y1989">平成元年〜</a><a href="#y2000">2000年〜</a><a href="#y2019">令和元年〜</a></div>
''' + hy_table() + '''
<p>この表は印刷しても使えるように、PDFではなくそのままのテキストで載せています。ブラウザの印刷機能でPDFに保存すれば、無料の年齢早見表として手元に置けます。「何年生まれが何歳か」をもっと細かく（何歳何ヶ月まで）知りたいときは、上のツールで月日を入れるか、<a href="/jp/age-calculator.html">満年齢計算</a>を使ってください。</p>

<h3 id="reiwa">令和 西暦 早見表（令和元年〜31年）</h3>
<p>未来の年も「令和○年は西暦何年？」とよく調べられます。契約の満期、ローンの完済年、子どもの卒業年などを和暦で書く書類があるためです。令和が続いた場合の対応表です。</p>
''' + reiwa_table() + '''
<p>元号は皇位の継承があったときだけ改められるので、未来の令和の年数は「改元がなければ」という前提の換算です。改元があった場合も、西暦の年そのものは変わりません。長期の契約書で西暦併記が増えているのはこのためです。</p>

<h2 id="rei">計算例</h2>
<h3>例1：昭和50年生まれは2027年に何歳？</h3>
<p>昭和50年＝50＋1925＝<b>1975年</b>。2027年の満年齢は2027−1975＝<b>52歳</b>（誕生日前は51歳）、2026年は51歳（誕生日前は50歳）。数え年は2027年で53歳です。干支は乙卯（きのとう）、うさぎ年です。</p>
<h3>例2：平成12年4月1日生まれの学年は？</h3>
<p>平成12年＝2000年。4月1日生まれなので<b>早生まれ</b>です。小学校入学は6年後の<b>2006年4月</b>（平成18年）、同じ学年は1999年4月2日〜2000年4月1日生まれ。中学校入学2012年、高校入学2015年、大学入学（浪人なし）は2018年4月です。もし1日遅い4月2日生まれなら、入学はすべて1年後になります。</p>
<h3>例3：1989年1月7日生まれと1月8日生まれ</h3>
<p>1月7日生まれは<b>昭和64年</b>1月7日、1日違いの1月8日生まれは<b>平成元年</b>1月8日です。同じ1989年でも和暦は変わります。干支はどちらも己巳（つちのとみ）で、2027年の満年齢は誕生日後なら38歳です。</p>
<h3>例4：2019年4月20日は令和？平成？</h3>
<p>令和は5月1日からなので、2019年4月20日は<b>平成31年</b>4月20日です。「2019年＝令和元年」と覚えていると間違えやすい例です。2019年5月以降の日付なら令和元年になります。</p>
<h3>例5：令和4年・令和31年は西暦何年？</h3>
<p>令和4年＝4＋2018＝<b>2022年</b>。令和31年＝31＋2018＝<b>2049年</b>です。</p>

<h2 id="nenrei">満年齢と数え年のちがい</h2>
<p><b>満年齢</b>は、生まれた日を0歳とし、誕生日が来るたびに1歳増える数え方です。いま学校、役所、病院など日常で使われている年齢はこちらです。法律（年齢計算ニ関スル法律・明治35年法律第50号）では、年齢は生まれた日から数え、<b>誕生日の前日が終わる時点</b>で1歳増えます。普段の会話では「誕生日に1つ年をとる」で問題ありません。</p>
<p><b>数え年</b>は、生まれた時点で1歳とし、元日を迎えるたびに1歳増える昔の数え方です。12月31日生まれの赤ちゃんは、翌日の元日にもう数え年2歳になります。いまは厄年、七五三、長寿祝い（還暦は満60歳で祝うことが多い）などで残っています。計算は「その年 − 生まれ年 ＋ 1」で、誕生日の前後は関係ありません。</p>
''' + table(['生まれ年', '2027年の満年齢（誕生日後）', '2027年の満年齢（誕生日前）', '2027年の数え年'], [
    ['1957年（昭和32年）', '70歳', '69歳', '71歳'],
    ['1967年（昭和42年）', '60歳', '59歳', '61歳'],
    ['1987年（昭和62年）', '40歳', '39歳', '41歳'],
    ['2007年（平成19年）', '20歳', '19歳', '21歳'],
    ['2020年（令和2年）', '7歳', '6歳', '8歳'],
]) + '''

<h2 id="hayaumare">早生まれと学年：1月1日〜4月1日生まれ</h2>
<p>日本の学年は4月1日に始まり翌年3月31日に終わります（学校教育法施行規則）。子どもは「満6歳に達した日の翌日以後の最初の学年の初め」に小学校へ入ります（学校教育法第17条）。年齢は誕生日の前日の終わりに増えるので、<b>4月1日生まれは3月31日に6歳</b>になり、その年の4月に入学します。これが、1月1日〜4月1日生まれを「早生まれ」と呼び、同じ年の4月2日以降の生まれより1学年上になる理由です。</p>
<p>上のツールで月日まで入れると、早生まれかどうかと、小学校から大学までの入学・卒業年が西暦と和暦で出ます。履歴書の学歴欄を書くときにそのまま使えます。浪人や留年、海外の学校を経た場合は、その年数を足して調整してください。</p>

<h2 id="eto">干支（えと）の出し方</h2>
<p>干支は十干（甲・乙・丙…の10種類）と十二支（子・丑・寅…の12種類）の組み合わせで、60通りで一巡します。60年で生まれ年の干支に戻るのが還暦です。2026年は<b>丙午（ひのえうま）</b>、2027年は<b>丁未（ひのとひつじ）</b>。西暦から計算するときは、西暦から4を引いて10で割った余りで十干（0＝甲、1＝乙、2＝丙…）、12で割った余りで十二支（0＝子、1＝丑…）が決まります。2027なら2023÷10の余り3＝丁、2023÷12の余り7＝未です。</p>

<h2 id="chigai">和暦と西暦のちがい・いつから使われている？</h2>
<p>西暦はキリスト教由来の世界共通の紀年法で、和暦は日本独自の元号による紀年法です。役所の書式や公文書では今も和暦がよく使われ、民間の契約やインターネットのサービスでは西暦が中心です。二つが混在しているので、変換が必要になる場面が多くなります。</p>
<p>明治以降は一世一元で、天皇一代に元号は1つです。昭和54年（1979年）に元号法ができ、附則で「昭和」もこの法律にもとづいて定められたものとされました。平成と令和は、この元号法にもとづく政令で定められています。</p>
<h3 id="shorui">書類に書くときの注意</h3>
<ul><li><b>略号</b>：令和はR、平成はH、昭和はS、大正はT、明治はM。「S50.4.1」は昭和50年4月1日のことです。</li>
<li><b>和暦と西暦を混ぜない</b>：1枚の書類（履歴書など）の中ではどちらかに統一するのが基本です。</li>
<li><b>改元の年の生年月日</b>：1989年1月1日〜7日生まれは昭和64年、2019年1月1日〜4月30日生まれは平成31年です。</li></ul>
''' + faq_html(FAQ, heading='よくある質問').replace('<h2 style="margin-top:22px">よくある質問</h2>', '<h2 id="faq" style="margin-top:22px">よくある質問</h2>') + SRC

TOC = [('form', '和暦⇄西暦 変換ツール'), ('keisan', '計算方法'), ('oboekata', '覚え方'), ('kaigen', '改元の日と元年'), ('hayami', '年齢早見表 2026・2027'),
       ('reiwa', '令和 西暦 早見表'), ('rei', '計算例'), ('nenrei', '満年齢と数え年'), ('hayaumare', '早生まれと学年'), ('eto', '干支'),
       ('chigai', '和暦と西暦のちがい'), ('faq', 'よくある質問')]


def main():
    s = open(os.path.join(ORIG, 'jp/nissu-keisan.html'), encoding='utf-8').read()
    old = 'https://honglifecalc.com/jp/nissu-keisan.html'
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + TITLE, s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + DESC, s, count=1)
    s = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + H1, s, count=1)
    s = s.replace(old, URL)
    assert old not in s
    s = re.sub(r'<meta name="(robots|googlebot)"[^>]*>', '', s)
    s = re.sub(r'<link rel="alternate" hreflang[^>]*>', '', s)
    # テンプレート固有の小さな style（チェックボックス等）を外す
    s = re.sub(r'<style>\.f small\{display:block;color:var\(--muted\);font-size:12\.5px;margin-top:4px\}\.chk.*?</style>\n', '', s, count=1, flags=re.S)
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": H1, "url": URL, "description": DESC,
           "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "inLanguage": "ja-JP", "isAccessibleForFree": True,
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "JPY"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Hong Life", "item": "https://honglifecalc.com/"},
              {"@type": "ListItem", "position": 2, "name": "計算ツール一覧", "item": "https://honglifecalc.com/jp/"},
              {"@type": "ListItem", "position": 3, "name": H1, "item": URL}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in FAQ]}]
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    s = s.replace('</head>', ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)
                  + CSS + TOP_CSS + '</head>', 1)
    s = re.sub(r'<header class="hero">.*?</header>', '<header class="hero"><div class="in"><span class="year">🇯🇵 2027年版 · 年齢早見表つき</span>'
               f'<h1>{H1}</h1><p>令和・平成・昭和・大正・明治と西暦を一発変換。満年齢・数え年・干支・早生まれの学年もわかります。</p></div></header>', s, count=1, flags=re.S)
    s = re.sub(r'<section class="app">.*?</section></section>', lambda m: '<section class="app">' + FORM + '</section>', s, count=1, flags=re.S)
    top = (f'<!--hl:deep--><div class="hl-by"><span>作成 <b>Hong Life 計算ツール</b></span><span>確認日 <b>{DATE_JA}</b></span>'
           '<span>出典 <b>内閣府・国立天文台・文部科学省</b></span></div><details class="card hl-toc" open><summary>目次</summary><ol>'
           + ''.join(f'<li><a href="#{i}">{n}</a></li>' for i, n in TOC) + '</ol></details>')
    s = s.replace('<section class="app">', top + '<section class="app">', 1)
    KEEP = {'2019年5月1日', '1989年1月8日', '1926年12月25日', '1912年7月30日'}
    body = re.sub(r'<b>(.*?)</b>', lambda m: m.group(0) if m.group(1) in KEEP else m.group(1), ART[len(ANS):])
    art = ANS + body
    print('bold in prose:', len(re.findall('<b>', body)))
    s = re.sub(r'<article class="card help">.*?</article>', lambda m: '<article class="card help">' + TBL_CSS + art + '</article>', s, count=1, flags=re.S)
    s = re.sub(r"<script>\n\(function\(\)\{'use strict';.*?</script>", lambda m: JS, s, count=1, flags=re.S)
    s = re.sub(r'<script src="/assets/hl-viz\.js[^"]*" defer></script>', '', s)
    s = s.replace('最終確認：2026年11月', '最終確認：2026年12月')
    s = s.replace('金融商品の勧誘や助言ではありません。', '公的な証明には使えません。')
    assert 'id="era"' in s and 'id="hayami"' in s and 'noindex' not in s and '初日不算入' not in s and 'hl-ans' in s
    out = os.path.join(OUT, PATH.lstrip('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    print(out, len(s))


main()
