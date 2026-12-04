"""New Chinese (zh) pages for 2027 — retirement age, 2027 holiday planner, 2027 workday calculator.
Built from the /zh/days-between-dates-calculator.html shell (head/brand/footer), written to overlay/.
Facts checked 2026-12-04 against gov.cn / xinhuanet (sources listed on each page)."""
import sys, re, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from enrich_lib import table, faq_html, ORIG, OUT, TBL_CSS

CHK = '2026-12-04'
B = 'https://honglifecalc.com'
SHELL = open(os.path.join(ORIG, 'zh/days-between-dates-calculator.html'), encoding='utf-8').read()

CSS = ('<style id="zh27">.seg2{display:flex;flex-wrap:wrap;gap:6px}.seg2 label{flex:1 1 140px;border:1px solid var(--line,#E3E7EE);border-radius:10px;padding:10px 12px;cursor:pointer;font-size:14px;line-height:1.35}'
       '.seg2 input{margin-right:6px}.cal{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,236px),1fr));gap:12px;margin-top:12px}'
       '.mo{border:1px solid var(--line,#E3E7EE);border-radius:12px;padding:10px}.mo h4{margin:0 0 6px;font-size:15px}'
       '.mg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:2px;text-align:center;font-size:12.5px}'
       '.mg b{font-weight:600;color:var(--muted,#5B6B82);font-size:11.5px}.mg span{padding:4px 0;border-radius:6px;line-height:1.2;min-height:24px}'
       '.mg .we{color:#8a94a6}.mg .ho{background:#FDE8E6;color:#B42318;font-weight:700}.mg .mk{background:#1F2937;color:#fff;font-weight:700}'
       '.mg .lv{background:#E0E7FF;color:#3730A3;font-weight:700;outline:2px solid #6366F1}.mg .td{box-shadow:inset 0 0 0 2px #0EA5E9}'
       '.lg{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:13px;margin:10px 0 0}.lg i{display:inline-block;width:12px;height:12px;border-radius:3px;vertical-align:-1px;margin-right:4px}'
       '.plan{border:1px solid var(--line,#E3E7EE);border-radius:12px;padding:12px 14px;margin-top:10px}.plan h4{margin:0 0 4px;font-size:15.5px}'
       '.plan p{margin:2px 0;font-size:14px;line-height:1.55}.plan .n{font-size:22px;font-weight:800;color:#3730A3}'
       '.hl-ans{background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6}'
       '.warn{background:#FFF7E6;border:1px solid #F5D9A8;border-radius:10px;padding:10px 12px;font-size:14px;margin-top:10px}</style>')

# shared calendar data (official notices: 国办发明电〔2025〕… 2026, 国办发明电〔2026〕10号 2027)
CAL_JS = r"""
const HOL={},MK={};
function hr(n,a,b){let d=new Date(a+'T00:00:00Z'),e=new Date(b+'T00:00:00Z');for(;d<=e;d=new Date(d.getTime()+864e5))HOL[d.toISOString().slice(0,10)]=n}
hr('元旦','2026-01-01','2026-01-03');MK['2026-01-04']='元旦';hr('春节','2026-02-15','2026-02-23');MK['2026-02-14']='春节';MK['2026-02-28']='春节';
hr('清明节','2026-04-04','2026-04-06');hr('劳动节','2026-05-01','2026-05-05');MK['2026-05-09']='劳动节';hr('端午节','2026-06-19','2026-06-21');
hr('中秋节','2026-09-25','2026-09-27');hr('国庆节','2026-10-01','2026-10-07');MK['2026-09-20']='国庆节';MK['2026-10-10']='国庆节';
hr('元旦','2027-01-01','2027-01-03');hr('春节','2027-02-05','2027-02-13');MK['2027-01-31']='春节';MK['2027-02-14']='春节';
hr('清明节','2027-04-03','2027-04-05');hr('劳动节','2027-05-01','2027-05-05');MK['2027-05-08']='劳动节';hr('端午节','2027-06-09','2027-06-09');
hr('中秋节','2027-09-15','2027-09-15');hr('国庆节','2027-10-01','2027-10-07');MK['2027-09-26']='国庆节';MK['2027-10-09']='国庆节';
const KNOWN_A='2026-01-01',KNOWN_B='2027-12-31';
const ds=d=>d.toISOString().slice(0,10),pd=s=>new Date(s+'T00:00:00Z'),add=(d,n)=>new Date(d.getTime()+n*864e5);
const isWork=d=>{const s=ds(d);if(MK[s])return true;if(HOL[s])return false;const w=d.getUTCDay();return w>0&&w<6};
const WK='日一二三四五六',fmt=d=>(d.getUTCMonth()+1)+'月'+d.getUTCDate()+'日（周'+WK[d.getUTCDay()]+'）',fmtY=d=>d.getUTCFullYear()+'年'+fmt(d);
"""


