#!/usr/bin/env python3
"""그래프 계산기(함수 그래프 그리기) 페이지를 나라별 공유 디자인 틀에 끼워 만든다.
각 나라의 실제 페이지(pkg 추출본)에서 head·brandbar·footer(공유 크롬)만 떼어 쓰고,
본문에 자체 캔버스 그래프 계산기 + 그 나라 언어로 '아주 쉬운' 설명을 넣는다(나라별 고유 콘텐츠 → 중복 콘텐츠 회피).
외부 라이브러리·AI 안 씀(토큰 0). 실행: python3 build/pages/graphing.py <pkg추출루트> <overlay루트>
예: python3 build/pages/graphing.py /tmp/calc overlay"""
import html, json, os, re, sys

B = 'https://honglifecalc.com'
E = lambda s: html.escape(str(s), quote=True)
SLUG = 'graphing-calculator.html'

# ---- 공유: 그래프 계산기 스타일 (.gc- 프리픽스로 테마와 충돌 방지) ----
GCSS = '''<style id="gc-css">
.gc-wrap{display:flex;gap:14px;align-items:stretch;margin:4px 0 8px}
.gc-side{width:290px;min-width:240px;display:flex;flex-direction:column;gap:8px}
.gc-fn{display:flex;align-items:center;gap:8px;background:#fff;border:1px solid #DDE2EA;border-radius:12px;padding:7px 9px}
.gc-fn .gc-sw{width:14px;height:14px;border-radius:4px;flex:0 0 auto;cursor:pointer;border:1px solid rgba(0,0,0,.12)}
.gc-fn .gc-yeq{color:#6B7280;font-size:13px}
.gc-fn input{flex:1;min-width:0;border:none;background:transparent;font:inherit;font-size:15px;outline:none;padding:4px 2px;color:#16181D}
.gc-fn.gc-bad input{color:#C0392B}
.gc-fn .gc-del{border:none;background:transparent;color:#AEB4BD;font-size:18px;cursor:pointer;line-height:1;padding:0 2px}
.gc-fn .gc-del:hover{color:#C0392B}
.gc-add{border:1px dashed #C4CCD6;background:#fff;border-radius:12px;padding:9px;font:inherit;font-weight:700;color:#1D4ED8;cursor:pointer}
.gc-add:hover{background:#EEF2FF;border-color:#1D4ED8}
.gc-canv{flex:1;position:relative;min-width:0;background:#fff;border:1px solid #DDE2EA;border-radius:14px;overflow:hidden}
.gc-canv canvas{display:block;width:100%;height:100%;touch-action:none}
.gc-tools{position:absolute;right:10px;top:10px;display:flex;flex-direction:column;gap:6px}
.gc-tools button{width:36px;height:36px;border-radius:10px;border:1px solid #DDE2EA;background:rgba(255,255,255,.96);font-size:17px;font-weight:700;cursor:pointer;box-shadow:0 1px 3px rgba(0,0,0,.06);color:#16181D}
.gc-tools button:hover{background:#F3F4F6}
.gc-read{position:absolute;left:10px;bottom:10px;background:rgba(255,255,255,.96);border:1px solid #DDE2EA;border-radius:8px;padding:4px 9px;font-size:12.5px;color:#16181D;box-shadow:0 1px 3px rgba(0,0,0,.06);font-variant-numeric:tabular-nums}
.gc-canv{min-height:420px}
@media(max-width:720px){.gc-wrap{flex-direction:column}.gc-side{width:auto}.gc-canv{min-height:340px}}
</style>'''

