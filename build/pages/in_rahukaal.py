"""India: Rahu Kaal today + Yamaganda, Gulika, Abhijit and day/night Choghadiya for any city.
No API: sunrise/sunset computed in the browser (NOAA solar position equations, zenith 90.833 = upper limb + refraction).
Segment tables: daytime (sunrise→sunset) and night (sunset→next sunrise) split into 8 equal parts (drikpanchang, hindutone).
Template: /in/electricity-cost-calculator.html (its noindex is removed – this page is meant to be indexed).
Writes overlay/in/rahu-kaal-today.html."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from enrich_lib import ORIG, OUT, TBL_CSS, TOP_CSS, table, faq_html

PATH = '/in/rahu-kaal-today.html'
URL = 'https://honglifecalc.com' + PATH
TITLE = 'Rahu Kaal Today – Rahu Kalam, Yamaganda, Gulika & Choghadiya Timings for Your City'
H1 = 'Rahu Kaal Today'
DESC = ('Rahu Kaal today for Delhi, Mumbai, Bengaluru, Chennai and 30 more cities – plus Yamaganda, Gulika Kaal, Abhijit Muhurat and '
        'day and night Choghadiya, worked out from your city\'s exact sunrise and sunset, with a live clock and countdown.')
DATE_EN = '4 December 2026'

CITIES = [('Delhi', 28.6139, 77.2090), ('Mumbai', 19.0760, 72.8777), ('Bengaluru', 12.9716, 77.5946), ('Chennai', 13.0827, 80.2707),
          ('Kolkata', 22.5726, 88.3639), ('Hyderabad', 17.3850, 78.4867), ('Pune', 18.5204, 73.8567), ('Ahmedabad', 23.0225, 72.5714),
          ('Jaipur', 26.9124, 75.7873), ('Lucknow', 26.8467, 80.9462), ('Kanpur', 26.4499, 80.3319), ('Nagpur', 21.1458, 79.0882),
          ('Indore', 22.7196, 75.8577), ('Bhopal', 23.2599, 77.4126), ('Patna', 25.5941, 85.1376), ('Varanasi', 25.3176, 82.9739),
          ('Surat', 21.1702, 72.8311), ('Vadodara', 22.3072, 73.1812), ('Coimbatore', 11.0168, 76.9558), ('Madurai', 9.9252, 78.1198),
          ('Kochi', 9.9312, 76.2673), ('Thiruvananthapuram', 8.5241, 76.9366), ('Visakhapatnam', 17.6868, 83.2185), ('Vijayawada', 16.5062, 80.6480),
          ('Bhubaneswar', 20.2961, 85.8245), ('Guwahati', 26.1445, 91.7362), ('Chandigarh', 30.7333, 76.7794), ('Amritsar', 31.6340, 74.8723),
          ('Dehradun', 30.3165, 78.0322), ('Srinagar', 34.0837, 74.7973), ('Raipur', 21.2514, 81.6296), ('Ranchi', 23.3441, 85.3096),
          ('Mysuru', 12.2958, 76.6394), ('Mangaluru', 12.9141, 74.8560), ('Ujjain', 23.1765, 75.7885), ('Haridwar', 29.9457, 78.1642)]

CSS = '''<style id="rk-css">
.app>#form,.app>#out{min-width:0;max-width:100%}@media(max-width:860px){section.app{grid-template-columns:minmax(0,1fr)!important}}#out{overflow:hidden}
.f small{display:block;color:var(--muted,#5B6B82);font-size:12.5px;margin-top:4px}
.rk-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px}
.rk-me{border:1px solid #C7CCF5;background:#fff;border-radius:10px;padding:8px 12px;font:inherit;font-size:14px;cursor:pointer;min-height:40px;color:#1E1B4B;width:100%}
.rk-live{display:inline-flex;flex-wrap:wrap;gap:6px;font-size:12.5px;font-weight:700;color:#3730A3;background:#EEF0FF;border:1px solid #D9DCFB;border-radius:999px;padding:3px 11px;margin:0 0 12px;max-width:100%}
.rk-hero{display:grid;grid-template-columns:minmax(0,1fr);justify-items:center;gap:12px;text-align:center;background:radial-gradient(120% 90% at 50% 0%,#4338CA 0%,#1E1B4B 70%);border-radius:20px;padding:16px;color:#fff}
.rk-dial{width:100%;max-width:330px;aspect-ratio:1}
.rk-dial svg{width:100%;height:100%;display:block}
.rk-arc{stroke-dasharray:1000;stroke-dashoffset:1000;animation:rkdraw 1.1s ease-out forwards}
@keyframes rkdraw{to{stroke-dashoffset:0}}
.rk-hand{transition:transform .6s}
.rk-sun{animation:rkglow 2.4s ease-in-out infinite}
@keyframes rkglow{50%{opacity:.75}}
.rk-now b{display:block;font-size:30px;line-height:1.1}
.rk-now span{display:block;font-size:14px;color:#C7D2FE;margin-top:4px}
.rk-pill{display:inline-block;margin-top:8px;border-radius:999px;padding:4px 12px;font-size:13px;font-weight:700}
.rk-cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:14px 0}
.rk-card{border-radius:14px;padding:10px 12px;border:1px solid #E3E6FB;background:#F7F8FF;min-width:0}
.rk-card span{display:block;font-size:12px;color:#5B6B82;font-weight:700;text-transform:uppercase;letter-spacing:.03em}
.rk-card b{display:block;font-size:18px;color:#1E1B4B;margin-top:2px}
.rk-card.bad{background:#FFF1F3;border-color:#FBD0D9}.rk-card.bad b{color:#9F1239}
.rk-card.good{background:#EEF2FF;border-color:#C7D2FE}.rk-card.good b{color:#3730A3}
.rk-h{font-size:16px;margin:18px 0 8px;color:#1E1B4B}
.rk-tl{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:3px}
.rk-tl div{border-radius:8px;padding:6px 2px;text-align:center;font-size:11px;color:#fff;min-width:0;animation:rkin .4s ease-out both;position:relative}
.rk-tl div b{display:block;font-size:12px;overflow:hidden;text-overflow:ellipsis}
.rk-tl div.now{outline:3px solid #FBBF24;outline-offset:1px}
@keyframes rkin{from{opacity:0;transform:translateY(6px)}}
.rk-leg{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:12px;color:#5B6B82;margin:8px 0}
.rk-leg i{display:inline-block;width:11px;height:11px;border-radius:3px;margin-right:5px;vertical-align:-1px}
.rk-wk{width:100%;border-collapse:collapse;font-size:14px}.rk-wk th,.rk-wk td{padding:7px 6px;border-bottom:1px solid #E6E8FB;text-align:left}
.rk-wk tr.today td{background:#EEF0FF;font-weight:700}
.rk-src{font-size:12.5px;color:#6e6e73;margin-top:12px}
@media(max-width:600px){.rk-row{grid-template-columns:minmax(0,1fr)}.rk-tl{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(prefers-reduced-motion:reduce){.rk-arc,.rk-tl div,.rk-sun{animation:none!important;stroke-dashoffset:0}}
</style>'''

OPTS = ''.join(f'<option value="{la},{lo}"{" selected" if n == "Delhi" else ""}>{n}</option>' for n, la, lo in CITIES)
FORM = f'''<form class="card" id="form" onsubmit="return false"><h2>City and date</h2>
<div class="rk-row"><label class="f"><span>City</span><select id="city">{OPTS}</select></label>
<label class="f"><span>Date</span><input id="day" type="date"></label></div>
<label class="f"><span>Not on the list?</span><button type="button" class="rk-me" id="me">📍 Use my location</button><small>Timings use Indian Standard Time (UTC+5:30). Your location is used only on this page and is not stored.</small></label>
</form><section class="card" id="out" aria-live="polite"><p>Working out today's timings …</p></section>'''

JS = r'''<script>
(function(){'use strict';
const $=id=>document.getElementById(id);
const TZ=5.5,R=Math.PI/180;
const WD=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
// eighth of daytime (1-8) by weekday, Sunday first
const RAHU=[8,2,7,5,6,4,3],YAMA=[5,4,3,2,1,7,6],GULI=[7,6,5,4,3,2,1];
// Choghadiya, slots 1-8, Sunday first (drikpanchang)
const DAYC=[['Udveg','Char','Labh','Amrit','Kaal','Shubh','Rog','Udveg'],['Amrit','Kaal','Shubh','Rog','Udveg','Char','Labh','Amrit'],['Rog','Udveg','Char','Labh','Amrit','Kaal','Shubh','Rog'],['Labh','Amrit','Kaal','Shubh','Rog','Udveg','Char','Labh'],['Shubh','Rog','Udveg','Char','Labh','Amrit','Kaal','Shubh'],['Char','Labh','Amrit','Kaal','Shubh','Rog','Udveg','Char'],['Kaal','Shubh','Rog','Udveg','Char','Labh','Amrit','Kaal']];
const NIGHTC=[['Shubh','Amrit','Char','Rog','Kaal','Labh','Udveg','Shubh'],['Char','Rog','Kaal','Labh','Udveg','Shubh','Amrit','Char'],['Kaal','Labh','Udveg','Shubh','Amrit','Char','Rog','Kaal'],['Udveg','Shubh','Amrit','Char','Rog','Kaal','Labh','Udveg'],['Amrit','Char','Rog','Kaal','Labh','Udveg','Shubh','Amrit'],['Rog','Kaal','Labh','Udveg','Shubh','Amrit','Char','Rog'],['Labh','Udveg','Shubh','Amrit','Char','Rog','Kaal','Labh']];
const CC={Amrit:['#4F46E5','Best'],Shubh:['#7C3AED','Good'],Labh:['#0EA5E9','Gain'],Char:['#6366F1','Neutral'],Udveg:['#F43F5E','Avoid'],Rog:['#E11D48','Avoid'],Kaal:['#475569','Avoid']};
// NOAA solar equations; returns [sunrise, sunset] in minutes after local midnight (IST)
function sun(y,m,d,lat,lon){const jd=Date.UTC(y,m-1,d,12)/864e5+2440587.5-TZ/24,T=(jd-2451545)/36525;
 const L0=(280.46646+T*(36000.76983+T*0.0003032))%360,M=357.52911+T*(35999.05029-0.0001537*T),e=0.016708634-T*(0.000042037+0.0000001267*T);
 const C=Math.sin(M*R)*(1.914602-T*(0.004817+0.000014*T))+Math.sin(2*M*R)*(0.019993-0.000101*T)+Math.sin(3*M*R)*0.000289;
 const om=125.04-1934.136*T,lam=L0+C-0.00569-0.00478*Math.sin(om*R);
 const eps=23+(26+(21.448-T*(46.815+T*(0.00059-T*0.001813)))/60)/60+0.00256*Math.cos(om*R);
 const dec=Math.asin(Math.sin(eps*R)*Math.sin(lam*R)),yy=Math.tan(eps*R/2)**2;
 const eot=4/R*(yy*Math.sin(2*L0*R)-2*e*Math.sin(M*R)+4*e*yy*Math.sin(M*R)*Math.cos(2*L0*R)-0.5*yy*yy*Math.sin(4*L0*R)-1.25*e*e*Math.sin(2*M*R));
 const ha=Math.acos(Math.cos(90.833*R)/(Math.cos(lat*R)*Math.cos(dec))-Math.tan(lat*R)*Math.tan(dec))/R,noon=720-4*lon-eot+TZ*60;
 return [noon-4*ha,noon+4*ha]}
const hm=x=>{x=((Math.round(x)%1440)+1440)%1440;let h=Math.floor(x/60),m=x%60,ap=h<12?'AM':'PM';h=h%12||12;return h+':'+String(m).padStart(2,'0')+' '+ap};
const dur=x=>{x=Math.max(0,Math.round(x));const h=Math.floor(x/60),m=x%60;return (h?h+'h ':'')+m+'m'};
function istNow(){const n=new Date(Date.now()+TZ*3600e3);return{y:n.getUTCFullYear(),m:n.getUTCMonth()+1,d:n.getUTCDate(),min:n.getUTCHours()*60+n.getUTCMinutes()+n.getUTCSeconds()/60}}
let lat=28.6139,lon=77.2090,place='Delhi',timer=null;
function calc(y,m,d){const dt=new Date(Date.UTC(y,m-1,d)),w=dt.getUTCDay(),[sr,ss]=sun(y,m,d,lat,lon),n2=new Date(Date.UTC(y,m-1,d+1)),[sr2]=sun(n2.getUTCFullYear(),n2.getUTCMonth()+1,n2.getUTCDate(),lat,lon);
 const dp=(ss-sr)/8,np=(sr2+1440-ss)/8,seg=k=>[sr+(k-1)*dp,sr+k*dp];
 return{w,sr,ss,sr2:sr2+1440,rahu:seg(RAHU[w]),yama:seg(YAMA[w]),guli:seg(GULI[w]),abhi:[sr+7*(ss-sr)/15,sr+8*(ss-sr)/15],
  day:DAYC[w].map((c,i)=>[c,sr+i*dp,sr+(i+1)*dp]),night:NIGHTC[w].map((c,i)=>[c,ss+i*np,ss+(i+1)*np])}}
function arc(cx,cy,r,a0,a1){const p=a=>[cx+r*Math.sin(a/1440*2*Math.PI),cy-r*Math.cos(a/1440*2*Math.PI)];const[x0,y0]=p(a0),[x1,y1]=p(a1),big=(a1-a0)%1440>720?1:0;return 'M'+x0.toFixed(1)+' '+y0.toFixed(1)+' A'+r+' '+r+' 0 '+big+' 1 '+x1.toFixed(1)+' '+y1.toFixed(1)}
function dial(c,nowMin){const S=300,C=150;let g='<svg viewBox="0 0 300 300" role="img" aria-label="24-hour clock with Rahu Kaal and Choghadiya">';
 g+='<circle cx="150" cy="150" r="128" fill="#0F0C2E" stroke="#6366F1" stroke-opacity=".5"/>';
 g+='<path d="'+arc(C,C,118,c.sr,c.ss)+'" stroke="#93C5FD" stroke-opacity=".45" stroke-width="18" fill="none"/>';
 c.day.concat(c.night).forEach(([n,a,b],i)=>{g+='<path class="rk-arc" style="animation-delay:'+(i*.05)+'s" d="'+arc(C,C,100,a,b-1)+'" stroke="'+CC[n][0]+'" stroke-width="16" fill="none"><title>'+n+' '+hm(a)+'–'+hm(b)+'</title></path>'});
 g+='<path class="rk-arc" d="'+arc(C,C,124,c.rahu[0],c.rahu[1])+'" stroke="#FB7185" stroke-width="7" stroke-linecap="round" fill="none"/>';
 for(let h=0;h<24;h+=3){const a=h*60/1440*2*Math.PI,x=C+140*Math.sin(a),y=C-140*Math.cos(a);g+='<text x="'+x.toFixed(0)+'" y="'+(y+4).toFixed(0)+'" fill="#C7D2FE" font-size="10" text-anchor="middle">'+(h%12||12)+(h<12?'a':'p')+'</text>'}
 const sa=((c.sr+c.ss)/2)/1440*2*Math.PI;g+='<circle class="rk-sun" cx="'+(C+80*Math.sin(sa)).toFixed(1)+'" cy="'+(C-80*Math.cos(sa)).toFixed(1)+'" r="9" fill="#FBBF24"/>';
 if(nowMin!=null){const a=nowMin/1440*360;g+='<g class="rk-hand" style="transform-origin:150px 150px;transform:rotate('+a.toFixed(2)+'deg)"><line x1="150" y1="150" x2="150" y2="30" stroke="#fff" stroke-width="3" stroke-linecap="round"/><circle cx="150" cy="30" r="4" fill="#FBBF24"/></g>'}
 g+='<circle cx="150" cy="150" r="54" fill="#1E1B4B"/><text x="150" y="146" fill="#fff" font-size="13" text-anchor="middle" font-weight="700">Sunrise '+hm(c.sr)+'</text><text x="150" y="164" fill="#C7D2FE" font-size="12" text-anchor="middle">Sunset '+hm(c.ss)+'</text></svg>';return g}
function draw(){const v=$('day').value.split('-').map(Number),[y,m,d]=v,c=calc(y,m,d),now=istNow(),isToday=now.y===y&&now.m===m&&now.d===d,nm=isToday?now.min:null;
 let st='';if(isToday){const [a,b]=c.rahu;st=nm<a?'<span class="rk-pill" style="background:#FDE68A;color:#78350F">Rahu Kaal starts in '+dur(a-nm)+'</span>':nm<b?'<span class="rk-pill" style="background:#FB7185;color:#fff">Rahu Kaal is on now – ends in '+dur(b-nm)+'</span>':'<span class="rk-pill" style="background:#A5B4FC;color:#1E1B4B">Rahu Kaal is over for today</span>'}
 let cur=null;if(isToday){if(nm<c.sr){const p=new Date(Date.UTC(y,m-1,d-1)),pc=calc(p.getUTCFullYear(),p.getUTCMonth()+1,p.getUTCDate());cur=pc.night.find(([,a,b])=>nm+1440>=a&&nm+1440<b)||null}else cur=c.day.concat(c.night).find(([,a,b])=>nm>=a&&nm<b)||null}
 let h='<span class="rk-live">📍 '+place+' · '+WD[c.w]+', '+d+' '+['January','February','March','April','May','June','July','August','September','October','November','December'][m-1]+' '+y+' · IST</span>';
 h+='<div class="rk-hero"><div class="rk-dial">'+dial(c,nm)+'</div><div class="rk-now"><span>Rahu Kaal</span><b>'+hm(c.rahu[0])+' – '+hm(c.rahu[1])+'</b>'+st+(cur?'<span>Now: <b style="display:inline;font-size:15px">'+cur[0]+' Choghadiya</b> ('+CC[cur[0]][1]+') until '+hm(cur[2])+'</span>':'')+'</div></div>';
 h+='<div class="rk-cards"><div class="rk-card bad"><span>Rahu Kaal</span><b>'+hm(c.rahu[0])+' – '+hm(c.rahu[1])+'</b></div><div class="rk-card bad"><span>Yamaganda</span><b>'+hm(c.yama[0])+' – '+hm(c.yama[1])+'</b></div>'
  +'<div class="rk-card bad"><span>Gulika Kaal</span><b>'+hm(c.guli[0])+' – '+hm(c.guli[1])+'</b></div><div class="rk-card good"><span>Abhijit Muhurat</span><b>'+hm(c.abhi[0])+' – '+hm(c.abhi[1])+'</b></div></div>';
 const tl=(L,lab)=>'<h3 class="rk-h">'+lab+'</h3><div class="rk-tl">'+L.map(([n,a,b],i)=>'<div class="'+(cur&&cur[1]===a?'now':'')+'" style="background:'+CC[n][0]+';animation-delay:'+(i*.04)+'s"><b>'+n+'</b>'+hm(a).replace(' ',' ')+'</div>').join('')+'</div>';
 h+=tl(c.day,'Day Choghadiya (sunrise to sunset)')+tl(c.night,'Night Choghadiya (sunset to next sunrise)');
 h+='<div class="rk-leg"><span><i style="background:#4F46E5"></i>Amrit – best</span><span><i style="background:#7C3AED"></i>Shubh – good</span><span><i style="background:#0EA5E9"></i>Labh – gain</span><span><i style="background:#6366F1"></i>Char – neutral, travel</span><span><i style="background:#F43F5E"></i>Udveg / Rog – avoid</span><span><i style="background:#475569"></i>Kaal – avoid</span></div>';
 let wk='<h3 class="rk-h">Rahu Kaal this week in '+place+'</h3><table class="rk-wk"><thead><tr><th>Day</th><th>Rahu Kaal</th><th>Sunrise · Sunset</th></tr></thead><tbody>';
 for(let i=0;i<7;i++){const t=new Date(Date.UTC(y,m-1,d+i)),k=calc(t.getUTCFullYear(),t.getUTCMonth()+1,t.getUTCDate());wk+='<tr class="'+(i===0?'today':'')+'"><td>'+WD[k.w].slice(0,3)+' '+t.getUTCDate()+'</td><td>'+hm(k.rahu[0])+' – '+hm(k.rahu[1])+'</td><td>'+hm(k.sr)+' · '+hm(k.ss)+'</td></tr>'}
 h+=wk+'</tbody></table>';
 h+='<p class="rk-src">Sunrise and sunset are calculated for the selected place with the NOAA solar position equations (upper edge of the sun, with refraction), so they can differ from a printed panchang by a minute or two. Traditional timings for cultural reference only.</p>';
 $('out').innerHTML=h}
const n=istNow();$('day').value=n.y+'-'+String(n.m).padStart(2,'0')+'-'+String(n.d).padStart(2,'0');
$('city').addEventListener('change',e=>{const[a,b]=e.target.value.split(',').map(Number);lat=a;lon=b;place=e.target.options[e.target.selectedIndex].text;draw()});
$('day').addEventListener('change',draw);
$('me').addEventListener('click',()=>{if(!navigator.geolocation)return;navigator.geolocation.getCurrentPosition(p=>{lat=p.coords.latitude;lon=p.coords.longitude;place='Your location';draw()},()=>{},{timeout:10000,maximumAge:600000})});
draw();timer=setInterval(()=>{if(document.visibilityState==='visible')draw()},60000);
})();
</script>'''

FAQ = [
 ("What time is Rahu Kaal today?",
  "It depends on your city, because it is worked out from local sunrise and sunset. Pick your city above: the page splits today's daylight into eight equal parts and shows the part that belongs to Rahu for today's weekday, with a live countdown."),
 ("How is Rahu Kaal calculated?",
  "Take the time from sunrise to sunset and divide it into eight equal parts. Rahu Kaal is the 8th part on Sunday, the 2nd on Monday, the 7th on Tuesday, the 5th on Wednesday, the 6th on Thursday, the 4th on Friday and the 3rd on Saturday. With sunrise at 6:00 AM and sunset at 6:00 PM each part is 90 minutes."),
 ("How long is Rahu Kaal?",
  "One eighth of the daytime. In Delhi that is about 78 minutes in December and January, when days are short, and about 104–105 minutes in June and July, when days are long. It is exactly 90 minutes only when the day is exactly 12 hours."),
 ("Is Rahu Kaal the same in every city?",
  "No. On 15 December 2026, for example, Rahu Kaal starts at 1:56 PM in Guwahati but at 3:18 PM in Mumbai, because the sun rises and sets about an hour later in the west of India. An all-India time can be off by 30 minutes or more."),
 ("Is there a Rahu Kaal at night?",
  "The Rahu Kaal most people follow is only in the daytime, between sunrise and sunset. Some traditions also mark a night period, but daily panchangs and this page show the daytime Rahu Kaal."),
 ("What should you avoid during Rahu Kaal?",
  "Traditionally people avoid starting something new – a journey, a business deal, a purchase of property, gold or a vehicle, a griha pravesh or an important application. Work that is already under way and daily routine are generally treated as fine."),
 ("Can I travel during Rahu Kaal?",
  "Many families avoid starting a journey during Rahu Kaal. If you must leave, some people start a little before it begins. Choghadiya is also commonly used to pick a travel time – Char and Labh are considered good for travel."),
 ("What are Yamaganda and Gulika Kaal?",
  "They are two more periods taken from the same eight parts of the day. Yamaganda is traditionally avoided for starting important work; Gulika Kaal is said to make things repeat, so some avoid it for sad events and prefer it for things they want more of."),
 ("What is Choghadiya?",
  "Choghadiya divides the day (sunrise to sunset) and the night (sunset to the next sunrise) into eight parts each. Amrit, Shubh, Labh and Char are considered good; Udveg, Rog and Kaal are avoided. It is widely used in Gujarat and Rajasthan to pick a time for travel, buying and starting work."),
 ("What is Abhijit Muhurat?",
  "It is the 8th of 15 equal parts of the daytime – roughly 24 minutes either side of local noon – and is traditionally treated as an auspicious window for most work. Many traditions do not use it on Wednesdays."),
 ("Why does the night Choghadiya go past midnight?",
  "Because the Hindu day runs from sunrise to sunrise. Night Choghadiya covers sunset until the next morning's sunrise, so the last slots fall after midnight on the calendar."),
 ("Why is my panchang one or two minutes different?",
  "Panchangs differ slightly in how they define sunrise (first edge of the sun or its centre) and in the exact place they use for a city. This page uses the first visible edge of the sun with normal atmospheric refraction for the coordinates of the city you choose."),
 ("What is Rahu Kaal called in other languages?",
  "Rahu Kalam or Rahukalam in Tamil, Telugu, Kannada and Malayalam, Rahu Kaal or Rahukaal in Hindi and Marathi, and Rahu Kaal in Gujarati and Bengali. They all mean the same period."),
]

ART = '''<p><b>In short:</b> choose your city and the clock fills in today's <b>Rahu Kaal</b> (outer red band), the eight <b>day and night Choghadiya</b> (coloured ring) and the sun's path. The white hand shows the time now in IST, and the countdown tells you when Rahu Kaal starts or ends. Below the clock you get Yamaganda, Gulika Kaal, Abhijit Muhurat and this week's Rahu Kaal.</p>
<h2 id="what">What is Rahu Kaal?</h2>
<p>Rahu Kaal (also written <b>Rahu Kalam</b>, <b>Rahukaal</b> or <b>Raahu Kaalam</b>) is a daily period of about an hour and a half that many Hindu families treat as inauspicious for starting new work. In Vedic astrology Rahu is a shadow planet – one of the two points where the paths of the Sun and the Moon cross – and each part of the day is linked to a planet. The part linked to Rahu is the one people avoid. It is followed especially closely in South India, but checked all over the country before journeys, purchases, ceremonies and important applications.</p>
<h2 id="how">How the timings are worked out</h2>
<ul><li><b>Daytime</b> = sunset − sunrise for your city and date. <b>One part</b> = daytime ÷ 8.</li>
<li><b>Rahu Kaal</b> = the weekday's part: Sun 8th · Mon 2nd · Tue 7th · Wed 5th · Thu 6th · Fri 4th · Sat 3rd.</li>
<li><b>Yamaganda</b>: Sun 5th · Mon 4th · Tue 3rd · Wed 2nd · Thu 1st · Fri 7th · Sat 6th. <b>Gulika</b>: Sun 7th · Mon 6th · Tue 5th · Wed 4th · Thu 3rd · Fri 2nd · Sat 1st.</li>
<li><b>Night Choghadiya</b> uses the night (sunset → next sunrise) ÷ 8.</li>
<li><b>Abhijit Muhurat</b> = 8th of 15 equal parts of the daytime.</li></ul>
<p>An easy way to remember the weekday order is the old line "<b>M</b>other <b>S</b>aw <b>F</b>ather <b>W</b>earing <b>T</b>he <b>T</b>urban <b>S</b>uitably" – Monday 2nd, Saturday 3rd, Friday 4th, Wednesday 5th, Thursday 6th, Tuesday 7th, Sunday 8th.</p>
<h3 id="table">Rahu Kaal by weekday (sunrise 6:00 AM, sunset 6:00 PM)</h3>
''' + table(['Weekday', 'Part of the day', 'Rahu Kaal', 'Yamaganda', 'Gulika Kaal'], [
    ['Monday', '2nd', '7:30 – 9:00 AM', '10:30 AM – 12:00 PM', '1:30 – 3:00 PM'],
    ['Tuesday', '7th', '3:00 – 4:30 PM', '9:00 – 10:30 AM', '12:00 – 1:30 PM'],
    ['Wednesday', '5th', '12:00 – 1:30 PM', '7:30 – 9:00 AM', '10:30 AM – 12:00 PM'],
    ['Thursday', '6th', '1:30 – 3:00 PM', '6:00 – 7:30 AM', '9:00 – 10:30 AM'],
    ['Friday', '4th', '10:30 AM – 12:00 PM', '3:00 – 4:30 PM', '7:30 – 9:00 AM'],
    ['Saturday', '3rd', '9:00 – 10:30 AM', '1:30 – 3:00 PM', '6:00 – 7:30 AM'],
    ['Sunday', '8th', '4:30 – 6:00 PM', '12:00 – 1:30 PM', '3:00 – 4:30 PM'],
]) + '''
<p>Real days are rarely exactly 12 hours, so the live clock above uses your city's actual sunrise and sunset.</p>
<h3 id="cities">Same day, different cities (Tuesday 15 December 2026)</h3>
''' + table(['City', 'Sunrise', 'Sunset', 'Rahu Kaal'], [
    ['Guwahati', '6:03 AM', '4:33 PM', '1:56 – 3:15 PM'],
    ['Kolkata', '6:09 AM', '4:54 PM', '2:13 – 3:34 PM'],
    ['Delhi', '7:06 AM', '5:26 PM', '2:51 – 4:09 PM'],
    ['Chennai', '6:23 AM', '5:45 PM', '2:54 – 4:20 PM'],
    ['Hyderabad', '6:38 AM', '5:44 PM', '2:58 – 4:21 PM'],
    ['Bengaluru', '6:34 AM', '5:56 PM', '3:05 – 4:30 PM'],
    ['Ahmedabad', '7:13 AM', '5:57 PM', '3:16 – 4:36 PM'],
    ['Mumbai', '7:04 AM', '6:03 PM', '3:18 – 4:41 PM'],
]) + '''
<p>All of India uses one clock (IST), but the sun reaches the north-east more than an hour before it reaches the west coast. That is why Rahu Kaal in Guwahati and Mumbai can be over an hour apart on the same day.</p>
<h3 id="months">How long Rahu Kaal lasts through the year (Delhi, 1st of each month in 2027)</h3>
''' + table(['Month', 'Sunrise', 'Sunset', 'Length of Rahu Kaal'], [
    ['January', '7:14 AM', '5:35 PM', '78 min'], ['February', '7:09 AM', '6:00 PM', '81 min'], ['March', '6:47 AM', '6:21 PM', '87 min'],
    ['April', '6:12 AM', '6:39 PM', '93 min'], ['May', '5:41 AM', '6:56 PM', '99 min'], ['June', '5:24 AM', '7:14 PM', '104 min'],
    ['July', '5:27 AM', '7:23 PM', '105 min'], ['August', '5:43 AM', '7:13 PM', '101 min'], ['September', '5:59 AM', '6:44 PM', '96 min'],
    ['October', '6:14 AM', '6:08 PM', '89 min'], ['November', '6:33 AM', '5:37 PM', '83 min'], ['December', '6:56 AM', '5:24 PM', '78 min'],
]) + '''
<h2 id="compare">Rahu Kaal, Yamaganda and Gulika compared</h2>
''' + table(['Period', 'Linked to', 'Traditional view', 'Often avoided for'], [
    ['Rahu Kaal', 'Rahu', 'Inauspicious for new beginnings', 'Journeys, deals, purchases, ceremonies, applications'],
    ['Yamaganda', 'Yama', 'Inauspicious', 'Starting important work, travel'],
    ['Gulika Kaal', 'Gulika (son of Saturn)', 'Whatever you start tends to repeat', 'Funerals and sad events; some choose it for good things they want again'],
    ['Abhijit Muhurat', 'Midday', 'Auspicious window', 'Used to start work when no other muhurat is available'],
]) + '''
<h2 id="chog">Choghadiya: meanings and how to use it</h2>
''' + table(['Choghadiya', 'Ruled by', 'Traditionally good for'], [
    ['Amrit', 'Moon', 'Best for all work'],
    ['Shubh', 'Jupiter', 'Ceremonies, marriage, worship'],
    ['Labh', 'Mercury', 'Business, study, buying'],
    ['Char', 'Venus', 'Travel'],
    ['Udveg', 'Sun', 'Avoid new work (government work is said to be fine)'],
    ['Rog', 'Mars', 'Avoid'],
    ['Kaal', 'Saturn', 'Avoid (except work meant to earn wealth)'],
]) + '''
<ul><li><b>Travel:</b> pick Char, Labh or Amrit and make sure it does not overlap Rahu Kaal.</li>
<li><b>Opening a shop or signing a deal:</b> Labh or Amrit.</li>
<li><b>Puja, engagement or naming ceremony:</b> Shubh or Amrit.</li>
<li><b>If two systems disagree</b> – for example a good Choghadiya that falls inside Rahu Kaal – most families give Rahu Kaal priority and wait until it ends.</li></ul>
<h2 id="names">Rahu Kaal in Indian languages</h2>
''' + table(['Language', 'Name', 'Often searched as'], [
    ['Hindi', 'राहु काल', 'aaj ka rahu kaal'], ['Marathi', 'राहू काळ', 'rahu kaal aaj'], ['Gujarati', 'રાહુ કાળ', 'aaj nu choghadiya'],
    ['Tamil', 'இராகு காலம்', 'indraya rahu kalam'], ['Telugu', 'రాహుకాలం', 'ee roju rahukalam'], ['Kannada', 'ರಾಹುಕಾಲ', 'indina rahukala'],
    ['Malayalam', 'രാഹുകാലം', 'innathe rahukalam'], ['Bengali', 'রাহুকাল', 'aajker rahukal'],
]) + '''
''' + faq_html(FAQ, heading='FAQ').replace('<h2 style="margin-top:22px">FAQ</h2>', '<h2 id="faq" style="margin-top:22px">FAQ</h2>') + f'''
<p class="note">Sources (checked {DATE_EN}): <a href="https://www.drikpanchang.com/tutorials/muhurat/daily/choghadiya-muhurat.html" rel="nofollow">Drik Panchang – Choghadiya tables</a>; <a href="https://hindutone.com/astrology/rahu-kalam-yamagandam-gulika-kalam-explained/" rel="nofollow">Rahu Kalam, Yamagandam and Gulika weekday tables</a>; <a href="https://gml.noaa.gov/grad/solcalc/calcdetails.html" rel="nofollow">NOAA solar calculation details</a>. City and month tables were calculated with the same formulas as the live clock. These are traditional timings, shown for cultural and religious reference only.</p>'''

TOC = [('form', 'Live clock'), ('what', 'What is Rahu Kaal'), ('how', 'How it works'), ('table', 'Weekday table'), ('cities', 'City comparison'),
       ('months', 'Length by month'), ('compare', 'Rahu, Yamaganda, Gulika'), ('chog', 'Choghadiya'), ('names', 'Names in Indian languages'), ('faq', 'FAQ')]


def main():
    s = open(os.path.join(ORIG, 'in/electricity-cost-calculator.html'), encoding='utf-8').read()
    old = 'https://honglifecalc.com/in/electricity-cost-calculator.html'
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + TITLE, s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + DESC, s, count=1)
    s = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + H1, s, count=1)
    s = s.replace(old, URL)
    assert old not in s
    s = re.sub(r'<meta name="(robots|googlebot)"[^>]*>', '', s)
    s = re.sub(r'<link rel="alternate" hreflang[^>]*>', '', s)
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": H1, "url": URL, "description": DESC,
           "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "inLanguage": "en-IN",
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Hong Life", "item": "https://honglifecalc.com/"},
              {"@type": "ListItem", "position": 2, "name": "India calculators", "item": "https://honglifecalc.com/in/"},
              {"@type": "ListItem", "position": 3, "name": H1, "item": URL}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in FAQ]}]
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    s = s.replace('</head>', ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)
                  + CSS + TOP_CSS + '</head>', 1)
    s = re.sub(r'<header class="hero">.*?</header>', '<header class="hero"><div class="in"><span class="year">🇮🇳 Live clock · your city\'s sunrise</span>'
               f'<h1>{H1}</h1><p>Rahu Kaal, Yamaganda, Gulika, Abhijit Muhurat and Choghadiya for today – on a live 24-hour clock with a countdown.</p></div></header>', s, count=1, flags=re.S)
    s = re.sub(r'<section class="app">.*?</section></section>', lambda m: '<section class="app">' + FORM + '</section>', s, count=1, flags=re.S)
    top = (f'<!--hl:deep--><div class="hl-by"><span>By <b>Hong Life Calculators</b></span><span>Checked <b>{DATE_EN}</b></span>'
           '<span>Method <b>sunrise–sunset ÷ 8</b></span></div><details class="card hl-toc" open><summary>On this page</summary><ol>'
           + ''.join(f'<li><a href="#{i}">{n}</a></li>' for i, n in TOC) + '</ol></details>')
    s = s.replace('<section class="app">', top + '<section class="app">', 1)
    s = re.sub(r'<article class="card help">.*?</article>', lambda m: '<article class="card help">' + TBL_CSS + ART + '</article>', s, count=1, flags=re.S)
    s = re.sub(r"<script>\n\(function\(\)\{'use strict';.*?</script>", lambda m: JS, s, count=1, flags=re.S)
    s = re.sub(r'<script src="/assets/hl-viz\.js[^"]*" defer></script>', '', s)
    assert 'RAHU=[8,2,7,5,6,4,3]' in s and 'id="city"' in s and 'id="chog"' in s and 'id="names"' in s and 'noindex' not in s
    out = os.path.join(OUT, PATH.lstrip('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    print(out, len(s))


main()