def page(path, title, desc, h1, sub, form, out_js, article, faq, crumb):
    s = SHELL
    url = B + path
    s = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', s, count=1)
    s = s.replace('https://honglifecalc.com/zh/days-between-dates-calculator.html', url)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + title, s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + desc, s, count=1)
    s = s.replace('<meta property="og:image:alt" content="日期间隔计算器">', f'<meta property="og:image:alt" content="{crumb}">')
    s = re.sub(r'("@type": "WebApplication", "name": ")[^"]*(".*?"description": ")[^"]*', lambda m: m.group(1) + crumb + m.group(2) + desc, s, count=1, flags=re.S)
    s = s.replace('"position": 3, "name": "日期间隔计算器"', f'"position": 3, "name": "{crumb}"')
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": re.sub('<[^>]+>', '', q), "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in faq]}
    s = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',
               lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    s = s.replace('</head>', CSS + '</head>', 1)
    s = re.sub(r'<h1>.*?</h1><p>.*?</p>', f'<h1>{h1}</h1><p>{sub}</p>', s, count=1, flags=re.S)
    s = re.sub(r'<form class="card" id="form".*?</form>', lambda m: form, s, count=1, flags=re.S)
    art = '<article class="card help">' + TBL_CSS + article + faq_html(faq, '常见问题') + '</article>'
    s = re.sub(r'<article class="card help">.*?</article>', lambda m: art, s, count=1, flags=re.S)
    js = ("<script>\n(function(){'use strict';\nconst $=id=>document.getElementById(id);\n"
          "const kv=rows=>'<div class=\"kv\">'+rows.map(r=>'<div>'+r[0]+'</div><div>'+r[1]+'</div>').join('')+'</div>';\n"
          "const big=(l,v,s)=>'<div class=\"big\"><span>'+l+'</span><b>'+v+'</b>'+(s?'<em>'+s+'</em>':'')+'</div>';\n"
          + out_js + "\nconst run=()=>{try{$('out').innerHTML=calc()}catch(err){console.error(err);$('out').innerHTML='<p>请检查输入。</p>'}};\n"
          "$('form').addEventListener('input',run);$('form').addEventListener('change',run);run();\n})();\n</script>")
    s = re.sub(r'<script>\n\(function\(\)\{\'use strict\';.*?</script>', lambda m: js, s, count=1, flags=re.S)
    s = s.replace('<script src="/assets/hl-viz.js" defer></script>\n', '')  # single-number results: no donut
    assert 'days-between' not in s, 'shell leftover'
    out = os.path.join(OUT, path.lstrip('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    return out


def by_line(extra=''):
    return (f'<p class="asof">作者：Hong Life 计算器 · 核对日期：{CHK} · 来源：国务院、全国人大常委会、人力资源社会保障部公开文件{extra}</p>')


# ===================================================================== 1. 退休年龄
def ret(by, bm, cat):
    orig = {'m60': 60, 'f55': 55, 'f50': 50}[cat]
    step, cap = {'m60': (4, 36), 'f55': (4, 36), 'f50': (2, 60)}[cat]
    k = (by + orig - 2025) * 12 + (bm - 1)
    delay = 0 if k < 0 else min(k // step + 1, cap)
    tot = by * 12 + (bm - 1) + orig * 12 + delay
    ry, rm = tot // 12, tot % 12 + 1
    age = orig * 12 + delay
    minc = 15 if ry < 2030 else min(20, 15 + 0.5 * (ry - 2029))
    return delay, age // 12, age % 12, ry, rm, minc


def agestr(y, m):
    return f'{y}周岁' + (f'{m}个月' if m else '')


CATN = {'m60': '男职工（原60岁）', 'f55': '女职工·原55岁（多为女干部）', 'f50': '女职工·原50岁（多为女工人）'}
rows27 = []
for cat in ('m60', 'f55', 'f50'):
    got = [(by, bm) + ret(by, bm, cat) for by in range(1960, 1985) for bm in range(1, 13) if ret(by, bm, cat)[3] == 2027]
    a, z = got[0], got[-1]
    rows27.append([CATN[cat], f'{a[0]}年{a[1]}月 — {z[0]}年{z[1]}月', f'{agestr(a[3], a[4])} — {agestr(z[3], z[4])}', f'{a[2]}—{z[2]} 个月'])
tbl_cmp = []
for by in (1966, 1968, 1970, 1972, 1975, 1976, 1978, 1980, 1985):
    r = [str(by) + '年1月']
    for cat in ('m60', 'f55', 'f50'):
        d = ret(by, 1, cat)
        r.append(f'{agestr(d[1], d[2])}（{d[3]}年{d[4]}月）')
    tbl_cmp.append(r)
ex = [(1967, 3, 'm60'), (1976, 2, 'm60'), (1982, 1, 'f55'), (1980, 1, 'f50'), (1990, 6, 'm60')]
tbl_ex = []
for by, bm, cat in ex:
    d = ret(by, bm, cat)
    tbl_ex.append([f'{by}年{bm}月', CATN[cat].split('（')[0] if cat == 'm60' else CATN[cat].split('·')[1].split('（')[0] + '女职工',
                   agestr(d[1], d[2]), f'{d[3]}年{d[4]}月', f'{d[0]} 个月', f'{d[5]:g} 年'])
tbl_minc = [[str(y), f'{min(20, 15 + 0.5 * (y - 2029)):g} 年'] for y in range(2029, 2040)]
tbl_minc[0][1] = '15 年（不变）'
tbl_minc[-1][0] = '2039 年及以后'

F1 = '''<form class="card" id="form" onsubmit="return false"><h2>输入信息</h2>
<label class="f"><span>出生年份</span><select id="by">''' + ''.join(f'<option value="{y}"{" selected" if y == 1975 else ""}>{y} 年</option>' for y in range(1955, 2008)) + '''</select></label>
<label class="f"><span>出生月份</span><select id="bm">''' + ''.join(f'<option value="{m}"{" selected" if m == 6 else ""}>{m} 月</option>' for m in range(1, 13)) + '''</select></label>
<div class="f"><span>人员类别</span><div class="seg2" role="radiogroup" aria-label="人员类别">
<label><input type="radio" name="cat" value="m60" checked>男职工<br><small>原退休年龄 60 岁</small></label>
<label><input type="radio" name="cat" value="f55">女职工（原 55 岁）<br><small>一般为女干部、管理技术岗</small></label>
<label><input type="radio" name="cat" value="f50">女职工（原 50 岁）<br><small>一般为女工人</small></label></div></div>
<label class="f"><span>到现在已缴养老保险（年，可不填）</span><input id="paid" type="number" min="0" max="50" step="0.5" inputmode="decimal" placeholder="例如 12"><small>按退休前每年继续缴费估算到退休时的缴费年限。</small></label>
</form>'''
JS1 = r"""
function calc(){const by=+$('by').value,bm=+$('bm').value,cat=document.querySelector('input[name=cat]:checked').value;
 const orig={m60:60,f55:55,f50:50}[cat],st={m60:[4,36],f55:[4,36],f50:[2,60]}[cat];
 const k=(by+orig-2025)*12+(bm-1),delay=k<0?0:Math.min(Math.floor(k/st[0])+1,st[1]);
 const ym=(y,m,add)=>{const t=y*12+(m-1)+add;return [Math.floor(t/12),t%12+1]};
 const age=orig*12+delay,[ry,rm]=ym(by,bm,age),[oy,om]=ym(by,bm,orig*12);
 const A=n=>Math.floor(n/12)+'周岁'+(n%12?n%12+'个月':'');
 const early=Math.max(age-36,orig*12),[ey,em]=ym(by,bm,early),[ly,lm]=ym(by,bm,age+36);
 const minc=ry<2030?15:Math.min(20,15+0.5*(ry-2029));
 const now=new Date(),left=(ry*12+rm-1)-(now.getFullYear()*12+now.getMonth());
 let rows=[['退休时间',ry+'年'+rm+'月'],['原退休年龄 / 时间',orig+'周岁 · '+oy+'年'+om+'月'],['延迟',delay+' 个月'],
  ['弹性提前，最早',A(early)+' · '+ey+'年'+em+'月'+(early===orig*12&&delay<36?'（不得早于原退休年龄）':'')],['弹性延迟，最晚',A(age+36)+' · '+ly+'年'+lm+'月（需与单位协商一致）'],
  ['退休当年最低缴费年限',minc+' 年'],['距离退休',left>0?Math.floor(left/12)+' 年 '+(left%12)+' 个月':'已到或已过退休时间']];
 const p=parseFloat($('paid').value);
 if(!isNaN(p)&&p>=0){const proj=p+Math.max(0,left)/12;rows.push(['退休时预计缴费年限',proj.toFixed(1)+' 年 '+(proj>=minc?'✓ 达到最低要求':'✗ 还差 '+(minc-proj).toFixed(1)+' 年，可延长缴费或一次性缴费补足')])}
 return big('法定退休年龄',A(age),ry+'年'+rm+'月退休 · 比原来晚 '+delay+' 个月')+kv(rows)+
  '<p class="note">按《国务院关于渐进式延迟法定退休年龄的办法》第一条计算；特殊工种、国家另有规定的人员除外。</p>'}
"""
ART1 = (f'<p class="hl-ans"><b>2027 年办理退休的人：</b>男职工为 1966 年 8 月至 1967 年 4 月出生，法定退休年龄 60 周岁 5 个月至 60 周岁 7 个月；'
        f'原 55 岁的女职工为 1971 年 8 月至 1972 年 4 月出生，55 周岁 5 至 7 个月；原 50 岁的女职工为 1976 年 5 月至 12 月出生，50 周岁 9 个月至 51 周岁。'
        f'2025—2029 年退休的人最低缴费年限仍为 15 年。</p>'
        + by_line() +
        '<h2 id="rule">延迟退休怎么算</h2>'
        '<p>2024 年 9 月 13 日全国人大常委会通过《关于实施渐进式延迟法定退休年龄的决定》，自 2025 年 1 月 1 日起用 15 年时间逐步提高退休年龄：</p>'
        '<ul><li><b>男职工</b>：从 60 周岁逐步延至 63 周岁，<b>每 4 个月延迟 1 个月</b>。</li>'
        '<li><b>原 55 周岁退休的女职工</b>：延至 58 周岁，每 4 个月延迟 1 个月。</li>'
        '<li><b>原 50 周岁退休的女职工</b>：延至 55 周岁，<b>每 2 个月延迟 1 个月</b>。</li></ul>'
        '<p>计算时先找出“原退休年月”（出生年月 + 原退休年龄）。原退休年月在 2025 年 1 月之前的不受影响；从 2025 年 1 月起，原退休年月每往后 4 个月（原 50 岁女职工为 2 个月），延迟月数加 1，'
        '男职工和原 55 岁女职工最多延迟 36 个月，原 50 岁女职工最多 60 个月。</p>'
        '<p><b>公式：</b>延迟月数 = ⌊(原退休年月 − 2025 年 1 月) ÷ 4⌋ + 1（原 50 岁女职工除以 2），再取上限。新退休时间 = 出生年月 + 原退休年龄 + 延迟月数。</p>'
        '<h2 id="y2027">2027 年谁退休？</h2>'
        + table(['人员类别', '出生年月', '法定退休年龄', '延迟'], rows27) +
        '<p class="note">本表按新法定退休年龄计算。职工还可以在满足最低缴费年限后弹性提前，但不能早于原退休年龄。</p>'
        '<h2 id="table">出生年份对照表（以 1 月出生为例）</h2>'
        + table(['出生年月', '男职工', '女职工（原55岁）', '女职工（原50岁）'], tbl_cmp) +
        '<p class="note">同一年里出生月份越晚，延迟越多。1976 年 9 月及以后出生的男职工统一为 63 周岁；1981 年 9 月及以后出生的原 55 岁女职工统一为 58 周岁；1984 年 11 月及以后出生的原 50 岁女职工统一为 55 周岁。</p>'
        '<h2 id="examples">计算示例</h2>'
        + table(['出生年月', '类别', '新退休年龄', '退休时间', '延迟', '最低缴费年限'], tbl_ex) +
        '<p>例如 1976 年 2 月出生的男职工：原退休年月 2036 年 2 月，距 2025 年 1 月 133 个月，⌊133 ÷ 4⌋ + 1 = 34 个月，新退休年龄 62 周岁 10 个月，2038 年 12 月退休。这与新华社采访专家时给出的例子一致。</p>'
        '<h2 id="flex">弹性提前和弹性延迟</h2>'
        '<ul><li><b>弹性提前</b>：达到最低缴费年限后可自愿提前，最多 3 年，但不得早于原退休年龄（女 50/55 岁、男 60 岁）。</li>'
        '<li><b>弹性延迟</b>：到达法定退休年龄后，与单位协商一致可延迟，最多 3 年。</li>'
        '<li>不得违背职工意愿强制或变相强制选择退休年龄。</li></ul>'
        '<h2 id="minc">最低缴费年限：从 2030 年起逐年提高</h2>'
        '<p>按月领取基本养老金的最低缴费年限从 2030 年 1 月 1 日起由 15 年每年提高 6 个月，到 2039 年达到 20 年。以退休当年为准：</p>'
        + table(['退休年份', '最低缴费年限'], tbl_minc) +
        '<p>到法定退休年龄还不满最低缴费年限的，可以按规定延长缴费或一次性缴费补足。计算器里填入“已缴年限”，会按每年继续缴费估算到退休时是否够数。</p>'
        '<h2 id="tips">容易弄错的地方</h2>'
        '<ul><li><b>女职工按岗位而不是身份证性别以外的标准区分</b>：原来 50 岁退休的一般是工人岗位，55 岁的一般是干部（管理、专业技术）岗位，以单位和社保经办机构认定为准。</li>'
        '<li><b>特殊工种</b>：井下、高空、高温、特别繁重体力劳动等国家规定的特殊工种，按《办法》第八条另行规范，不适用本计算。</li>'
        '<li><b>“满月份”</b>：表中的“退休时间”是达到新退休年龄的那个月；具体从哪个月开始领养老金，以当地社保经办机构办理为准。</li></ul>')
FAQ1 = [
    ('1975 年出生的男职工几岁退休？', '1975 年 1—4 月出生为 %s，5—8 月为 %s，9—12 月为 %s。例如 1975 年 6 月出生，%d 年 %d 月退休。' % (agestr(*ret(1975,1,'m60')[1:3]), agestr(*ret(1975,5,'m60')[1:3]), agestr(*ret(1975,9,'m60')[1:3]), ret(1975,6,'m60')[3], ret(1975,6,'m60')[4])),
    ('1980 年出生的女工人什么时候退休？', '原 50 岁退休的女职工，1980 年 1 月出生新退休年龄为 52 周岁 7 个月，2032 年 8 月退休；出生月份每晚 2 个月，再多延 1 个月。'),
    ('2027 年退休最低要交多少年社保？', '15 年。最低缴费年限从 2030 年才开始提高，2025—2029 年退休的人仍为 15 年。'),
    ('延迟退休可以提前退吗？', '可以。缴满最低缴费年限后可自愿弹性提前，最多 3 年，但不能早于原法定退休年龄（男 60、女 50 或 55 周岁）。'),
    ('1985 年以后出生的人几岁退休？', '男职工 63 周岁；原 55 岁的女职工 58 周岁；原 50 岁的女职工 55 周岁。改革在 15 年内到位，之后不再变化（除非国家另有规定）。')]

# ===================================================================== 2. 2027 放假 + 拼假
import datetime as dt
def D(s): return dt.date.fromisoformat(s)
HOL = {}; MK = {}
def hr(n, a, b):
    d = D(a)
    while d <= D(b): HOL[d] = n; d += dt.timedelta(1)
for a in [('元旦', '2026-01-01', '2026-01-03'), ('春节', '2026-02-15', '2026-02-23'), ('清明节', '2026-04-04', '2026-04-06'), ('劳动节', '2026-05-01', '2026-05-05'),
          ('端午节', '2026-06-19', '2026-06-21'), ('中秋节', '2026-09-25', '2026-09-27'), ('国庆节', '2026-10-01', '2026-10-07'),
          ('元旦', '2027-01-01', '2027-01-03'), ('春节', '2027-02-05', '2027-02-13'), ('清明节', '2027-04-03', '2027-04-05'), ('劳动节', '2027-05-01', '2027-05-05'),
          ('端午节', '2027-06-09', '2027-06-09'), ('中秋节', '2027-09-15', '2027-09-15'), ('国庆节', '2027-10-01', '2027-10-07')]:
    hr(*a)
for d, n in [('2026-01-04', '元旦'), ('2026-02-14', '春节'), ('2026-02-28', '春节'), ('2026-05-09', '劳动节'), ('2026-09-20', '国庆节'), ('2026-10-10', '国庆节'),
             ('2027-01-31', '春节'), ('2027-02-14', '春节'), ('2027-05-08', '劳动节'), ('2027-09-26', '国庆节'), ('2027-10-09', '国庆节')]:
    MK[D(d)] = n
def work(d): return True if d in MK else (False if d in HOL else d.weekday() < 5)
WK = '一二三四五六日'
def f(d): return f'{d.month}月{d.day}日（周{WK[d.weekday()]}）'
DAYS = [D('2026-12-01') + dt.timedelta(i) for i in range(396)]
DAYS = [d for d in DAYS if d <= D('2027-12-31')]
def best(L, hn):
    res = None
    for i in range(len(DAYS)):
        w = 0
        for j in range(i, len(DAYS)):
            if work(DAYS[j]): w += 1
            if w > L: break
            seg = DAYS[i:j + 1]
            if not any(HOL.get(x) == hn and x.year == 2027 for x in seg): continue
            ln = j - i + 1
            if res is None or ln > res[0] or (ln == res[0] and w < res[1]): res = (ln, w, DAYS[i], DAYS[j], [x for x in seg if work(x)])
    return res
HN = ['元旦', '春节', '清明节', '劳动节', '端午节', '中秋节', '国庆节']
OFF = [['元旦', '1月1日（周五）— 1月3日（周日）', '3 天', '无'],
       ['春节', '2月5日（除夕，周五）— 2月13日（正月初八，周六）', '9 天', '1月31日（周日）、2月14日（周日）'],
       ['清明节', '4月3日（周六）— 4月5日（周一）', '3 天', '无'],
       ['劳动节', '5月1日（周六）— 5月5日（周三）', '5 天', '5月8日（周六）'],
       ['端午节', '6月9日（周三）', '1 天', '无'],
       ['中秋节', '9月15日（周三）', '1 天', '无'],
       ['国庆节', '10月1日（周五）— 10月7日（周四）', '7 天', '9月26日（周日）、10月9日（周六）']]
PIN = []
for hn in HN:
    r = [hn]
    for L in (1, 2, 3, 5):
        b = best(L, hn)
        r.append(f'{b[0]} 天<br><small>{b[2].month}/{b[2].day}—{b[3].month}/{b[3].day}</small>')
    PIN.append(r)
cj = best(5, '春节'); gq = best(2, '国庆节'); ld = best(3, '劳动节')
yr = [D('2027-01-01') + dt.timedelta(i) for i in range(365)]
WD27 = sum(work(d) for d in yr)
MON = [[f'{m}月', str(sum(work(d) for d in yr if d.month == m)), str(sum(1 for d in yr if d.month == m) - sum(work(d) for d in yr if d.month == m))] for m in range(1, 13)]
LEGAL27 = [['元旦', '1月1日'], ['春节', '2月5日（除夕）、2月6日、7日、8日（初一至初三）'], ['清明节', '4月5日（清明当日）'], ['劳动节', '5月1日、5月2日'],
           ['端午节', '6月9日'], ['中秋节', '9月15日'], ['国庆节', '10月1日、2日、3日']]

F2 = '''<form class="card" id="form" onsubmit="return false"><h2>我的年假</h2>
<label class="f"><span>打算请几天年假（工作日）</span><select id="lv">''' + ''.join(f'<option value="{i}"{" selected" if i == 3 else ""}>{i} 天</option>' for i in range(0, 16)) + '''</select><small>年假：工作满 1 年不满 10 年 5 天，满 10 年不满 20 年 10 天，满 20 年 15 天。</small></label>
<label class="f"><span>节日</span><select id="hn"><option value="all" selected>全部 7 个节日</option>''' + ''.join(f'<option>{h}</option>' for h in HN) + '''</select></label>
<label class="f"><span>显示日历</span><select id="mo"><option value="plan" selected>只看拼假涉及的月份</option><option value="all">2027 全年 12 个月</option></select></label>
</form>'''
JS2 = CAL_JS + r"""
const HN=['元旦','春节','清明节','劳动节','端午节','中秋节','国庆节'];
const A0=pd('2026-12-01'),Z0=pd('2027-12-31'),DAYS=[];for(let d=A0;d<=Z0;d=add(d,1))DAYS.push(d);
function best(L,h){let r=null;for(let i=0;i<DAYS.length;i++){let w=0,has=false;for(let j=i;j<DAYS.length;j++){const d=DAYS[j];if(isWork(d))w++;if(w>L)break;const s=ds(d);if(HOL[s]===h&&s>='2027')has=true;
 if(!has)continue;const ln=j-i+1;if(!r||ln>r.ln||(ln===r.ln&&w<r.w))r={ln,w,a:DAYS[i],b:d,i,j}}}if(r){r.leave=DAYS.slice(r.i,r.j+1).filter(isWork)}return r}
function month(y,m,lv){const f=new Date(Date.UTC(y,m,1)),n=new Date(Date.UTC(y,m+1,0)).getUTCDate(),o=(f.getUTCDay()+6)%7,t=ds(new Date());
 let h='<div class="mo"><h4>'+y+'年'+(m+1)+'月</h4><div class="mg">'+'一二三四五六日'.split('').map(x=>'<b>'+x+'</b>').join('')+'<span></span>'.repeat(o);
 for(let k=1;k<=n;k++){const d=new Date(Date.UTC(y,m,k)),s=ds(d),w=d.getUTCDay();let c=lv.has(s)?'lv':MK[s]?'mk':HOL[s]?'ho':(w===0||w===6)?'we':'';if(s===t)c+=' td';
  h+='<span class="'+c+'" title="'+(lv.has(s)?'请年假':MK[s]?'调休上班':HOL[s]?HOL[s]:'')+'">'+k+'</span>'}
 return h+'</div></div>'}
function calc(){const L=+$('lv').value,sel=$('hn').value,list=sel==='all'?HN:[sel],lv=new Set(),mons=new Set();let h='',tot=0,used=0;
 const plans=list.map(x=>{const r=best(L,x);return Object.assign(r,{h:x})});
 if(sel==='all'){plans.sort((a,b)=>(b.ln/(b.w||0.5))-(a.ln/(a.w||0.5)))}
 plans.forEach((p,k)=>{if(k===0||sel!=='all')p.leave.forEach(d=>lv.add(ds(d)));for(let d=p.a;d<=p.b;d=add(d,1))mons.add(d.getUTCFullYear()*12+d.getUTCMonth());
  h+='<div class="plan"><h4>'+p.h+'：连休 <span class="n">'+p.ln+'</span> 天</h4><p>'+fmtY(p.a)+' — '+fmt(p.b)+'</p><p>'+(p.w?'需请假 '+p.w+' 天：'+p.leave.map(fmt).join('、'):'不用请假')+'</p></div>'});
 const top=plans[0];const head=sel==='all'?big('请 '+L+' 天年假，最划算的是'+top.h,top.ln+' 天',fmtY(top.a)+' — '+fmt(top.b)+(top.w?'，请假 '+top.w+' 天':'')):big(sel+'请 '+L+' 天年假',top.ln+' 天',fmtY(top.a)+' — '+fmt(top.b));
 let cal='';const ms=$('mo').value==='all'?Array.from({length:12},(_,i)=>2027*12+i):[...mons].sort((a,b)=>a-b);
 ms.forEach(t=>cal+=month(Math.floor(t/12),t%12,lv));
 return head+(sel==='all'?'<p class="note">下面是 7 个节日各自用 '+L+' 天年假能连休的最长天数（日历中蓝框为第一个方案的请假日）。年假通常不能在同一年里重复使用，请按总天数分配。</p>':'')+h+
  '<div class="lg"><span><i style="background:#FDE8E6"></i>放假</span><span><i style="background:#1F2937"></i>调休上班</span><span><i style="background:#E0E7FF;outline:2px solid #6366F1"></i>建议请年假</span><span><i style="background:#fff;box-shadow:inset 0 0 0 2px #0EA5E9"></i>今天</span></div><div class="cal">'+cal+'</div>'}
"""
ART2 = (f'<p class="hl-ans"><b>2027 年放假安排（国办发明电〔2026〕10号）：</b>元旦 3 天、春节 9 天（2月5日除夕至13日）、清明 3 天、劳动节 5 天、端午 1 天、中秋 1 天、国庆 7 天。'
        f'拼假最划算的是春节：请 {cj[1]} 天年假可连休 {cj[0]} 天（{cj[2].month}月{cj[2].day}日—{cj[3].month}月{cj[3].day}日）；国庆请 {gq[1]} 天可休 {gq[0]} 天。全年工作日 {WD27} 天。</p>'
        + by_line() +
        '<h2 id="official">2027 年放假调休安排（官方）</h2>'
        + table(['节日', '放假时间', '天数', '调休上班'], OFF) +
        '<p>2027 年除夕是周五，与周末顺连，春节第一次放满 9 天；端午（6月9日）和中秋（9月15日）都逢周三，按调休原则只放当天 1 天、不调休。全年共 5 个调休上班日。</p>'
        '<h2 id="pinjia">2027 拼假攻略：请几天能休几天</h2>'
        + table(['节日', '请 1 天', '请 2 天', '请 3 天', '请 5 天'], PIN) +
        f'<ul><li><b>春节</b>：请 2月1日至4日 4 天，加上 1月31日（周日调休上班日）共 5 天年假，可从 1月30日（周六）一直休到 2月13日，共 {cj[0]} 天。</li>'
        f'<li><b>国庆</b>：请 10月8日（周五）和 10月9日（周六调休上班日）2 天，10月1日至10日连休 {gq[0]} 天。</li>'
        f'<li><b>劳动节</b>：请 5月6日、7日和 5月8日（周六调休上班日）3 天，5月1日至9日连休 {ld[0]} 天。</li>'
        '<li><b>端午、中秋</b>：都在周三，请周四、周五 2 天，或请周一、周二 2 天，即可连休 5 天。</li></ul>'
        '<p class="note">调休上班日（周末上班）也是工作日，请年假时同样要扣 1 天。表中“请 N 天”是最多用 N 天年假时能连休的最长天数。</p>'
        '<h2 id="triple">2027 年法定节假日（加班三倍工资）是哪 13 天</h2>'
        + table(['节日', '法定节假日'], LEGAL27) +
        '<p>依据 2024 年修订的《全国年节及纪念日放假办法》，全体公民放假的节日共 13 天。在这些日子安排加班，应支付不低于工资 300% 的报酬；其余调休形成的休息日加班，可以安排补休，不能补休的支付 200%。</p>'
        '<h2 id="workdays">2027 年每月工作日</h2>'
        + table(['月份', '工作日', '休息日'], MON) +
        f'<p>全年 365 天，工作日 {WD27} 天，休息日 {365 - WD27} 天，与人社部公布的制度工作日（年 248 天、月平均 20.67 天）一致。</p>'
        '<h2 id="tips">请假小建议</h2><ul><li>先和单位确认年假是否可以跨节日连用，以及调休上班日请假是否按 1 天计算。</li>'
        '<li>春节、国庆是出行高峰，机票和酒店通常提前 1—2 个月涨价，确定拼假方案后尽早预订。</li>'
        '<li>年假一般不跨年度安排；单位确有需要可跨 1 个年度。应休未休的，单位应按日工资的 300% 支付年休假工资报酬。</li></ul>')
FAQ2 = [
    ('2027 年春节放几天？', '9 天：2027 年 2 月 5 日（除夕，周五）至 2 月 13 日（正月初八，周六）。1 月 31 日（周日）和 2 月 14 日（周日）上班。'),
    ('2027 年国庆节放假几天？', '7 天：10 月 1 日至 7 日，9 月 26 日（周日）、10 月 9 日（周六）上班。中秋节是 9 月 15 日，单独放 1 天，不与国庆合并。'),
    (f'2027 年春节怎么拼假最划算？', f'请 1 月 31 日（调休上班日）和 2 月 1—4 日共 5 天年假，可从 1 月 30 日休到 2 月 13 日，连休 {cj[0]} 天。只请 2 月 1—4 日 4 天，可连休 13 天。'),
    ('2027 年端午节和中秋节为什么只放 1 天？', '按调休原则，元旦、清明、端午、中秋如逢周三，只在当天放假、不调休。2027 年端午（6 月 9 日）和中秋（9 月 15 日）都是周三。'),
    (f'2027 年一共有多少个工作日？', f'{WD27} 天（含 5 个周末调休上班日），休息日 {365 - WD27} 天。每月工作日见上表，2 月最少（15 天），3 月和 12 月最多（23 天）。')]

# ===================================================================== 3. 工作日计算器
F3 = '''<form class="card" id="form" onsubmit="return false"><h2>输入信息</h2>
<div class="f"><span>计算方式</span><div class="seg2" role="radiogroup" aria-label="计算方式"><label><input type="radio" name="md" value="r" checked>两个日期之间有几个工作日</label><label><input type="radio" name="md" value="n">某天起 N 个工作日后是哪天</label></div></div>
<label class="f"><span>开始日期</span><input id="d1" type="date" value="2027-01-01" min="2020-01-01" max="2030-12-31"></label>
<label class="f" id="w2"><span>结束日期</span><input id="d2" type="date" value="2027-12-31" min="2020-01-01" max="2030-12-31"></label>
<label class="f" id="wn" hidden><span>工作日数</span><input id="n" type="number" min="1" max="500" value="15" inputmode="numeric"><small>从开始日期的下一个工作日算起（开始当天不计）。</small></label>
<label class="chk"><input id="inc" type="checkbox" checked>包含开始日和结束日</label>
<label class="f"><span>月薪（元，可不填，用于折算日工资）</span><input id="sal" type="number" min="0" step="100" inputmode="decimal" placeholder="例如 8000"></label>
</form>'''
JS3 = CAL_JS + r"""
function calc(){const md=document.querySelector('input[name=md]:checked').value;$('w2').hidden=md!=='r';$('wn').hidden=md!=='n';$('inc').closest('label').hidden=md!=='r';
 const a=pd($('d1').value);let rows=[],head='',warn='';const sal=parseFloat($('sal').value);
 if(md==='r'){let b=pd($('d2').value);let x=a,y=b;if(y<x){[x,y]=[y,x]}if(!$('inc').checked){x=add(x,1)}
  let w=0,we=0,ho=0,mk=0,n=0;const hs={};for(let d=x;$('inc').checked?d<=y:d<y;d=add(d,1)){n++;const s=ds(d);if(isWork(d)){w++;if(MK[s])mk++}else if(HOL[s]){ho++;hs[HOL[s]]=1}else we++}
  if(ds(x)<KNOWN_A||ds(y)>KNOWN_B)warn='<p class="warn">范围超出已公布的放假安排（2026—2027 年），超出部分按周一至周五计算。</p>';
  head=big('工作日',w+' 天','共 '+n+' 天 · '+fmtY(x)+' 至 '+fmtY($('inc').checked?y:add(y,-1)));
  rows=[['总天数',n+' 天'],['周末（不含调休上班）',we+' 天'],['节假日休息',ho+' 天'+(ho?'（'+Object.keys(hs).join('、')+'）':'')],['其中调休上班日',mk+' 天'],['休息日合计',(n-w)+' 天']];
  if(!isNaN(sal)&&sal>0){const dw=sal/21.75;rows.push(['日工资（月薪 ÷ 21.75）',dw.toFixed(2)+' 元'],['按工作日计的工资',(dw*w).toFixed(2)+' 元'])}}
 else{const N=Math.max(1,Math.min(500,parseInt($('n').value)||1));let d=a,k=0,cal=0;while(k<N){d=add(d,1);cal++;if(isWork(d))k++}
  if(ds(d)>KNOWN_B||ds(a)<KNOWN_A)warn='<p class="warn">结果超出已公布的放假安排（2026—2027 年），超出部分按周一至周五计算。</p>';
  head=big(N+' 个工作日后',fmtY(d),'跨越 '+cal+' 个自然日');rows=[['开始日期',fmtY(a)],['第 '+N+' 个工作日',fmtY(d)],['期间休息日',(cal-N)+' 天']]}
 return head+kv(rows)+warn+'<p class="note">已按国务院办公厅公布的 2026 年、2027 年放假调休安排计算（周末调休上班算工作日）。</p>'}
"""
cnt26 = sum(work(D('2026-01-01') + dt.timedelta(i)) for i in range(365))
ART3 = (f'<p class="hl-ans"><b>2027 年共有 {WD27} 个工作日</b>（365 天减去周末和法定假日，再加上 5 个周末调休上班日），休息日 {365 - WD27} 天；2026 年工作日为 {cnt26} 天。'
        '计算加班费、扣事假工资时，日工资按“月薪 ÷ 21.75”折算，月薪 8,000 元的日工资是 367.82 元。</p>'
        + by_line() +
        '<h2 id="how">工作日怎么算</h2>'
        '<p>工作日 = 区间内的周一至周五 − 落在工作日上的放假日 + 周末调休上班日。本计算器内置国务院办公厅公布的 2026 年和 2027 年全部放假与调休日期，可直接算两个日期之间的工作日，或倒推“N 个工作日后”的日期（常用于合同、审批、物流时限）。</p>'
        '<h2 id="m2027">2027 年每月工作日</h2>'
        + table(['月份', '工作日', '休息日'], MON) +
        '<p>2 月有春节 9 天假期，只有 15 个工作日；10 月有国庆 7 天，17 个工作日；1 月 31 日、2 月 14 日、5 月 8 日、9 月 26 日、10 月 9 日这 5 个周末要上班。</p>'
        '<h2 id="wage">21.75 天和 20.67 天的区别</h2>'
        + table(['口径', '数值', '用途'], [['年工作日', '248 天', '365 − 104 休息日 − 13 法定节假日'], ['月平均工作日', '20.67 天', '计算工作时间（如综合工时）'],
                                         ['月计薪天数', '21.75 天', '折算日工资、小时工资（法定节假日照常发工资，不扣除）']]) +
        '<p>人社部 2025 年 1 月 1 日的通知（人社部发〔2025〕2号）规定：日工资 = 月工资收入 ÷ 21.75，小时工资 = 月工资收入 ÷（21.75 × 8）。</p>'
        '<h3>计算示例</h3>'
        + table(['月薪', '日工资', '小时工资', '法定节假日加班 1 天（300%）'], [[f'{m:,} 元', f'{m / 21.75:,.2f} 元', f'{m / 21.75 / 8:,.2f} 元', f'{m / 21.75 * 3:,.2f} 元'] for m in (5000, 8000, 12000, 20000)]) +
        '<h2 id="tips">使用提示</h2><ul><li>“包含开始日和结束日”勾选时，例如 1 月 4 日到 1 月 8 日算 5 个工作日；不勾选时只算中间的日子。</li>'
        '<li>“N 个工作日后”从开始日期的第二天算起，适合“收到后 15 个工作日内”这类期限。</li>'
        '<li>地方性假日（如少数民族节日）和单位自定的休息日不在计算范围内。</li></ul>')
FAQ3 = [
    (f'2027 年有多少个工作日？', f'{WD27} 天。全年 365 天，休息日 {365 - WD27} 天（周末 104 天 + 落在工作日的放假日，再减去 5 个周末调休上班日）。'),
    ('2027 年 2 月有几个工作日？', '15 天。春节 2 月 5 日至 13 日放假，2 月 14 日（周日）调休上班。'),
    ('月计薪天数为什么是 21.75 天？', '（365 − 104）÷ 12 = 21.75。法定节假日用人单位照常支付工资，所以折算日工资时不扣除这 13 天。'),
    ('月薪 8000 元，法定节假日加班一天多少钱？', '日工资 8000 ÷ 21.75 = 367.82 元，法定节假日加班按 300% 支付，约 1,103.45 元。'),
    ('调休上班的周六周日算工作日吗？', '算。按国务院办公厅的安排，调休上班日按正常工作日上班，本计算器也计为工作日。')]


if __name__ == '__main__':
    outs = []
    outs.append(page('/zh/retirement-age-calculator.html',
                     '退休年龄计算器 2027｜延迟退休对照表，输入出生年月查退休时间',
                     '按渐进式延迟退休办法计算男职工、女职工（原50/55岁）的新退休年龄和退休年月，含延迟月数、弹性提前/延迟区间、最低缴费年限，附2027年退休人员对照表。',
                     '退休年龄计算器（延迟退休）', '输入出生年月和人员类别，查新的法定退休年龄、退休时间和最低缴费年限。', F1, JS1, ART1, FAQ1, '退休年龄计算器'))
    outs.append(page('/zh/2027-holiday-planner.html',
                     '2027年放假安排日历＋拼假计算器｜春节请5天休15天',
                     '2027年元旦、春节、清明、劳动节、端午、中秋、国庆放假调休安排（国办发明电〔2026〕10号），输入年假天数算出最长连休方案，附全年日历、法定节假日和每月工作日。',
                     '2027 年放假安排 · 拼假计算器', '输入年假天数，自动算出每个节日最长能连休几天、要请哪几天。', F2, JS2, ART2, FAQ2, '2027年拼假计算器'))
    outs.append(page('/zh/2027-workday-calculator.html',
                     '工作日计算器 2027｜两个日期间工作日天数（含调休），2027年248个工作日',
                     '按国务院公布的2026、2027年放假调休安排计算两个日期之间的工作日，或N个工作日后的日期；附2027年每月工作日表、21.75天日工资折算。',
                     '工作日计算器（含 2027 调休）', '自动扣除法定节假日、加上周末调休上班日。', F3, JS3, ART3, FAQ3, '工作日计算器'))
    for o in outs:
        print(o)