# ---- 공유: 그래프 엔진(언어 중립) ----
GJS = r'''<script id="gc-js">
(function(){
  function compile(expr){var s=String(expr),i=0;
    function ws(){while(i<s.length&&' \t\n'.indexOf(s[i])>=0)i++;}
    function pE(){var v=pT();for(;;){ws();var c=s[i];if(c==='+'){i++;v=['+',v,pT()];}else if(c==='-'){i++;v=['-',v,pT()];}else break;}return v;}
    function pT(){var v=pP();for(;;){ws();var c=s[i];if(c==='*'){i++;v=['*',v,pP()];}else if(c==='/'){i++;v=['/',v,pP()];}else if(c==='('||(c&&/[a-zA-Z]/.test(c))){v=['*',v,pP()];}else break;}return v;}
    function pP(){var v=pU();ws();if(s[i]==='^'){i++;return ['^',v,pP()];}return v;}
    function pU(){ws();if(s[i]==='-'){i++;return ['neg',pU()];}if(s[i]==='+'){i++;return pU();}return pR();}
    function pR(){ws();var c=s[i];
      if(c==='('){i++;var v=pE();ws();if(s[i]!==')')throw 0;i++;return v;}
      if(/[0-9.]/.test(c)){var m=/^(\d+\.?\d*|\.\d+)/.exec(s.slice(i));i+=m[0].length;return ['num',parseFloat(m[0])];}
      var id=/^[a-zA-Z]+/.exec(s.slice(i));
      if(id){var nm=id[0].toLowerCase();i+=id[0].length;ws();if(s[i]==='('){i++;var a=pE();ws();if(s[i]!==')')throw 0;i++;return ['fn',nm,a];}return ['var',nm];}
      throw 0;}
    s=s.replace(/×/g,'*').replace(/÷/g,'/').replace(/√/g,'sqrt').replace(/π/g,'pi').replace(/−/g,'-');
    var ast=pE();ws();if(i<s.length)throw 0;
    var F={sqrt:Math.sqrt,cbrt:Math.cbrt,sin:Math.sin,cos:Math.cos,tan:Math.tan,asin:Math.asin,acos:Math.acos,atan:Math.atan,sinh:Math.sinh,cosh:Math.cosh,tanh:Math.tanh,abs:Math.abs,exp:Math.exp,ln:Math.log,log:function(x){return Math.log(x)/Math.LN10;},log2:Math.log2,floor:Math.floor,ceil:Math.ceil,round:Math.round,sign:Math.sign},C={pi:Math.PI,e:Math.E};
    function ev(n,x){switch(n[0]){case 'num':return n[1];case 'var':if(n[1]==='x')return x;if(C[n[1]]!=null)return C[n[1]];throw 0;
      case 'neg':return -ev(n[1],x);case '+':return ev(n[1],x)+ev(n[2],x);case '-':return ev(n[1],x)-ev(n[2],x);
      case '*':return ev(n[1],x)*ev(n[2],x);case '/':return ev(n[1],x)/ev(n[2],x);case '^':return Math.pow(ev(n[1],x),ev(n[2],x));
      case 'fn':var f=F[n[1]];if(!f)throw 0;return f(ev(n[2],x));}}
    return function(x){return ev(ast,x);};}
  var root=document.getElementById('gcalc');if(!root)return;
  var COLORS=['#2563EB','#DC2626','#16A34A','#9333EA','#EA580C','#0891B2','#CA8A04','#DB2777'];
  var cv=root.querySelector('canvas'),ctx=cv.getContext('2d'),box=cv.parentNode,fnsEl=root.querySelector('.gc-fns'),readout=root.querySelector('.gc-read');
  var ADD=root.getAttribute('data-add')||'+ function',PH=root.getAttribute('data-ph')||'e.g. x^2',SEED=(root.getAttribute('data-seed')||'x^2|sin(x)').split('|');
  var funcs=[],DPR=Math.max(1,window.devicePixelRatio||1),W=0,H=0,view={cx:0,cy:0,scale:40};
  function resize(){var r=box.getBoundingClientRect();W=Math.max(50,r.width);H=Math.max(50,r.height);cv.width=W*DPR;cv.height=H*DPR;ctx.setTransform(DPR,0,0,DPR,0,0);draw();}
  function X2(x){return W/2+(x-view.cx)*view.scale;}function Y2(y){return H/2-(y-view.cy)*view.scale;}
  function pX(p){return view.cx+(p-W/2)/view.scale;}function pY(p){return view.cy-(p-H/2)/view.scale;}
  function nice(t){var u=t/view.scale,p=Math.pow(10,Math.floor(Math.log(u)/Math.LN10)),f=u/p,n=f<1.5?1:f<3.5?2:f<7.5?5:10;return n*p;}
  function fmt(v){var a=Math.abs(v);if(a!==0&&(a<1e-4||a>=1e5))return v.toExponential(0);return (Math.round(v*1e6)/1e6).toString();}
  function draw(){ctx.clearRect(0,0,W,H);var st=nice(70),x0=pX(0),x1=pX(W),y1=pY(0),y0=pY(H),ss=st/5;
    ctx.lineWidth=1;ctx.strokeStyle='#EEF1F5';
    for(var gx=Math.ceil(x0/ss)*ss;gx<=x1;gx+=ss){var px=X2(gx);ctx.beginPath();ctx.moveTo(px,0);ctx.lineTo(px,H);ctx.stroke();}
    for(var gy=Math.ceil(y0/ss)*ss;gy<=y1;gy+=ss){var py=Y2(gy);ctx.beginPath();ctx.moveTo(0,py);ctx.lineTo(W,py);ctx.stroke();}
    ctx.strokeStyle='#DDE2E9';ctx.fillStyle='#8A93A0';ctx.font='11px system-ui';ctx.textBaseline='top';
    for(var ax=Math.ceil(x0/st)*st;ax<=x1;ax+=st){var pxx=X2(ax);ctx.beginPath();ctx.moveTo(pxx,0);ctx.lineTo(pxx,H);ctx.stroke();if(Math.abs(ax)>1e-9){var ly=Math.min(Math.max(Y2(0)+3,2),H-14);ctx.fillText(fmt(ax),pxx+3,ly);}}
    ctx.textBaseline='alphabetic';
    for(var ay=Math.ceil(y0/st)*st;ay<=y1;ay+=st){var pyy=Y2(ay);ctx.beginPath();ctx.moveTo(0,pyy);ctx.lineTo(W,pyy);ctx.stroke();if(Math.abs(ay)>1e-9){var lx=Math.min(Math.max(X2(0)+4,2),W-32);ctx.fillText(fmt(ay),lx,pyy-3);}}
    ctx.strokeStyle='#8A93A0';ctx.lineWidth=1.5;var ya=Y2(0);if(ya>=0&&ya<=H){ctx.beginPath();ctx.moveTo(0,ya);ctx.lineTo(W,ya);ctx.stroke();}var xa=X2(0);if(xa>=0&&xa<=W){ctx.beginPath();ctx.moveTo(xa,0);ctx.lineTo(xa,H);ctx.stroke();}
    funcs.forEach(function(fn){if(!fn.f)return;ctx.strokeStyle=fn.color;ctx.lineWidth=2.2;ctx.beginPath();var pen=false,pv=null,mj=H*2;
      for(var px=0;px<=W;px++){var x=pX(px),y;try{y=fn.f(x);}catch(e){y=NaN;}if(!isFinite(y)){pen=false;pv=null;continue;}var py=Y2(y);if(!pen){ctx.moveTo(px,py);pen=true;}else{if(pv!=null&&Math.abs(py-pv)>mj)ctx.moveTo(px,py);else ctx.lineTo(px,py);}pv=py;}ctx.stroke();});}
  function comp(fn){var raw=(fn.expr||'').trim();if(!raw){fn.f=null;fn.row.classList.remove('gc-bad');return;}try{var g=compile(raw);g(1.2345);fn.f=g;fn.row.classList.remove('gc-bad');}catch(e){fn.f=null;fn.row.classList.add('gc-bad');}}
  function add(expr){var color=COLORS[funcs.length%COLORS.length],row=document.createElement('div');row.className='gc-fn';
    var sw=document.createElement('span');sw.className='gc-sw';sw.style.background=color;
    var yeq=document.createElement('span');yeq.className='gc-yeq';yeq.textContent='y =';
    var inp=document.createElement('input');inp.type='text';inp.spellcheck=false;inp.autocapitalize='off';inp.value=expr||'';inp.placeholder=PH;
    var del=document.createElement('button');del.className='gc-del';del.innerHTML='&times;';
    row.appendChild(sw);row.appendChild(yeq);row.appendChild(inp);row.appendChild(del);fnsEl.appendChild(row);
    var fn={expr:expr||'',color:color,f:null,row:row,input:inp};funcs.push(fn);comp(fn);
    inp.addEventListener('input',function(){fn.expr=inp.value;comp(fn);draw();});
    del.addEventListener('click',function(){var k=funcs.indexOf(fn);if(k>=0)funcs.splice(k,1);row.remove();draw();});
    sw.addEventListener('click',function(){var k=(COLORS.indexOf(fn.color)+1)%COLORS.length;fn.color=COLORS[k];sw.style.background=fn.color;draw();});draw();}
  root.querySelector('.gc-add').addEventListener('click',function(){add('');var l=funcs[funcs.length-1];if(l)l.input.focus();});
  var drag=null,pts={},pinch=null;
  cv.addEventListener('pointerdown',function(e){cv.setPointerCapture(e.pointerId);pts[e.pointerId]={x:e.clientX,y:e.clientY};var k=Object.keys(pts);if(k.length===2){drag=null;var a=pts[k[0]],b=pts[k[1]];pinch={d:Math.hypot(a.x-b.x,a.y-b.y),scale:view.scale};}else{drag={x:e.clientX,y:e.clientY};}});
  cv.addEventListener('pointermove',function(e){var r=cv.getBoundingClientRect();if(readout)readout.textContent='x: '+fmt(pX(e.clientX-r.left))+' , y: '+fmt(pY(e.clientY-r.top));
    if(pts[e.pointerId])pts[e.pointerId]={x:e.clientX,y:e.clientY};var k=Object.keys(pts);
    if(k.length===2&&pinch){var a=pts[k[0]],b=pts[k[1]],d=Math.hypot(a.x-b.x,a.y-b.y);view.scale=Math.min(1e7,Math.max(1e-6,pinch.scale*d/pinch.d));draw();return;}
    if(drag){view.cx-=(e.clientX-drag.x)/view.scale;view.cy+=(e.clientY-drag.y)/view.scale;drag.x=e.clientX;drag.y=e.clientY;draw();}});
  function up(e){delete pts[e.pointerId];if(Object.keys(pts).length<2)pinch=null;if(Object.keys(pts).length===0)drag=null;}
  cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);
  cv.addEventListener('wheel',function(e){e.preventDefault();var r=cv.getBoundingClientRect(),mx=e.clientX-r.left,my=e.clientY-r.top,ax=pX(mx),ay=pY(my),f=Math.exp(-e.deltaY*0.0015);view.scale=Math.min(1e7,Math.max(1e-6,view.scale*f));view.cx=ax-(mx-W/2)/view.scale;view.cy=ay+(my-H/2)/view.scale;draw();},{passive:false});
  function zoom(f){view.scale=Math.min(1e7,Math.max(1e-6,view.scale*f));draw();}
  root.querySelector('.gc-zin').addEventListener('click',function(){zoom(1.4);});
  root.querySelector('.gc-zout').addEventListener('click',function(){zoom(1/1.4);});
  root.querySelector('.gc-reset').addEventListener('click',function(){view={cx:0,cy:0,scale:40};draw();});
  window.addEventListener('resize',resize);
  SEED.forEach(function(s){if(s)add(s);});resize();
})();
</script>'''

