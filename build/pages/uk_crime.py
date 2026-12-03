"""UK: Crime rate by postcode – crimes reported within 1 mile, from data.police.uk (Open Government Licence v3.0, called from
the browser, CORS ok) + postcodes.io (OGL) for postcode -> lat/lon. Radar-style animated map (no map tiles), category filter,
3-month trend, top streets, outcomes. Template: /uk/electricity-cost-calculator.html. Writes overlay/uk/crime-rate-by-postcode.html."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from enrich_lib import ORIG, OUT, TBL_CSS, TOP_CSS, table, faq_html

PATH = '/uk/crime-rate-by-postcode.html'
URL = 'https://honglifecalc.com' + PATH
TITLE = 'Crime Rate by Postcode – Crime Near Me Map with Latest Police Data (UK)'
H1 = 'Crime Rate by Postcode'
DESC = ('Type a postcode to see every crime reported to the police within 1 mile in the latest month: a live radar map, the most common '
        'crime types, the streets with the most reports, the 3-month trend and what happened to each case. Free, official police data.')
DATE_EN = '4 December 2026'

CSS = '''<style id="cr-css">
.app>#form,.app>#out{min-width:0;max-width:100%}@media(max-width:860px){section.app{grid-template-columns:minmax(0,1fr)!important}}#out{overflow:hidden}
.f small{display:block;color:var(--muted,#5B6B82);font-size:12.5px;margin-top:4px}
.cr-loc{display:flex;gap:8px;flex-wrap:wrap}.cr-loc input{flex:1 1 140px;min-width:0;text-transform:uppercase}
.cr-loc button,.cr-chip{border:1px solid #C7CCF5;background:#fff;border-radius:10px;padding:8px 12px;font:inherit;font-size:14px;cursor:pointer;min-height:40px;color:#1E1B4B}
.cr-loc button.pri{background:#4F46E5;border-color:#4F46E5;color:#fff;font-weight:700}
.cr-live{display:inline-flex;gap:6px;flex-wrap:wrap;font-size:12.5px;font-weight:700;color:#3730A3;background:#EEF0FF;border:1px solid #D9DCFB;border-radius:999px;padding:3px 11px;margin:0 0 12px;max-width:100%}
.cr-hero{display:grid;grid-template-columns:minmax(0,1fr);gap:14px;justify-items:center;text-align:center;background:linear-gradient(135deg,#1E1B4B,#312E81 60%,#4338CA);border-radius:20px;padding:16px;color:#fff}
.cr-radar{position:relative;width:100%;max-width:330px;aspect-ratio:1;margin:0 auto}
.cr-radar svg{position:absolute;inset:0;width:100%;height:100%}
.cr-sweep{position:absolute;inset:0;border-radius:50%;background:conic-gradient(from 0deg,rgba(165,180,252,.0) 0deg,rgba(165,180,252,.0) 300deg,rgba(165,180,252,.45) 360deg);animation:crspin 4s linear infinite;pointer-events:none}
@keyframes crspin{to{transform:rotate(360deg)}}
.cr-dot{opacity:0;animation:crpop .5s ease-out forwards}
@keyframes crpop{0%{opacity:0;r:9}60%{opacity:1}100%{opacity:.85}}
.cr-big{width:100%}.cr-big b{display:block;font-size:44px;line-height:1.05;letter-spacing:-.02em}
.cr-big .lab{font-size:14px;color:#C7D2FE}
.cr-big .chg{display:inline-block;margin-top:8px;font-size:13px;font-weight:700;border-radius:999px;padding:3px 10px;background:rgba(255,255,255,.14)}
.cr-kpi{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:12px}
.cr-kpi div{background:rgba(255,255,255,.1);border-radius:12px;padding:8px 10px;min-width:0}
.cr-kpi b{display:block;font-size:18px;overflow-wrap:anywhere}.cr-kpi span{font-size:11.5px;color:#C7D2FE}
.cr-chips{display:flex;flex-wrap:wrap;gap:6px;margin:14px 0 6px}
.cr-chip{min-height:32px;padding:4px 10px;font-size:13px;border-radius:999px;display:inline-flex;align-items:center;gap:6px;max-width:100%}
.cr-chip i{width:10px;height:10px;border-radius:50%;flex:0 0 10px}
.cr-chip.on{background:#1E1B4B;color:#fff;border-color:#1E1B4B}
.cr-h{font-size:16px;margin:18px 0 8px;color:#1E1B4B}
.cr-bars{display:grid;gap:7px}
.cr-bar{display:grid;grid-template-columns:minmax(0,170px) minmax(0,1fr) 46px;gap:8px;align-items:center;font-size:13.5px}
.cr-bar span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.cr-bar em{display:block;height:14px;border-radius:7px;transform-origin:left;animation:crgrow .8s ease-out both}
@keyframes crgrow{from{transform:scaleX(0)}}
.cr-bar b{text-align:right}
.cr-trend{display:flex;gap:10px;align-items:flex-end;height:120px;padding:6px 4px 0;border-bottom:1px solid #E0E3F5}
.cr-trend div{flex:1;text-align:center;font-size:12px;color:#5B6B82;min-width:0}
.cr-trend i{display:block;margin:0 auto 4px;width:70%;max-width:56px;border-radius:8px 8px 0 0;background:linear-gradient(#818CF8,#4F46E5);animation:crrise .8s ease-out both;transform-origin:bottom}
.cr-trend div.cur i{background:linear-gradient(#A78BFA,#7C3AED)}
@keyframes crrise{from{transform:scaleY(0)}}
.cr-trend b{display:block;color:#1E1B4B;font-size:13px}
.cr-list{list-style:none;padding:0!important;margin:0!important;display:grid;grid-template-columns:minmax(0,1fr);gap:6px}
.cr-list li{display:flex;justify-content:space-between;gap:10px;background:#F6F7FF;border:1px solid #E6E8FB;border-radius:10px;padding:8px 11px;font-size:14px}
.cr-list li span{min-width:0;overflow-wrap:anywhere}.cr-list li b{flex:0 0 auto}
.cr-err{background-color:#FFF4E5;border:1px solid #F5D9A8;border-radius:10px;padding:10px 12px;font-size:14px}
.cr-src{font-size:12.5px;color:#6e6e73;margin-top:12px}
.cr-load{display:flex;align-items:center;gap:10px;color:#3730A3}.cr-load i{width:18px;height:18px;border:3px solid #C7D2FE;border-top-color:#4F46E5;border-radius:50%;animation:crspin .8s linear infinite}
@media(max-width:640px){.cr-kpi{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.cr-bar{grid-template-columns:minmax(0,120px) minmax(0,1fr) 40px}}
@media(prefers-reduced-motion:reduce){.cr-sweep,.cr-dot,.cr-bar em,.cr-trend i{animation:none!important;opacity:1}}
</style>'''

FORM = '''<form class="card" id="form" onsubmit="return false"><h2>Your area</h2>
<label class="f"><span>Postcode (full postcode works best)</span><div class="cr-loc"><input id="pc" value="SW1A 1AA" autocomplete="postal-code" aria-label="Postcode"><button type="button" class="pri" id="go">Show crime</button><button type="button" id="me">📍 Near me</button></div>
<small>England, Wales and Northern Ireland. Your location is only used to look up the data and is not stored.</small></label>
<label class="f"><span>Month</span><select id="mo"><option value="">Latest month</option></select><small>Police forces publish each month's data about two months later.</small></label>
</form><section class="card" id="out" aria-live="polite"><p class="cr-load"><i></i>Loading the latest police data …</p></section>'''

JS = r'''<script>
(function(){'use strict';
const $=id=>document.getElementById(id);
const API='https://data.police.uk/api/';
const CAT={'violent-crime':['Violence & sexual offences','#7C3AED'],'anti-social-behaviour':['Anti-social behaviour','#6366F1'],'shoplifting':['Shoplifting','#0EA5E9'],
'other-theft':['Other theft','#38BDF8'],'theft-from-the-person':['Theft from the person','#F43F5E'],'vehicle-crime':['Vehicle crime','#F59E0B'],'burglary':['Burglary','#EC4899'],
'criminal-damage-arson':['Criminal damage & arson','#F97316'],'public-order':['Public order','#A855F7'],'drugs':['Drugs','#14B8A6'],'robbery':['Robbery','#E11D48'],
'bicycle-theft':['Bicycle theft','#22D3EE'],'possession-of-weapons':['Possession of weapons','#DC2626'],'other-crime':['Other crime','#94A3B8']};
const cat=k=>CAT[k]||[k.replace(/-/g,' '),'#94A3B8'];
const MN=['January','February','March','April','May','June','July','August','September','October','November','December'];
const mname=m=>{const [y,mo]=m.split('-');return MN[+mo-1]+' '+y};
const fmt=n=>Number(n).toLocaleString('en-GB');
let dates=[],pos=null,place='',data=null,filt='',busy=0;
function esc(s){return String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
async function geo(q){q=q.trim().replace(/\s+/g,'');if(!q)throw new Error('Type a postcode');const full=q.length>4;const r=await fetch('https://api.postcodes.io/'+(full?'postcodes/':'outcodes/')+encodeURIComponent(q));const j=await r.json();if(!r.ok||!j.result)throw new Error('Postcode not found');const x=j.result;
 if(x.latitude==null)throw new Error('No location for this postcode');const d=full?x.admin_district:(x.admin_district||[])[0];return{lat:x.latitude,lon:x.longitude,label:(full?x.postcode:x.outcode)+(d?' · '+d:''),country:full?x.country:(x.country||[])[0]}}
async function crimes(m){const r=await fetch(API+'crimes-street/all-crime?lat='+pos.lat.toFixed(5)+'&lng='+pos.lon.toFixed(5)+'&date='+m);if(r.status===503)throw new Error('Too many crimes in this area for one request – try a nearby full postcode');if(!r.ok)throw new Error('police data '+r.status);return r.json()}
function dist(a,b,c,d){const R=6371e3,p=Math.PI/180,x=(d-b)*p*Math.cos((a+c)/2*p),y=(c-a)*p;return Math.sqrt(x*x+y*y)*R}
function bearing(a,b,c,d){const p=Math.PI/180;return Math.atan2((d-b)*p*Math.cos(a*p),(c-a)*p)}
async function run(){const id=++busy;$('out').innerHTML='<p class="cr-load"><i></i>Loading the latest police data …</p>';
 try{if(!dates.length){dates=(await (await fetch(API+'crimes-street-dates')).json()).map(x=>x.date).sort().reverse();const s=$('mo');dates.slice(0,12).forEach(d=>{const o=document.createElement('option');o.value=d;o.textContent=mname(d);s.appendChild(o)})}
  if(!pos){const g=await geo($('pc').value);pos={lat:g.lat,lon:g.lon,country:g.country};place=g.label}
  if(pos.country==='Scotland'){$('out').innerHTML='<p class="cr-err">Police Scotland does not publish street-level crime on data.police.uk, so this map cannot show Scottish postcodes. Try a postcode in England, Wales or Northern Ireland.</p>';return}
  const m=$('mo').value||dates[0],i=dates.indexOf(m),ms=[m,dates[i+1],dates[i+2]].filter(Boolean);
  const res=await Promise.all(ms.map(x=>crimes(x).catch(e=>({err:e.message}))));
  if(res[0].err)throw new Error(res[0].err);
  data={m:ms,cur:res[0],hist:res.map((r,k)=>({m:ms[k],n:r.err?null:r.length}))};filt='';if(id===busy)draw()}
 catch(e){if(id===busy)$('out').innerHTML='<p class="cr-err">'+esc(e.message)+'. Check the postcode and try again.</p>'}}
function radar(list){const S=300,C=S/2,R=C-12,mile=1609.34;let g='<svg viewBox="0 0 '+S+' '+S+'" role="img" aria-label="Map of crimes within 1 mile"><defs><radialGradient id="crbg"><stop offset="0" stop-color="#312E81"/><stop offset="1" stop-color="#1E1B4B"/></radialGradient></defs>';
 g+='<circle cx="'+C+'" cy="'+C+'" r="'+R+'" fill="url(#crbg)" stroke="#A5B4FC" stroke-width="2" stroke-opacity=".9"/>';
 [.25,.5,.75].forEach(f=>{g+='<circle cx="'+C+'" cy="'+C+'" r="'+R*f+'" fill="none" stroke="#A5B4FC" stroke-opacity=".25" stroke-dasharray="3 4"/>'});
 g+='<line x1="'+C+'" y1="12" x2="'+C+'" y2="'+(S-12)+'" stroke="#A5B4FC" stroke-opacity=".18"/><line x1="12" y1="'+C+'" x2="'+(S-12)+'" y2="'+C+'" stroke="#A5B4FC" stroke-opacity=".18"/>';
 g+='<text x="'+(C+4)+'" y="'+(C-R*.5+12)+'" fill="#C7D2FE" font-size="10">½ mile</text><text x="'+(C+4)+'" y="24" fill="#C7D2FE" font-size="10">1 mile</text><text x="'+(C-4)+'" y="10" fill="#E0E7FF" font-size="11" text-anchor="end">N</text>';
 const rr=list.length>1500?2:list.length>600?2.6:3.4;const seen={};list.forEach(c=>{const la=+c.location.latitude,lo=+c.location.longitude,d=Math.min(dist(pos.lat,pos.lon,la,lo),mile),b=bearing(pos.lat,pos.lon,la,lo);
  const key=la+','+lo;seen[key]=(seen[key]||0)+1;const j=seen[key]>1?Math.min(seen[key],6)*1.3:0;
  const x=C+Math.sin(b)*d/mile*R+(j?Math.cos(seen[key])*j:0),y=C-Math.cos(b)*d/mile*R+(j?Math.sin(seen[key])*j:0);
  const deg=((b*180/Math.PI)+360)%360,delay=(deg/360*4).toFixed(2);
  g+='<circle class="cr-dot" cx="'+x.toFixed(1)+'" cy="'+y.toFixed(1)+'" r="'+rr+'" fill="'+cat(c.category)[1]+'" style="animation-delay:'+delay+'s"><title>'+esc(cat(c.category)[0]+' · '+c.location.street.name)+'</title></circle>'});
 g+='<circle cx="'+C+'" cy="'+C+'" r="6" fill="#fff"/><circle cx="'+C+'" cy="'+C+'" r="12" fill="none" stroke="#fff" stroke-opacity=".5"><animate attributeName="r" values="6;20;6" dur="2.4s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values=".7;0;.7" dur="2.4s" repeatCount="indefinite"/></circle></svg>';
 return '<div class="cr-radar">'+g+'<div class="cr-sweep"></div></div>'}
function draw(){const all=data.cur,list=filt?all.filter(c=>c.category===filt):all,n=all.length,prev=data.hist[1]&&data.hist[1].n;
 const by={};all.forEach(c=>by[c.category]=(by[c.category]||0)+1);const cats=Object.entries(by).sort((a,b)=>b[1]-a[1]);
 const [y,mo]=data.m[0].split('-');const days=new Date(+y,+mo,0).getDate();
 let h='<span class="cr-live">📍 '+esc(place)+' · '+mname(data.m[0])+' · within 1 mile</span>';
 if(!n){h+='<p class="cr-err">No crimes are listed within 1 mile for '+mname(data.m[0])+'. Either the area is very quiet, or the local police force has not sent data for this month (Greater Manchester Police data is often missing). Try another month.</p>';$('out').innerHTML=h;return}
 const chg=prev?Math.round((n-prev)/prev*100):null;
 h+='<div class="cr-hero">'+radar(list)+'<div class="cr-big"><span class="lab">Crimes reported within 1 mile'+(filt?' · '+esc(cat(filt)[0]):'')+'</span><b>'+fmt(list.length)+'</b><span class="lab">in '+mname(data.m[0])+' · about '+(list.length/days).toFixed(1)+' a day</span>'
  +(chg!==null&&!filt?'<br><span class="chg">'+(chg>0?'▲ ':chg<0?'▼ ':'■ ')+Math.abs(chg)+'% vs '+mname(data.m[1])+'</span>':'')
  +'<div class="cr-kpi"><div><span>Most common</span><b>'+esc(cat(cats[0][0])[0])+'</b></div><div><span>Share of total</span><b>'+Math.round(cats[0][1]/n*100)+'%</b></div><div><span>Crime types</span><b>'+cats.length+'</b></div></div></div></div>';
 h+='<div class="cr-chips" role="group" aria-label="Filter by crime type"><button type="button" class="cr-chip'+(filt?'':' on')+'" data-c="">All '+fmt(n)+'</button>'+cats.map(([k,v])=>'<button type="button" class="cr-chip'+(filt===k?' on':'')+'" data-c="'+k+'"><i style="background:'+cat(k)[1]+'"></i>'+esc(cat(k)[0])+' '+fmt(v)+'</button>').join('')+'</div>';
 const mx=cats[0][1];h+='<h3 class="cr-h">What was reported</h3><div class="cr-bars">'+cats.map(([k,v],i)=>'<div class="cr-bar"><span title="'+esc(cat(k)[0])+'">'+esc(cat(k)[0])+'</span><em style="width:'+(v/mx*100).toFixed(1)+'%;background:'+cat(k)[1]+';animation-delay:'+(i*.05)+'s"></em><b>'+fmt(v)+'</b></div>').join('')+'</div>';
 const H=data.hist.slice().reverse(),hm=Math.max(...H.map(x=>x.n||0),1);
 h+='<h3 class="cr-h">Last three months</h3><div class="cr-trend">'+H.map((x,i)=>'<div class="'+(i===H.length-1?'cur':'')+'"><b>'+(x.n==null?'–':fmt(x.n))+'</b><i style="height:'+((x.n||0)/hm*80+2).toFixed(0)+'px;animation-delay:'+(i*.12)+'s"></i>'+mname(x.m).replace(/ \d+$/,'')+'</div>').join('')+'</div>';
 const st={};list.forEach(c=>{const s=c.location.street.name.replace(/^On or near /,'');st[s]=(st[s]||0)+1});
 h+='<h3 class="cr-h">Streets with the most reports'+(filt?' ('+esc(cat(filt)[0])+')':'')+'</h3><ol class="cr-list">'+Object.entries(st).sort((a,b)=>b[1]-a[1]).slice(0,5).map(([s,v])=>'<li><span>'+esc(s)+'</span><b>'+fmt(v)+'</b></li>').join('')+'</ol>';
 const oc={};list.forEach(c=>{const o=c.outcome_status?c.outcome_status.category:'No outcome listed';oc[o]=(oc[o]||0)+1});
 h+='<h3 class="cr-h">What happened next (latest status)</h3><ol class="cr-list">'+Object.entries(oc).sort((a,b)=>b[1]-a[1]).slice(0,5).map(([s,v])=>'<li><span>'+esc(s)+'</span><b>'+Math.round(v/list.length*100)+'%</b></li>').join('')+'</ol>';
 h+='<p class="cr-src">Contains public sector information licensed under the Open Government Licence v3.0 (data.police.uk). Postcodes: postcodes.io. Crime locations are moved to the nearest of a set of anonymous map points, so a dot marks the street area, not an exact address. Counts are crimes reported, not the chance of being a victim.</p>';
 $('out').innerHTML=h;
 $('out').querySelectorAll('.cr-chip').forEach(b=>b.addEventListener('click',()=>{filt=b.dataset.c;draw()}))}
$('go').addEventListener('click',()=>{pos=null;run()});
$('pc').addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();pos=null;run()}});
$('mo').addEventListener('change',run);
$('me').addEventListener('click',()=>{if(!navigator.geolocation)return;navigator.geolocation.getCurrentPosition(p=>{pos={lat:p.coords.latitude,lon:p.coords.longitude};place='Your location';run()},()=>{$('out').innerHTML='<p class="cr-err">Location not allowed – type a postcode instead.</p>'},{timeout:10000,maximumAge:600000})});
run();
})();
</script>'''

FAQ = [
 ("How do I check the crime rate for a postcode?",
  "Type the postcode above. The page asks the police data service for every crime reported within one mile of that point in the chosen month and shows the total, the crime types, the streets with the most reports and the last three months."),
 ("Is there a free crime map for my area?",
  "Yes – this page is one. It uses the same street-level data the police publish on data.police.uk for England, Wales and Northern Ireland, and draws it on a radar map around your postcode so you can see where reports cluster."),
 ("Can I see crimes on my street?",
  "You can see crimes recorded 'on or near' your street. To protect victims, each crime is moved to the nearest of a list of anonymous map points, so a dot marks the street area, not a particular house. Look at the 'Streets with the most reports' list under the map."),
 ("Is this the crime rate per 1,000 people?",
  "No. It is the number of crimes reported within a one-mile circle. City centres look high because many people visit, shop and go out there without living there, so compare similar kinds of places – one high street with another, one housing estate with another."),
 ("How do I know if an area is safe?",
  "No single number can say that. Look at several months, compare with two or three nearby postcodes of the same kind, look at the types of crime rather than the total, and visit at different times of day. Busy shopping streets always show more theft and shoplifting than the quiet roads behind them."),
 ("Why is the latest month two months ago?",
  "Each police force checks its records before publishing, so data.police.uk usually releases a month's crimes about six to eight weeks after it ends. The month list above shows every month that is available."),
 ("Why are there no crimes for my postcode?",
  "Either very little was reported, or the force has not supplied that month. Police Scotland does not publish street-level data on data.police.uk, and Greater Manchester Police data has been missing for long periods. Try another month or a postcode in England, Wales or Northern Ireland."),
 ("How big is a one-mile radius?",
  "About 1.6 km in every direction – a circle roughly 3.2 km across, or about 8 square kilometres. In a city that usually covers the centre and several neighbourhoods around it; in a village it often takes in the whole village and some countryside."),
 ("Why is anti-social behaviour on a crime map?",
  "Anti-social behaviour reports – noise, rowdy groups, neighbour disputes – are published alongside crimes because they matter to people choosing where to live. Many of them are not crimes in law, which is why they are shown as their own category."),
 ("What does 'Violence and sexual offences' include?",
  "It is one police category covering offences against the person – from common assault and harassment to serious violence and sexual offences. It is often the biggest category in town centres."),
 ("How accurate is police crime data?",
  "It shows crimes recorded by the police, not every crime that happens – some are never reported. Locations are approximate by design, and outcomes are updated over time, so a case listed as 'Under investigation' may change later."),
 ("Can I use this before moving house?",
  "Yes, as one clue among several. Look at several months, compare with nearby areas, visit at different times of day and read the local police neighbourhood page. This page shows reported crime only; it is not a safety rating."),
 ("How do I report a crime?",
  "Call 999 in an emergency or if someone is in danger. For anything else call 101 or report online to your local police force. To report anonymously you can call Crimestoppers on 0800 555 111."),
]

ART = '''<p><b>In short:</b> enter a postcode and watch the radar fill up with every crime reported to the police within <b>one mile</b> in the latest month – one coloured dot per crime. Tap a crime type to see only those dots, then check the streets with the most reports, the three-month trend and what happened to each case.</p>
<h2 id="how">How the numbers work</h2>
<ul><li><b>Area</b>: a circle with a one-mile (1.6 km) radius around the middle of your postcode.</li>
<li><b>Count</b>: every crime and anti-social behaviour report the police published for that month inside the circle.</li>
<li><b>About … a day</b> = crimes in the month ÷ days in the month.</li>
<li><b>Change</b> = (this month − previous month) ÷ previous month.</li>
<li><b>Status</b>: the latest outcome the force has recorded for each crime, such as "Under investigation" or "Investigation complete; no suspect identified".</li></ul>
<h3 id="map">How to read the radar map</h3>
<ul><li>The white dot in the middle is your postcode. The dashed rings are ¼, ½ and ¾ of a mile; the outer ring is one mile.</li>
<li>North is at the top. Each coloured dot is one crime, coloured by type – tap a type above the bars to show only that type.</li>
<li>Several crimes at the same anonymous point are spread out slightly so you can see how many there are.</li></ul>
<h3 id="examples">Examples: city centres in September 2026</h3>
''' + table(['Postcode (area)', 'Crimes within 1 mile', 'Most common type'], [
    ['SW1A 1AA (Westminster, London)', '2,929', 'Other theft (541)'],
    ['B1 1BB (Birmingham)', '1,784', 'Violence & sexual offences (662)'],
    ['BS1 4DJ (Bristol)', '1,646', 'Violence & sexual offences (494)'],
    ['LS1 4AP (Leeds)', '1,496', 'Violence & sexual offences (402)'],
    ['CF10 1EP (Cardiff)', '1,300', 'Violence & sexual offences (353)'],
    ['NE1 8QH (Newcastle)', '1,067', 'Anti-social behaviour & violence (260 each)'],
]) + '''
<p>Busy centres always score high because of shops, nightlife and commuters. A quiet residential street a few miles away will usually show far fewer dots.</p>
<h3 id="westminster">One area in detail: Westminster (SW1A 1AA), September 2026</h3>
''' + table(['Crime type', 'Reports', 'Share'], [
    ['Other theft', '541', '18%'], ['Violence & sexual offences', '501', '17%'], ['Theft from the person', '472', '16%'],
    ['Anti-social behaviour', '412', '14%'], ['Shoplifting', '403', '14%'], ['Public order', '164', '6%'], ['Drugs', '138', '5%'],
    ['Vehicle crime', '92', '3%'], ['Robbery', '77', '3%'], ['Burglary', '52', '2%'], ['Bicycle theft', '30', '1%'],
    ['Other crime', '27', '1%'], ['Possession of weapons', '16', '1%'], ['Criminal damage & arson', '4', '0%'],
]) + '''
<p>In a tourist centre like this, thefts from bags and pockets lead the list. Burglary – the crime most home-buyers worry about – is only about 2% of reports.</p>
<h2 id="types">All 14 crime types in plain words</h2>
''' + table(['Police category', 'What it covers'], [
    ['Anti-social behaviour', 'Nuisance such as noise, rowdy groups, neighbour disputes and littering'],
    ['Violence and sexual offences', 'Assault, harassment, threats and sexual offences'],
    ['Other theft', 'Thefts not in another group, e.g. from a bag left on a table or a garden shed'],
    ['Theft from the person', 'Taking something directly from someone without force, such as pickpocketing'],
    ['Shoplifting', 'Theft from shops and stalls'],
    ['Burglary', 'Entering a home or business to steal'],
    ['Robbery', 'Taking property with force or the threat of force'],
    ['Vehicle crime', 'Theft of or from a vehicle, and interfering with one'],
    ['Bicycle theft', 'Theft of a bicycle'],
    ['Criminal damage and arson', 'Deliberately damaging or setting fire to property'],
    ['Drugs', 'Possession, supply and production of illegal drugs'],
    ['Public order', 'Behaviour that causes fear, alarm or distress'],
    ['Possession of weapons', 'Carrying a knife, firearm or other weapon'],
    ['Other crime', 'Everything else, such as fraud reported to local police'],
]) + '''
<h2 id="outcomes">What the case outcomes mean</h2>
''' + table(['Outcome shown', 'Meaning'], [
    ['Under investigation', 'The police are still working on it'],
    ['Investigation complete; no suspect identified', 'The case is closed because nobody could be identified'],
    ['Unable to prosecute suspect', 'A suspect was found but the case could not go to court, e.g. the victim did not support action'],
    ['Awaiting court outcome', 'Someone has been charged and the court has not decided yet'],
    ['Local resolution', 'Dealt with informally, for example an apology or repair agreed by the victim'],
    ['Offender given a caution', 'A formal warning instead of court'],
    ['Status update unavailable', 'The force has not sent an outcome'],
    ['No outcome listed', 'Usually anti-social behaviour, which has no outcome in this data'],
]) + '''
<h2 id="safe">Checking an area before you move</h2>
<ol><li>Look at three or more months – one month can be unusual (use the month list above).</li>
<li>Compare with two or three nearby postcodes of the same kind.</li>
<li>Look at the <b>type</b>, not only the total: shoplifting near a retail park says little about a quiet street behind it. For a home, burglary, vehicle crime and anti-social behaviour usually matter most.</li>
<li>Check the 'Streets with the most reports' list – are the reports on your street or on a busy road nearby?</li>
<li>Visit in the evening and at the weekend, and read the local police neighbourhood team's page.</li></ol>
<h2 id="missing">Why some areas show no crimes</h2>
<ul><li><b>Scotland</b>: Police Scotland does not publish street-level crime on data.police.uk.</li>
<li><b>Greater Manchester</b>: Greater Manchester Police data has been missing for long periods, so many Manchester postcodes show zero.</li>
<li><b>The newest month</b>: if one force is late, its area can be empty for that month – choose an earlier month.</li></ul>
<h2 id="report">Reporting a crime</h2>
<p>Call <b>999</b> in an emergency or if someone is in danger. For anything else call <b>101</b> or use your local force's online form. To report anonymously, call <b>Crimestoppers on 0800 555 111</b>.</p>
''' + faq_html(FAQ, heading='FAQ').replace('<h2 style="margin-top:22px">FAQ</h2>', '<h2 id="faq" style="margin-top:22px">FAQ</h2>') + f'''
<p class="note">Sources (checked {DATE_EN}): <a href="https://data.police.uk/docs/" rel="nofollow">data.police.uk API (Open Government Licence v3.0)</a>; <a href="https://data.police.uk/about/" rel="nofollow">data.police.uk – about the data, outcomes and location anonymisation</a>; <a href="https://postcodes.io/" rel="nofollow">postcodes.io (Open Government Licence)</a>. Example figures were taken from data.police.uk for September 2026. See also: <a href="/uk/washing-drying-forecast.html">Washing drying forecast by postcode</a>.</p>'''

TOC = [('form', 'Crime map'), ('how', 'How it works'), ('map', 'Reading the map'), ('examples', 'City examples'), ('westminster', 'One area in detail'),
       ('types', 'Crime types'), ('outcomes', 'Outcomes'), ('safe', 'Before you move'), ('missing', 'Missing data'), ('faq', 'FAQ')]


def main():
    s = open(os.path.join(ORIG, 'uk/electricity-cost-calculator.html'), encoding='utf-8').read()
    old = 'https://honglifecalc.com/uk/electricity-cost-calculator.html'
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + TITLE, s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + DESC, s, count=1)
    s = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + H1, s, count=1)
    s = s.replace(old, URL)
    assert old not in s
    s = re.sub(r'<link rel="alternate" hreflang[^>]*>', '', s)
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": H1, "url": URL, "description": DESC,
           "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "inLanguage": "en-GB",
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Hong Life", "item": "https://honglifecalc.com/"},
              {"@type": "ListItem", "position": 2, "name": "UK calculators", "item": "https://honglifecalc.com/uk/"},
              {"@type": "ListItem", "position": 3, "name": H1, "item": URL}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in FAQ]}]
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    s = s.replace('</head>', ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)
                  + CSS + TOP_CSS + '</head>', 1)
    s = re.sub(r'<header class="hero">.*?</header>', '<header class="hero"><div class="in"><span class="year">🇬🇧 Live police data · England, Wales & NI</span>'
               f'<h1>{H1}</h1><p>See every crime reported near a postcode last month on a live radar map – by type, by street and over three months.</p></div></header>', s, count=1, flags=re.S)
    s = re.sub(r'<section class="app">.*?</section></section>', lambda m: '<section class="app">' + FORM + '</section>', s, count=1, flags=re.S)
    top = (f'<!--hl:deep--><div class="hl-by"><span>By <b>Hong Life Calculators</b></span><span>Checked <b>{DATE_EN}</b></span>'
           '<span>Data <b>data.police.uk (OGL v3.0)</b></span></div><details class="card hl-toc" open><summary>On this page</summary><ol>'
           + ''.join(f'<li><a href="#{i}">{n}</a></li>' for i, n in TOC) + '</ol></details>')
    s = s.replace('<section class="app">', top + '<section class="app">', 1)
    s = re.sub(r'<article class="card help">.*?</article>', lambda m: '<article class="card help">' + TBL_CSS + ART + '</article>', s, count=1, flags=re.S)
    s = re.sub(r"<script>\n\(function\(\)\{'use strict';.*?</script>", lambda m: JS, s, count=1, flags=re.S)
    s = re.sub(r'<script src="/assets/hl-viz\.js[^"]*" defer></script>', '', s)
    assert 'crimes-street/all-crime' in s and 'id="pc"' in s and 'id="types"' in s and 'hl-viz' not in s
    out = os.path.join(OUT, PATH.lstrip('/'))
    open(out, 'w', encoding='utf-8').write(s)
    print(out, len(s))


main()
