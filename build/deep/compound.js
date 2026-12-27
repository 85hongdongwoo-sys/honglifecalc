(()=>{'use strict';
const $=i=>document.getElementById('x-'+i),root=document.getElementById('x-root');if(!root)return;
// 나라: 이름, 돈, 표기, 처음 금액, 매달, 이율
const C={US:['United States','USD','en-US',10000,500,7],GB:['United Kingdom','GBP','en-GB',5000,250,5],CA:['Canada','CAD','en-CA',10000,500,6],AU:['Australia','AUD','en-AU',10000,500,6],NZ:['New Zealand','NZD','en-NZ',10000,500,5],IE:['Ireland','EUR','en-IE',5000,300,4],SG:['Singapore','SGD','en-SG',10000,500,4],IN:['India','INR','en-IN',100000,5000,7],PH:['Philippines','PHP','en-PH',50000,3000,5],MY:['Malaysia','MYR','en-MY',10000,500,5],ZA:['South Africa','ZAR','en-ZA',20000,1000,8],NG:['Nigeria','NGN','en-NG',500000,50000,15],AE:['United Arab Emirates','AED','en-AE',10000,1000,5],SE:['Sweden','SEK','en-SE',50000,2000,5],DK:['Denmark','DKK','en-DK',50000,2000,5],NO:['Norway','NOK','en-NO',50000,2000,5],TR:['Türkiye','TRY','en-TR',50000,5000,30]};
const Q={m:[12,'month'],w:[52,'week'],f:[26,'two weeks'],d:[365,'day'],q:[4,'quarter'],y:[1,'year']},N={d:365,m:12,q:4,h:2,y:1,c:0},AL={uk:'GB'};
const D={cc:'US',md:'end',p:'10000',c:'500',q:'m',dir:'in',r:'7',y:'20',n:'m',g:'500000',at:'end',up:'0',tax:'0',inf:'0',fee:'0'};let S={...D};
const num=v=>{const x=parseFloat(String(v).replace(/[,\s%$€£₹₱₦]/g,''));return isFinite(x)?x:NaN},cn=()=>C[S.cc];
const mon=(x,d=0)=>isFinite(x)?x.toLocaleString(cn()[2],{style:'currency',currency:cn()[1],currencyDisplay:'narrowSymbol',minimumFractionDigits:d,maximumFractionDigits:d}):'—',f=(x,d=2)=>isFinite(x)?x.toLocaleString('en-US',{maximumFractionDigits:d}):'—';
const pl=(n,w)=>f(n,1)+' '+w+(Math.abs(n-1)<1e-9?'':'s');
// 한 번 넣는 간격마다의 이율로 굴린다. 돌려주는 것: 해마다 넣은 돈(put)·잔액(bal), 바닥난 때(out)
function run(o){const q=Q[o.q][0],n=N[o.n],r=(o.r-o.fee)/100;if(![o.p,o.c,o.r,o.y,o.up,o.fee].every(isFinite)||o.p<0||o.c<0||o.y<=0||o.y>100||r<=-1||o.r>500)return null;
const e=t=>n?Math.pow(1+r/n,n*t):Math.exp(r*t),i=e(1/q),T=Math.floor(o.y*q+1e-9),rest=o.y-T/q,s=o.dir=='out'?-1:1;let b=o.p,put=o.p,took=0,out=0,c=o.c;const A={at:[0],put:[o.p],bal:[o.p]};
for(let k=1;k<=T;k++){if(k>1&&(k-1)%q==0)c*=1+o.up/100;let x=s*c;if(s<0&&!out){const have=o.at=='beg'?b:b*i;if(c>have+1e-9){x=-Math.max(0,have);out=k/q}}else if(out)x=0;b=o.at=='beg'?(b+x)*i:b*i+x;if(b<1e-7)b=0;if(s>0)put+=x;else took-=x;if(k%q==0){A.at.push(k/q);A.put.push(put);A.bal.push(b)}}
if(rest>1e-9||T%q){b*=e(rest);A.at.push(o.y);A.put.push(put);A.bal.push(b)}
return{...A,end:b,putAll:put,took,out,eff:(e(1)-1)*100}}
const get=()=>({p:num(S.p),c:num(S.c),q:S.q,dir:S.md=='end'?S.dir:'in',r:num(S.r),y:num(S.y),n:S.n,at:S.at,up:num(S.up)||0,fee:num(S.fee)||0});
const net=(o,z)=>{const x=run(o);if(!x)return NaN;const g=x.end+x.took-x.putAll;return x.end-Math.max(0,g)*(z||0)/100};
function solve(k,lo,hi,o,goal,tax){const F=x=>net({...o,[k]:x},tax)-goal;let a=F(lo),b=F(hi);if(!(a<=0))return a>0?lo:NaN;if(!(b>=0))return NaN;for(let i=0;i<90;i++){const m=(lo+hi)/2;F(m)>=0?hi=m:lo=m}return hi}
let last='',res=null;
const row=(a,b)=>`<div><dt>${a}</dt><dd>${b}</dd></div>`;
function draw(){const tax=Math.min(100,Math.max(0,num(S.tax)||0)),inf=num(S.inf)||0,goal=num(S.g),o=get(),e=S.md;let big='',lab='',bad='';
for(const b of root.querySelectorAll('[data-md]'))b.setAttribute('aria-pressed',b.dataset.md==e);
$('w-g').hidden=e=='end';$('w-c').hidden=e=='pay';$('w-r').hidden=e=='rate';$('w-y').hidden=e=='time';$('dir').disabled=e!='end';$('dir').value=e=='end'?S.dir:'in';
if(e=='pay'){o.c=solve('c',0,Math.max(goal,1),{...o,c:0},goal,tax);lab=`Pay in every ${Q[S.q][1]}`;big=mon(o.c,2)}
if(e=='time'){let hi=100;const F=y=>net({...o,y},tax);let y=NaN;for(let k=1;k<=1200;k++)if(F(k/12)>=goal){y=k/12;break}o.y=o.p>=goal?NaN:y;const Y=Math.floor(y+1e-9),M=Math.round((y-Y)*12);lab='Time to reach the goal';big=isFinite(o.y)?[Y?pl(Y,'year'):'',M?pl(M,'month'):''].filter(Boolean).join(' '):'—';if(!isFinite(o.y))bad=o.p>=goal?'You already have the goal amount.':'These numbers do not reach the goal within 100 years.'}
if(e=='rate'){o.r=solve('r',0,200,o,goal,tax);lab='Yearly rate you need';big=isFinite(o.r)?f(o.r,2)+'%':'—'}
if(e!='end'&&!(goal>0))bad='Enter a goal amount above 0.';
if(!bad&&e=='pay'&&o.c===0&&net(o,tax)>goal*1.0001){big='No deposits needed';lab=`You will have ${mon(net(o,tax))}`}if(!bad&&e=='rate'&&o.r===0&&net(o,tax)>goal*1.0001)bad=`Your deposits alone reach the goal. You will have ${mon(net(o,tax))} with no interest.`;if(!bad&&e=='rate'&&!isFinite(o.r))bad='No rate up to 200% reaches this goal.';if(!bad&&e=='pay'&&!isFinite(o.c))bad='No regular payment falls inside this period. Try more years or pay more often.';if(!bad&&o.y>100)bad='Use up to 100 years.';if(!bad&&o.r>500)bad='Use a rate up to 500%.';
const x=res=bad?null:run(o);if(!x){$('out').innerHTML=`<div class="x-big"><span>${lab||'Final balance'}</span><b>—</b><span>${bad||'Enter the amounts, a rate and the number of years.'}</span></div>`;for(const i of['yt','cmp','rates','wait','note'])$(i).innerHTML='';last='';hook();return}
const gain=x.end+x.took-x.putAll,t=Math.max(0,gain)*tax/100,end=x.end-t,yr=f(o.y,2)+(o.y==1?' year':' years');
if(e=='end'){lab=`Balance after ${yr}`;big=mon(end)}
const eq=o.dir=='out',real=end/Math.pow(1+inf/100,o.y);
$('out').innerHTML=`<div class="x-big"><span>${lab}</span><b>${big}</b><span>${e=='end'?(eq?(x.out?`The money runs out after ${f(x.out,1)} years`:`${mon(x.took)} taken out on the way`):gain-t<0?`${mon(x.putAll)} paid in − ${mon(t-gain)} loss`:`${mon(x.putAll)} paid in + ${mon(gain-t)} interest`):`to have ${mon(goal)}${e=='time'?'':' in '+yr}`}</span></div><dl class="x-kv">`+(eq?row('Starting amount',mon(o.p))+row('Taken out',mon(x.took)):row('You pay in',mon(x.putAll)))+row(tax?'Interest before tax':'Interest earned',mon(gain))+(tax?row(`Tax on interest (${f(tax)}%)`,'−'+mon(t)):'')+row('Effective yearly rate',f(x.eff,3)+'%')+(inf?row(`Worth in today’s money`,mon(real)):'')+(x.eff>0?row('Doubling time',pl(Math.LN2/Math.log(1+x.eff/100),'year')):'')+'</dl>';
last=`${lab}: ${big}. Start ${mon(o.p)}, ${mon(o.c,2)} every ${Q[S.q][1]}${eq?' taken out':''}, ${f(o.r)}% a year, ${yr}.`;
$('yt').innerHTML=`<tr><th>Year</th><th>${eq?'Start of plan':'Paid in'}</th><th>Interest so far</th><th>Balance${tax?' before tax':''}</th></tr>`+x.at.map((a,i)=>{if(!i)return'';const tk=eq?null:x.put[i],took=eq?0:0;return`<tr><td>${f(a,2)}</td><td>${mon(eq?o.p:x.put[i])}</td><td>${eq?'':mon(x.bal[i]-x.put[i])}</td><td>${mon(x.bal[i])}</td></tr>`}).join('');
if(eq)$('yt').innerHTML=`<tr><th>Year</th><th>Balance</th></tr>`+x.at.map((a,i)=>i?`<tr><td>${f(a,2)}</td><td>${mon(x.bal[i])}</td></tr>`:'').join('');
const ns=[['y','Once a year'],['q','Every quarter'],['m','Every month'],['d','Every day'],['c','Continuously']];$('cmp').innerHTML='<tr><th>Interest added</th><th>Effective rate</th><th>Balance</th></tr>'+ns.map(([k,w])=>{const z=run({...o,n:k});return`<tr class="${k==o.n?'x-on':''}"><td>${w}</td><td>${f(z.eff,3)}%</td><td>${mon(net({...o,n:k},tax))}</td></tr>`}).join('');
$('rates').innerHTML='<tr><th>Yearly rate</th><th>Interest</th><th>Balance</th></tr>'+[-3,-2,-1,0,1,2,3].map(k=>+(o.r+k).toFixed(4)).filter(r=>r>=0).map(r=>{const z=run({...o,r}),v=net({...o,r},tax);return`<tr class="${r==+o.r.toFixed(4)?'x-on':''}"><td>${f(r)}%</td><td>${mon(v+z.took-z.putAll)}</td><td>${mon(v)}</td></tr>`}).join('');
const late=o.y>5&&!eq?run({...o,y:o.y-5}):null,lv=late?net({...o,y:o.y-5},tax):0;$('wait').innerHTML=late?`<b>${mon(end-lv)} less</b>That is what waiting five years costs: ${mon(lv)} instead of ${mon(end)}, although you pay in only ${mon(x.putAll-late.putAll)} less.`:'Enter more than five years, with money going in, to see this.';
$('note').textContent=S.fee!='0'&&num(S.fee)>0?`The ${f(num(S.fee))}% yearly fee is taken off the rate first.`:'';hook()}
// 아래 움직이는 그래프(money.js)에 넘기는 값
function hook(){const G=$('graph'),W=!!res&&get().dir!='out';G.hidden=!W;for(const q of root.querySelectorAll('.mv-row,.mv-box,.mv-note'))q.hidden=!W;window.HLMON=x=>mon(x);window.HLGROW=()=>res&&get().dir!='out'?{n:res.at.length-1,at:res.at,put:res.put,up:res.bal.map((b,i)=>b-res.put[i])}:null;const U=window.HLCUR=window.HLCUR||['',''];U[0]=mon(0).replace(/[\d.,\s\u00a0]+/,'')||'$';window.HLLOC=cn()[2];const h=document.getElementById('form');if(h)h.dispatchEvent(new Event('input'))}
const sym=()=>{for(const e of root.querySelectorAll('[data-sym]'))e.textContent=mon(0).replace(/[\d.,\s\u00a0]+/g,'')};
const fill=()=>{for(const k in D)if($(k)&&'value'in $(k))$(k).value=S[k];sym()},KEY='hl-ci',save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch{}};
const home=c=>{S.cc=c;const d=C[c];S.p=String(d[3]);S.c=String(d[4]);S.r=String(d[5]);S.g=String(d[3]*50)};
root.addEventListener('input',e=>{const k=e.target.id.replace(/^x-/,'');if(!(k in S))return;if(k=='cc'){home(e.target.value);fill()}else S[k]=e.target.value;draw();save()});
root.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.md){S.md=b.dataset.md;draw();save()}else if(b.dataset.y){S.y=b.dataset.y;$('y').value=S.y;draw();save()}else if(b.id=='x-print')print();else if(b.id=='x-reset'){const c=S.cc;S={...D};home(c);fill();draw();save()}else if(b.id=='x-copy'&&last){navigator.clipboard.writeText(last).then(()=>{b.textContent='Copied';setTimeout(()=>b.textContent='Copy result',1500)},()=>{})}else if(b.id=='x-csv'&&res){const w=get().dir=='out',t=(w?'Year\tBalance\n':'Year\tPaid in\tInterest\tBalance\n')+res.at.map((a,i)=>(w?[a,res.bal[i].toFixed(2)]:[a,res.put[i].toFixed(2),(res.bal[i]-res.put[i]).toFixed(2),res.bal[i].toFixed(2)]).join('\t')).join('\n');navigator.clipboard.writeText(t).then(()=>{b.textContent='Copied, paste into a sheet';setTimeout(()=>b.textContent='Copy table for Excel',1800)},()=>{})}});
$('cc').innerHTML=Object.entries(C).map(([k,v])=>`<option value="${k}">${v[0]} (${v[1]})</option>`).join('');
let o=null;try{o=JSON.parse(localStorage.getItem(KEY))}catch{}const H=location.hash.slice(1).toUpperCase(),hc=AL[H.toLowerCase()]||H;
if(o&&typeof o=='object'&&C[o.cc])for(const k in D)if(typeof o[k]=='string')S[k]=o[k];
if(!Q[S.q])S.q='m';if(!(S.n in N))S.n='m';if(!['end','pay','time','rate'].includes(S.md))S.md='end';
if(C[hc]){home(hc);history.replaceState(null,'',location.pathname+location.search)}else if(H=='DAILY'){S.n='d';S.md='end';history.replaceState(null,'',location.pathname+location.search)}else if(!o){const g=(navigator.languages||[]).map(x=>(x.split('-')[1]||'').toUpperCase()).find(x=>C[x]);home(g||'US')}
fill();draw();
})();