def gc_html(L):
    return (f'<section id="gcalc" class="gc-root" data-add="{E(L["add"])}" data-ph="{E(L["ph"])}" data-seed="x^2|sin(x)">'
            '<div class="gc-wrap">'
            f'<div class="gc-side"><div class="gc-fns"></div><button class="gc-add" type="button">{E(L["add"])}</button>'
            f'<p class="gc-hint" style="font-size:12px;color:#6B7280;line-height:1.5;margin:2px 0 0">{L["hint"]}</p></div>'
            '<div class="gc-canv"><canvas></canvas>'
            f'<div class="gc-tools"><button class="gc-zin" type="button" title="{E(L["zin"])}">+</button>'
            f'<button class="gc-zout" type="button" title="{E(L["zout"])}">−</button>'
            f'<button class="gc-reset" type="button" title="{E(L["reset"])}">⟳</button></div>'
            f'<div class="gc-read">x: — , y: —</div></div>'
            '</div></section>')

# ---- 나라별 콘텐츠 (각 언어 고유 작성 → 중복 콘텐츠 회피) ----
def ko():
    L = dict(add='＋ 함수 추가', ph='예: x^2', zin='확대', zout='축소', reset='처음으로',
             hint='예: <b>x^2</b> · <b>sin(x)</b> · <b>2x+1</b> · <b>1/x</b> · <b>sqrt(x)</b> · <b>abs(x)</b>. 쓸 수 있는 것: + − × ÷ ^, sqrt·sin·cos·tan·abs·exp·ln·log, pi·e. 2x처럼 곱셈 기호 생략 가능.')
    title = '그래프 계산기 — 함수 그래프 그리기 (무료, 설치 없음) | 홍라이프 계산기'
    desc = '함수를 입력하면 그래프를 바로 그려주는 무료 그래프 계산기예요. 일차·이차함수, 삼각함수, 분수·지수·로그까지. 드래그로 이동, 손가락·휠로 확대. 초등학생도 알기 쉽게 설명했어요.'
    h1 = '그래프 계산기'
    lead = '함수를 적으면 그래프를 바로 그려줘요. 드래그로 움직이고, 휠이나 손가락으로 크게·작게.'
    faq = [
        ('그래프 계산기는 어떻게 쓰나요?', '왼쪽 칸에 y = 다음에 올 식을 적으면 돼요. 예를 들어 x^2 라고 적으면 포물선이 그려져요. "＋ 함수 추가"를 누르면 그래프를 여러 개 겹쳐 볼 수 있고, 그림을 손으로 끌면 이리저리 움직여요.'),
        ('x^2 는 무슨 뜻이에요?', 'x를 두 번 곱한다는 뜻이에요. x가 3이면 3×3=9. 이렇게 x를 두 번 곱하는 함수를 그리면 U자 모양(포물선)이 돼요. ^ 기호는 "거듭제곱"을 뜻해요. x^3 은 x를 세 번 곱하는 거예요.'),
        ('일차함수와 이차함수 그래프는 어떻게 달라요?', '일차함수(예: 2x+1)는 곧은 직선이에요. 이차함수(예: x^2)는 휘어진 U자 곡선이에요. 직선은 기울기만 있고, 곡선은 가장 낮은(또는 높은) 점이 하나 있어요.'),
        ('삼각함수 sin, cos 도 그릴 수 있나요?', '네. sin(x) 라고 적으면 물결처럼 오르락내리락하는 곡선이 그려져요. cos(x), tan(x) 도 돼요. 각도는 라디안(약 3.14가 180도)으로 계산해요.'),
        ('확대·축소는 어떻게 하나요?', '마우스 휠을 굴리거나, 휴대폰이면 두 손가락으로 벌리고 오므리면 돼요. 오른쪽 위의 + − 버튼을 눌러도 되고, ⟳ 버튼을 누르면 처음 크기로 돌아와요.'),
        ('무료인가요? 설치해야 하나요?', '완전 무료이고 설치도 필요 없어요. 인터넷 창에서 바로 써요. 로그인도 필요 없어요.'),
    ]
    art = ('<h2 id="how">그래프 계산기 쓰는 법 (아주 쉽게)</h2>'
        '<ol>'
        '<li><b>식을 적어요.</b> 왼쪽 칸에 <b>x^2</b> 처럼 적으면 바로 그려져요. (y = 는 이미 적혀 있어요.)</li>'
        '<li><b>여러 개 그려요.</b> "＋ 함수 추가"를 누르고 <b>sin(x)</b> 를 적으면 그래프가 하나 더 겹쳐요. 왼쪽 작은 네모를 누르면 색이 바뀌어요.</li>'
        '<li><b>움직이고 키워요.</b> 그림을 손으로 끌면 이동, 휠·손가락으로 확대·축소. ⟳ 로 처음으로.</li>'
        '</ol>'
        '<h2 id="ex">이렇게 적어보세요</h2>'
        '<ul>'
        '<li><b>x^2</b> → U자 포물선 (이차함수)</li>'
        '<li><b>2x+1</b> → 비스듬한 직선 (일차함수)</li>'
        '<li><b>sin(x)</b> → 물결 모양 (삼각함수)</li>'
        '<li><b>1/x</b> → 두 갈래로 갈라진 곡선 (반비례)</li>'
        '<li><b>sqrt(x)</b> → 옆으로 누운 반쪽 곡선 (제곱근)</li>'
        '<li><b>abs(x)</b> → V자 모양 (절댓값)</li>'
        '</ul>'
        '<h2 id="sym">쓸 수 있는 기호와 함수</h2>'
        '<ul>'
        '<li><b>+ − × ÷</b> : 더하기·빼기·곱하기·나누기 (곱하기는 * 또는 생략, 나누기는 /)</li>'
        '<li><b>^</b> : 거듭제곱. x^2 은 x를 두 번 곱하기, x^3 은 세 번.</li>'
        '<li><b>sqrt( )</b> 제곱근, <b>abs( )</b> 절댓값, <b>sin cos tan</b> 삼각함수</li>'
        '<li><b>exp( )</b> 자연지수, <b>ln( )</b> 자연로그, <b>log( )</b> 상용로그(밑 10)</li>'
        '<li><b>pi</b> (약 3.14), <b>e</b> (약 2.718) 같은 상수도 써요.</li>'
        '</ul>'
        '<p class="note">곱하기 기호는 생략해도 돼요. 2x 는 2×x, 3sin(x) 는 3×sin(x) 로 알아들어요.</p>'
        '<h2 id="tip">자주 하는 실수</h2>'
        '<ul>'
        '<li><b>괄호 짝.</b> sin(x 처럼 괄호를 안 닫으면 안 그려져요. sin(x) 로 꼭 닫아요.</li>'
        '<li><b>−3^2 와 (−3)^2 는 달라요.</b> −3^2 = −9 지만 (−3)^2 = 9 예요. 음수는 괄호로 묶어요.</li>'
        '<li><b>나누기 0.</b> 1/x 에서 x가 0이면 값이 없어서 그 자리는 비어 있어요.</li>'
        '</ul>'
        '<h2 id="faq">자주 묻는 질문</h2>'
        + ''.join(f'<h3>{E(q)}</h3><p>{a}</p>' for q, a in faq)
        + '<p class="note">2026년 11월 확인. 그래프는 브라우저 안에서 바로 계산해 그리며, 로그인이나 설치가 필요 없는 무료 도구예요.</p>')
    return L, title, desc, h1, lead, art, faq

LANGS = {'ko': ko}

def build_one(pkg_root, overlay_root, cc, maker):
    src = os.path.join(pkg_root, cc, 'gold.html') if cc == 'ko' else None
    # 템플릿: 해당 나라의 아무 완전 페이지 하나
    cdir = os.path.join(pkg_root, cc)
    if not os.path.isdir(cdir):
        print('skip (no pkg dir):', cc); return None
    tpl = None
    for f in sorted(os.listdir(cdir), key=lambda n: -os.path.getsize(os.path.join(cdir, n))):
        if f.endswith('.html') and f != 'index.html':
            h = open(os.path.join(cdir, f), encoding='utf-8').read()
            if '<div class="wrap">' in h and '<footer' in h and '</head>' in h:
                tpl = h; break
    if not tpl:
        print('skip (no template):', cc); return None
    L, title, desc, h1, lead, art, faq = maker()
    head = tpl[:tpl.index('</head>')]
    # head의 title/desc/canonical/og 교체
    url = f'{B}/{cc}/{SLUG}'
    head = re.sub(r'<title>.*?</title>', f'<title>{E(title)}</title>', head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{E(desc)}">', head, count=1)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', head, count=1)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', head, count=1)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{E(title)}">', head, count=1)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{E(desc)}">', head, count=1)
    head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', head)
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": h1, "url": url, "description": desc,
           "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "inLanguage": cc,
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": re.sub('<[^>]+>', '', q), "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in faq]}]
    ldtags = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    # brandbar(공유): </head> 다음 ~ <div class="wrap"> 전까지
    after_head = tpl[tpl.index('</head>') + len('</head>'):]
    wrap_i = after_head.index('<div class="wrap">')
    chrome_open = after_head[:wrap_i]  # <body ...> + brandbar
    # footer(공유)
    fm = re.search(r'<footer[\s>].*?</footer>', after_head, re.S)
    footer = fm.group(0) if fm else '<footer><nav class="sitelinks"><a href="/">Home</a></nav></footer>'
    body = (f'<header class="top"><div><h1>{E(h1)}</h1><p>{E(lead)}</p></div></header>'
            + gc_html(L)
            + '<article class="card help">' + art + '</article>')
    page = (head + ldtags + GCSS + '</head>' + chrome_open + '<div class="wrap">'
            + body + '</div>' + footer + '\n' + GJS + '\n</body>\n</html>\n')
    out = os.path.join(overlay_root, cc, SLUG)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(page)
    # 등록
    npj = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'new_pages.json')
    cur = json.load(open(npj, encoding='utf-8')) if os.path.exists(npj) else []
    if not any(p.get('url') == f'/{cc}/{SLUG}' for p in cur):
        cur.append({'url': f'/{cc}/{SLUG}', 'hub': f'/{cc}/index.html', 'after': f'/{cc}/index.html', 'label': h1})
        json.dump(cur, open(npj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('wrote', out, len(page), 'bytes')
    return out

if __name__ == '__main__':
    pkg_root = sys.argv[1] if len(sys.argv) > 1 else '/tmp/calc'
    overlay_root = sys.argv[2] if len(sys.argv) > 2 else 'overlay'
    only = sys.argv[3:] if len(sys.argv) > 3 else list(LANGS)
    for cc in only:
        if cc in LANGS:
            build_one(pkg_root, overlay_root, cc, LANGS[cc])
