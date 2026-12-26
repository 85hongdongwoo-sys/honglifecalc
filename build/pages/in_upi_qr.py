"""India: UPI QR code generator (upi://pay deep link) + printable A4/A5 standee PDF + UPI QR reader.
All in the browser (engine /assets/tools/qr/hlqr-pay.js + qrcode.js MIT + jsQR Apache-2.0, lazy).
Payload per NPCI "UPI Linking Specifications" ver 1.6 (Nov 2017): upi://pay?pa=&pn=&am=&cu=INR&tn= (space = %20, RFC 3986).
Safety tips: NPCI UPI Safety Shield. Limits: Google Pay India Help (standard UPI limits). Checked 18 Dec 2026.
Template: /in/electricity-cost-calculator.html. Writes overlay/in/upi-qr-code-generator.html."""
import json, os, re, sys
from urllib.parse import quote
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from enrich_lib import ORIG, OUT, TBL_CSS, TOP_CSS, table, faq_html

PATH = '/in/upi-qr-code-generator.html'
URL = 'https://honglifecalc.com' + PATH
TITLE = 'UPI QR Code Generator – Free, With Amount, Printable Standee'
H1 = 'UPI QR Code Generator'
DESC = ('Free UPI QR code generator: UPI ID and name, with or without amount. Download PNG, SVG or a printable '
        'A4/A5 standee PDF. Nothing is uploaded.')
DATE_EN = '18 December 2026'
SRC_SPEC = 'https://www.labnol.org/files/linking.pdf'
SRC_GPAY_DEV = 'https://developers.google.com/pay/india/api/android/in-app-payments'
SRC_SHIELD = 'https://npci.org.in/what-we-do/upi/upi-safety-shield'
SRC_LIMITS = 'https://support.google.com/pay/india/answer/7359498?hl=en-IN'


def enc(s):
    return quote(s, safe='')


def upi(pa, pn, am='', tn=''):
    return 'upi://pay?pa=' + enc(pa).replace('%40', '@') + '&pn=' + enc(pn) + ('&am=' + am if am else '') + '&cu=INR' + ('&tn=' + enc(tn) if tn else '')


EX = {
    'shop': upi('sharma.store@examplebank', 'Sharma General Store'),
    'tuition': upi('priya.tutor@examplebank', 'Priya Nair', '1500.00', 'Tuition January'),
    'society': upi('greenpark.rwa@examplebank', 'Green Park RWA', '2500.00', 'Flat B-204 maintenance'),
    'temple': upi('templetrust@examplebank', 'Sri Ganesh Temple Trust', '', 'Donation'),
}
assert EX['tuition'] == 'upi://pay?pa=priya.tutor@examplebank&pn=Priya%20Nair&am=1500.00&cu=INR&tn=Tuition%20January'


def code(s):
    return '<code class="pq-code">' + s.replace('&', '&amp;') + '</code>'


CSS = '''<style id="pq-css">
.app>#form,.app>#out{min-width:0;max-width:100%}@media(max-width:860px){section.app{grid-template-columns:minmax(0,1fr)!important}}
#out,#chkcard{overflow:hidden}
.f small{display:block;color:var(--muted,#5B6B82);font-size:12.5px;margin-top:2px}
.f input,.f select,.f textarea{width:100%;max-width:100%;box-sizing:border-box}
.pq-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px}
.pq-btn{font:inherit;font-weight:700;font-size:14.5px;padding:10px 14px;border-radius:10px;border:1px solid var(--accent,#1F5FD1);background:var(--accent,#1F5FD1);color:#fff;cursor:pointer;min-height:44px;max-width:100%}
.pq-btn.g{background:#fff;color:var(--accent,#1F5FD1)}.pq-btn:disabled{opacity:.45;cursor:not-allowed}
.pq-btns{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
.pq-seg{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:6px;margin-bottom:12px}
.pq-seg label{display:flex;gap:8px;align-items:flex-start;border:1px solid var(--line,#DCE2EC);border-radius:10px;padding:9px 10px;cursor:pointer;font-size:14px;min-width:0}
.pq-seg input{width:auto;margin-top:3px}
.pq-qr{display:grid;place-items:center;background:#fff;border:1px solid var(--line,#DCE2EC);border-radius:14px;padding:10px}
.pq-qr img{width:100%;max-width:300px;height:auto;image-rendering:pixelated;display:block}
.pq-empty{color:var(--muted,#5B6B82);text-align:center;padding:40px 10px;font-size:14.5px}
.pq-ok{background:#E9F7F0;border:1px solid #BFE6D2;color:#0B5E3F;border-radius:10px;padding:8px 12px;font-size:13.5px;margin:10px 0}
.pq-bad{background:#FDECEA;border:1px solid #F5C2BD;color:#8A1F17;border-radius:10px;padding:8px 12px;font-size:13.5px;margin:10px 0}
.pq-note{background:#FFF8E6;border:1px solid #F3DFA6;color:#6B4E00;border-radius:10px;padding:8px 12px;font-size:13px;margin:8px 0}
.pq-kv{display:grid;grid-template-columns:auto minmax(0,1fr);gap:4px 12px;font-size:14px;margin:10px 0}.pq-kv dt{color:var(--muted,#5B6B82)}.pq-kv dd{margin:0;font-weight:600;overflow-wrap:anywhere}
.pq-cc{width:100%;box-sizing:border-box;min-height:70px;font:13px/1.45 var(--mono,ui-monospace,Menlo,monospace);padding:10px;border:1px solid var(--line,#DCE2EC);border-radius:10px;background:#F7F9FC;color:var(--ink,#0E1A2E);resize:vertical;word-break:break-all}
.pq-h{font-size:15px;margin:16px 0 6px}
.pq-prev{display:block;width:100%;max-width:230px;margin:8px auto;border:1px solid var(--line,#DCE2EC);border-radius:6px;box-shadow:0 2px 10px rgba(10,20,40,.08)}
#chkcard{grid-column:1/-1}
.pq-code{display:block;font:12.5px/1.5 var(--mono,ui-monospace,Menlo,monospace);background:#F7F9FC;border:1px solid var(--line,#DCE2EC);border-radius:8px;padding:8px 10px;word-break:break-all;overflow-wrap:anywhere;margin:6px 0 12px}
#form [hidden],#out [hidden],#chkcard [hidden]{display:none!important}
.pq-local{display:inline-block;font-size:12.5px;font-weight:700;color:#0B5E3F;background:#E9F7F0;border:1px solid #BFE6D2;border-radius:999px;padding:3px 11px;margin:0 0 10px}
@media(max-width:600px){.pq-row,.pq-seg{grid-template-columns:minmax(0,1fr)}}
</style>'''

FORM = '''<form class="card" id="form" onsubmit="return false" autocomplete="off"><h2>Your UPI details</h2>
<span class="pq-local">Made in your browser · nothing is uploaded</span>
<label class="f"><span>UPI ID (VPA)</span><input id="pa" placeholder="yourname@bankhandle" spellcheck="false" autocapitalize="off" inputmode="email"><small>Copy it from the profile or bank-account screen of your UPI app.</small></label>
<label class="f"><span>Payee name</span><input id="pn" maxlength="50" placeholder="e.g. Sharma General Store"></label>
<div class="pq-seg" role="radiogroup" aria-label="Amount"><label><input type="radio" name="am" value="open" checked><span><b>Without amount</b><br>payer types it</span></label><label><input type="radio" name="am" value="fixed"><span><b>With fixed amount</b><br>same amount every scan</span></label></div>
<label class="f" id="amrow" hidden><span>Amount (₹)</span><input id="am" inputmode="decimal" placeholder="e.g. 499 or 1,500.50"></label>
<label class="f"><span>Note – optional</span><input id="tn" maxlength="50" placeholder="e.g. Tuition January"><small>Short text shown in many apps as the payment note. Up to 50 characters here.</small></label>
<p id="msg" aria-live="polite"></p>
</form><section class="card" id="out" aria-live="polite"><h2>Your UPI QR code</h2><div class="pq-qr"><div class="pq-empty" id="empty">Enter your UPI ID and name.<br>The QR code appears here straight away.</div><img id="qimg" alt="Generated UPI QR code" hidden></div>
<div id="chk"></div>
<dl class="pq-kv" id="sum" hidden></dl>
<h3 class="pq-h">UPI payment link</h3>
<textarea class="pq-cc" id="cc" readonly placeholder="upi://pay?..."></textarea>
<div class="pq-btns"><button type="button" class="pq-btn g" id="bcopy" disabled>Copy link</button><button type="button" class="pq-btn" id="bpng" disabled>Download PNG</button><button type="button" class="pq-btn g" id="bsvg" disabled>Download SVG</button></div>
<h3 class="pq-h">Printable standee</h3>
<div class="pq-row"><label class="f"><span>Paper size</span><select id="sz"><option value="a5">A5 – counter standee</option><option value="a4">A4 – wall or door</option></select></label>
<label class="f"><span>Heading</span><input id="hd" maxlength="40" value="Scan & pay with any UPI app"></label></div>
<label class="f" style="display:flex;gap:8px;align-items:center"><input type="checkbox" id="sid" checked style="width:auto"><span>Print the UPI ID under the QR</span></label>
<img class="pq-prev" id="prev" alt="Standee preview" hidden>
<div class="pq-btns"><button type="button" class="pq-btn" id="bpdf" disabled>Download standee (PDF)</button></div>
</section>
<section class="card" id="chkcard"><h2 id="reader">Read a UPI QR code from an image</h2>
<p style="margin:0 0 10px">Pick a photo or screenshot of a UPI QR, or paste a upi:// link, to see the UPI ID, name and amount inside it. This also runs only on your device.</p>
<textarea class="pq-cc" id="dc" placeholder="upi://pay?pa=..." spellcheck="false"></textarea>
<div class="pq-btns"><label class="pq-btn g" style="display:inline-flex;align-items:center">Choose QR image<input type="file" id="df" accept="image/*" hidden></label></div>
<div id="dco" aria-live="polite"></div></section>'''

JS = r'''<script src="/assets/tools/qr/hlqr-pay.js?v=1" defer></script>
<script>
document.addEventListener('DOMContentLoaded',function(){'use strict';
const $=id=>document.getElementById(id),P=window.HLPay;
let cur=null,qr=null,t=0,runId=0;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const inr=v=>'₹'+Number(v).toLocaleString('en-IN',{minimumFractionDigits:Number(v)%1?2:0,maximumFractionDigits:2});
const fixed=()=>document.querySelector('input[name="am"]:checked').value==='fixed';
function collect(){const errs=[],notes=[];const pa=$('pa').value.trim(),pn=$('pn').value.replace(/\s+/g,' ').trim(),tn=$('tn').value.replace(/\s+/g,' ').trim();
 if(/\s/.test(pa))errs.push('Remove the space inside the UPI ID – a UPI ID has no spaces.');else if(pa&&!P.vpaOk(pa))errs.push('That does not look like a UPI ID. It should be one word, then @, then the handle – for example yourname@bankhandle. Do not type a bank account number or IFSC here.');
 let am='';if(fixed()){am=P.inAmount($('am').value);if(am===null)errs.push('Amount: numbers only, at least ₹1 and up to 2 decimals – e.g. 499 or 1,500.50.');else if(!am&&pa&&pn)errs.push('Type the fixed amount, or switch to “Without amount”.');else if(am&&+am>100000)notes.push('This is above ₹1,00,000. Google Pay\'s help page gives ₹1 lakh in 24 hours as the standard limit for paying a person, so many payers cannot pay this in one go.')}
 return{ok:!!(pa&&pn&&P.vpaOk(pa)&&am!==null&&!(fixed()&&!am)&&!errs.length),missing:!pa||!pn,errs,notes,pa,pn,am,tn}}
function render(){const id=++runId,d=collect();$('amrow').hidden=!fixed();
 $('msg').innerHTML=d.errs.map(e=>'<span class="pq-bad" style="display:block">'+esc(e)+'</span>').join('')+d.notes.map(e=>'<span class="pq-note" style="display:block">'+esc(e)+'</span>').join('');
 if(!d.ok){cur=null;qr=null;$('qimg').hidden=true;$('empty').hidden=false;$('empty').innerHTML=d.missing?'Enter your UPI ID and name.<br>The QR code appears here straight away.':'Fix the field shown on the left.';
  $('cc').value='';$('sum').hidden=true;$('chk').innerHTML='';$('prev').hidden=true;['bcopy','bpng','bsvg','bpdf'].forEach(b=>$(b).disabled=true);return}
 const link=P.upi({pa:d.pa,pn:d.pn,am:d.am,tn:d.tn});
 P.ready().then(()=>{if(id!==runId)return;qr=P.make(link,'M');cur={d,link};
  const cv=P.canvas(qr,{px:1024,margin:4});$('qimg').src=cv.toDataURL('image/png');$('qimg').hidden=false;$('empty').hidden=true;$('cc').value=link;
  $('sum').innerHTML='<dt>Pays to</dt><dd>'+esc(d.pa)+'</dd><dt>Name</dt><dd>'+esc(d.pn)+'</dd><dt>Amount</dt><dd>'+(d.am?inr(d.am)+' (fixed)':'open – payer types it')+'</dd>'+(d.tn?'<dt>Note</dt><dd>'+esc(d.tn)+'</dd>':'');$('sum').hidden=false;
  ['bcopy','bpng','bsvg','bpdf'].forEach(b=>$(b).disabled=false);$('chk').innerHTML='<div class="pq-note">Checking the QR…</div>';
  standee(2,true).then(c=>{if(id===runId){$('prev').src=c.toDataURL('image/jpeg',.85);$('prev').hidden=false}});
  P.read(cv).then(txt=>{if(id!==runId)return;$('chk').innerHTML=txt===link?'<div class="pq-ok">Checked: the QR was read back and matches the UPI link exactly. Now scan it once with your own UPI app before printing.</div>':'<div class="pq-bad">The QR could not be read back. Try again or shorten the note.</div>'}).catch(()=>{$('chk').innerHTML=''})})}
function sched(){clearTimeout(t);t=setTimeout(render,220)}
['pa','pn','am','tn'].forEach(i=>$(i).addEventListener('input',sched));document.querySelectorAll('input[name="am"]').forEach(r=>r.addEventListener('change',render));
const rePrev=()=>{if(cur)standee(2,true).then(c=>{$('prev').src=c.toDataURL('image/jpeg',.85)})};['hd','sid','sz'].forEach(i=>{$(i).addEventListener('input',rePrev);$(i).addEventListener('change',rePrev)});
function fname(ext){return 'upi-qr-'+(cur.d.pn||'upi').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,30).replace(/^$/,'code')+(cur.d.am?'-'+cur.d.am.replace(/\.00$/,''):'')+'.'+ext}
$('bcopy').addEventListener('click',()=>{if(!cur)return;P.copy(cur.link).then(ok=>{$('bcopy').textContent=ok?'Copied!':'Select and copy';setTimeout(()=>$('bcopy').textContent='Copy link',1800)})});
$('bpng').addEventListener('click',()=>{if(!qr)return;P.blob(P.canvas(qr,{px:1024,margin:4})).then(b=>P.download(b,fname('png')))});
$('bsvg').addEventListener('click',()=>{if(!qr)return;P.download(new Blob([P.svg(qr,{size:1024})],{type:'image/svg+xml'}),fname('svg'))});
/* standee: A5 148×210 or A4 210×297 mm; layout in fractions of the page width */
function geo(){const a4=$('sz').value==='a4',w=a4?210:148,h=a4?297:210,qs=w*0.66;return{w,h,qs,qx:(w-qs)/2,qy:w*0.37}}
function standee(s,withQR){return Promise.resolve().then(()=>{const d=cur.d,g=geo(),u=g.w/148,W=g.w*s,H=g.h*s,cv=document.createElement('canvas');cv.width=Math.round(W);cv.height=Math.round(H);const c=cv.getContext('2d');
 c.fillStyle='#ffffff';c.fillRect(0,0,W,H);c.fillStyle='#14213D';c.fillRect(0,0,W,34*u*s);c.fillStyle='#F59E0B';c.fillRect(0,34*u*s,W,1.6*u*s);
 c.textBaseline='middle';c.fillStyle='#ffffff';P.fitText(c,$('hd').value.trim()||'Scan & pay with any UPI app',W/2,17*u*s,W-20*u*s,11*u*s,'800');
 c.fillStyle='#14213D';P.fitText(c,d.pn,W/2,45*u*s,W-20*u*s,9*u*s,'700');
 c.strokeStyle='#14213D';c.lineWidth=0.9*u*s;const r=4*u*s,x=(g.qx-3.5*u)*s,y=(g.qy-3.5*u)*s,w=(g.qs+7*u)*s;c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+w,r);c.arcTo(x+w,y+w,x,y+w,r);c.arcTo(x,y+w,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath();c.stroke();
 if(withQR&&qr){const q=P.canvas(qr,{px:Math.round(g.qs*s),margin:4});c.imageSmoothingEnabled=false;c.drawImage(q,g.qx*s,g.qy*s,g.qs*s,g.qs*s)}
 let yy=g.qy+g.qs+11*u;
 if($('sid').checked){c.fillStyle='#3B4A63';P.fitText(c,'UPI ID: '+d.pa,W/2,yy*s,W-20*u*s,5.2*u*s,'600');yy+=8*u}
 c.fillStyle='#0E1A2E';P.fitText(c,d.am?'Amount: '+inr(d.am)+(d.tn?' · '+d.tn:''):'Enter the amount in your UPI app',W/2,yy*s,W-20*u*s,6.4*u*s,'700');yy+=9*u;
 c.fillStyle='#3B4A63';['Check the name shown in your app before you enter your UPI PIN.','You never need to scan a QR code to receive money.'].forEach((l,i)=>P.fitText(c,l,W/2,(yy+i*6*u)*s,W-22*u*s,3.9*u*s,'500'));
 return cv})}
$('bpdf').addEventListener('click',()=>{if(!cur)return;$('bpdf').disabled=true;const g=geo();standee(8,false).then(cv=>P.jpegBytes(cv,.9).then(j=>{
 const pdf=P.pdf({wMm:g.w,hMm:g.h,jpeg:j,jw:cv.width,jh:cv.height,q:qr,qrX:g.qx,qrY:g.qy,qrSize:g.qs,margin:4,title:'UPI QR '+cur.d.pn});
 P.download(new Blob([pdf],{type:'application/pdf'}),fname('pdf').replace('upi-qr-','upi-standee-'+$('sz').value+'-'))})).finally(()=>{$('bpdf').disabled=false})});
/* reader */
const NM={pa:'UPI ID (pa)',pn:'Name (pn)',am:'Amount (am)',cu:'Currency (cu)',tn:'Note (tn)',mc:'Merchant code (mc)',tr:'Transaction ref (tr)',tid:'Transaction ID (tid)',mode:'Mode',url:'URL',mam:'Minimum amount (mam)',orgid:'Org ID',sign:'Signature'};
function decode(txt){txt=String(txt||'').trim();if(!txt){$('dco').innerHTML='';return}const p=P.parseUPI(txt);
 if(!p){$('dco').innerHTML=/^0002/.test(txt)?'<div class="pq-note">This looks like an EMV payment QR (for example Bharat QR), not a upi:// link. Scan it with your UPI app to see the payee.</div>':'<div class="pq-bad">This is not a UPI payment QR. Its text is: '+esc(txt.slice(0,200))+'</div>';return}
 let h=(p._action!=='pay'?'<div class="pq-note">This is a upi://'+esc(p._action)+' link, not a normal pay request.</div>':'')+(p.mc||p.tr||p.sign?'<div class="pq-note">It carries merchant fields (merchant code, reference or signature) – it was most likely issued by a bank or payment company.</div>':'');
 h+='<dl class="pq-kv">';Object.keys(p).filter(k=>k!=='_action').forEach(k=>{h+='<dt>'+esc(NM[k]||k)+'</dt><dd>'+esc(p[k])+'</dd>'});$('dco').innerHTML=h+'</dl>'}
$('dc').addEventListener('input',()=>decode($('dc').value));
$('df').addEventListener('change',e=>{const f=e.target.files&&e.target.files[0];if(!f)return;const u=URL.createObjectURL(f),im=new Image();im.onload=()=>{P.read(im).then(t=>{URL.revokeObjectURL(u);if(t){$('dc').value=t;decode(t)}else $('dco').innerHTML='<div class="pq-bad">No readable QR code found in that image. Try a closer, sharper photo without glare.</div>'})};im.src=u});
render();
});
</script>'''

FAQ = [
 ('Is this UPI QR code generator free and safe?',
  'Yes, it is free and needs no sign-up. The QR is built in your browser, so your UPI ID, name and amount are not sent to any server. A payment QR only says where money should go; nobody can take money out of your account by scanning it.'),
 ('How do I make a UPI QR code with a fixed amount?',
  'Choose “With fixed amount”, type the amount (for example 1500) and, if you like, a short note. The amount goes into the QR as am=1500.00. Use it for fees, rent, maintenance or any bill that is always the same.'),
 ('Can I generate a UPI QR code for my bank account?',
  'You need the UPI ID that is linked to that account. Open your bank\'s app or any UPI app where the account is added and look at the profile or bank-account screen. Paste that ID here. This page does not take an account number and IFSC.'),
 ('Does a UPI QR code expire?',
  'A QR made here has no date inside it. It keeps working as long as the UPI ID is active and linked to an account. If you delete or change the UPI ID, make a new QR and replace the printed one.'),
 ('Is it safe to share my UPI QR code?',
  'Sharing it lets people pay you; it does not let them take money. But anyone who scans it can read the UPI ID and name inside. If your UPI ID is your mobile number, the number is visible too. If that bothers you, create a UPI ID without your number in your UPI app and use that.'),
 ('Can I get someone\'s phone number from a UPI QR code?',
  'Only if their UPI ID contains it. The QR holds exactly the UPI ID, name and optional amount and note – nothing about the bank account, IFSC or balance. Use the reader on this page to see what any UPI QR contains.'),
 ('How much can I pay through a UPI QR code?',
  'According to Google Pay\'s help page on standard UPI limits, person-to-person payments are capped at ₹1 lakh from one bank account in 24 hours, and 20 successful payments in 24 hours. Payments to verified merchants can have higher limits by category. Your bank can set lower limits.'),
 ('Why is my UPI QR code not working?',
  'The usual causes are a typo in the UPI ID, an ID that has been removed, a print that is too small or blurred, or a logo or sticker covering part of the code. Scan it with your own app: if the app says the UPI ID is invalid, check the ID; if it does not scan at all, reprint it larger.'),
 ('Can I put a logo or my photo in the middle?',
  'This page does not, on purpose. A logo hides part of the code and the scan then depends on error correction. For a shop counter, a clean black-and-white QR with the name printed above it scans faster on old phones.'),
 ('What is the difference between a UPI ID and a UPI QR code?',
  'The UPI ID (like name@handle) is your payment address. The QR is a picture of a upi://pay link that contains that ID plus your name and, optionally, an amount and note. Scanning saves the payer from typing your ID.'),
 ('Is this the same as Bharat QR or a merchant QR from my bank?',
  'No. A merchant QR from a bank or payment company is issued when your business is onboarded and can carry a merchant code, a transaction reference or a digital signature. Bharat QR is a separate format. This page makes the plain UPI QR that an individual or small shop can print.'),
 ('How do I send my UPI QR code on WhatsApp?',
  'Download the PNG and send it as a photo, or send the upi:// link from the box above. Many people pay from the same phone where they read the message; if their UPI app can scan from the gallery, they save the image and pick it there.'),
]

T_PARAMS = table(['Parameter', 'Meaning', 'Used here'], [
    ['pa', 'payee address – your UPI ID (VPA)', 'always'],
    ['pn', 'payee name', 'always'],
    ['am', 'amount in rupees, decimal format', 'only with a fixed amount'],
    ['cu', 'currency – only INR is supported', 'always INR'],
    ['tn', 'transaction note, kept short', 'if you type one'],
    ['mc, tr, tid', 'merchant code, transaction reference, PSP transaction ID', 'no – issued by banks and payment companies'],
    ['mode, orgid, sign', 'initiation mode, organisation ID, digital signature', 'no – only a bank or app can sign'],
])

T_AMOUNT = table(['', 'Without amount', 'With fixed amount'], [
    ['What the payer does', 'scans, types the amount, enters UPI PIN', 'scans, checks the amount, enters UPI PIN'],
    ['Inside the QR', 'no am parameter', 'am=1500.00'],
    ['Reusable', 'yes, by anyone, any amount', 'yes, always the same amount'],
    ['Good for', 'shop counter, stall, donations, tips', 'tuition fee, rent, society maintenance, event entry'],
])

T_TYPES = table(['', 'QR from this page', 'Merchant QR from a bank or payment company'], [
    ['Who makes it', 'you, in two minutes', 'the bank or payment company after onboarding'],
    ['Contains', 'UPI ID, name, optional amount and note', 'merchant code, reference, sometimes a signature'],
    ['Money goes to', 'the account behind your UPI ID', 'your merchant settlement account'],
    ['Payment limits', 'normal UPI limits of the payer', 'can be higher for verified merchants'],
    ['Best for', 'individuals, tutors, small shops, societies, donations', 'shops wanting sound boxes, reports, reconciliation'],
])

T_EX = table(['Use', 'Amount', 'Note', 'Paper'], [
    ['Kirana or chai stall', 'none', '—', 'A5 counter standee'],
    ['Home tuition fee', '₹1,500', 'Tuition January', 'send PNG on WhatsApp'],
    ['Society maintenance', '₹2,500', 'Flat B-204 maintenance', 'A4 on the notice board, one per flat'],
    ['Temple or NGO donation', 'none', 'Donation', 'A4 near the donation box'],
])

ANS = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       '<b>Quick answer:</b> type your UPI ID and name and the UPI QR code appears at once. Leave the amount open so customers type it, or choose a fixed amount. '
       'Download the QR as PNG or SVG, or a ready A5 or A4 standee as PDF. Everything runs in your browser – your UPI ID is never uploaded. '
       'Scan it once with your own UPI app before printing.</p>')

ART = ANS + '''<h2 id="how">How to make your UPI QR code</h2>
<ol><li>Open your UPI app and copy your UPI ID from the profile or bank-account screen. It looks like name@handle; the part after @ belongs to your app or bank.</li>
<li>Paste it above and type the name you want payers to see on the standee – your shop name or your own name.</li>
<li>Pick <b>Without amount</b> for a counter QR, or <b>With fixed amount</b> for fees and bills. Add a short note if it helps you match payments later.</li>
<li>Download the PNG to share on WhatsApp, the SVG for a printer, or the standee PDF in A5 or A4.</li>
<li>Scan the QR with your own phone, check that your name shows up, then cancel before the PIN screen. Only then print.</li></ol>
<p>The page reads every QR back after drawing it. The green message means the picture holds exactly the same text as the UPI link in the box – letter for letter.</p>

<h2 id="inside">What is inside a UPI QR code</h2>
<p>A UPI QR is a picture of a short link that starts with <b>upi://pay?</b>. The format is set by NPCI\'s UPI Linking Specification. Google Pay\'s developer documentation lists the same parameters – pa, pn, am, cu, tn – and points to that NPCI document. Each piece of information is a parameter with a two- or three-letter name:</p>
''' + T_PARAMS + '''
<p>The NPCI document (version 1.6; we read a mirror copy) describes exactly this case: a small shop prints a QR that holds the payee address and name, and the customer types the amount after scanning. It also says that when am is missing the amount field is editable. Text values are percent-encoded, so a space becomes %20 and “Sharma General Store” becomes Sharma%20General%20Store.</p>
<p>Here is the link for a shop counter QR without an amount:</p>
''' + code(EX['shop']) + '''
<p>And for a tutor who wants ₹1,500 for January:</p>
''' + code(EX['tuition']) + '''
<p>Signed QR codes (with mode, orgid and sign) can only be produced by a bank or a payment app holding the keys. For a person or small shop that is fine: the money still goes straight to the account behind your UPI ID.</p>

<h2 id="amount">With amount or without amount?</h2>
''' + T_AMOUNT + '''
<p>Use one open QR for the counter and make fixed-amount QRs only for repeat bills. A fixed QR at a shop counter causes trouble the first time someone buys something at a different price. If a payer\'s app refuses the fixed-amount QR, send them the open-amount QR and let them type the amount.</p>
<p>Google Pay\'s help page says payments under ₹1 do not go through, so the page asks for at least ₹1. You can type 1,500 or 1500.50; inside the QR it is written with two decimals and no commas.</p>

<h2 id="types">Personal QR vs merchant QR</h2>
''' + T_TYPES + '''
<p>“UPI QR code for business” or “for current account” usually means a merchant QR. If you only need customers to pay a current account, ask the bank for a UPI ID on that account and paste it here; the QR works the same way. If you need daily settlement reports, a sound box or GST invoices with reconciliation, the merchant QR from your bank is the better tool.</p>

<h2 id="examples">Worked examples</h2>
''' + T_EX + '''
<h3>1. Kirana or chai stall – no amount</h3>
<p>Ramesh runs a tea stall. He makes one QR without amount, prints the A5 standee and keeps it next to the cash box. Each customer scans, types ₹20 or ₹60 and pays. One printed QR covers the whole day.</p>
<h3>2. Home tuition – ₹1,500 with a note</h3>
<p>Priya teaches maths at home. Every month she makes a QR with ₹1,500 and the note “Tuition January”, downloads the PNG and sends it to the parents\' WhatsApp group. Parents do not need to type the amount, and the note helps her match payments in her bank statement.</p>
<h3>3. Housing society maintenance</h3>
<p>The treasurer of Green Park RWA prints one A4 sheet per flat with the fixed maintenance of ₹2,500 and the flat number as note:</p>
''' + code(EX['society']) + '''
<h3>4. Temple or NGO donation box</h3>
<p>A temple trust puts an open-amount A4 QR near the donation box, with the trust\'s name as payee name and “Donation” as note. Devotees choose their own amount. Printing the UPI ID under the QR also helps people who prefer to type it.</p>

<h2 id="print">Printing the standee</h2>
<ul><li><b>A5</b> (148 × 210 mm) fits a counter stand; the QR area, including its white border, is about <b>9.8 cm</b> wide; the black code itself is a little smaller. <b>A4</b> (210 × 297 mm) is for a wall, door or notice board; the QR area with border is about <b>13.9 cm</b>.</li>
<li>Print at “Actual size” or 100%, not “Fit to page”. The QR in the PDF is vector, so it stays sharp on any printer.</li>
<li>Keep the white border around the code. Black on white scans best; avoid printing the QR in a light colour.</li>
<li>Glossy lamination can reflect tube lights. If phones struggle, tilt the standee or use matte lamination.</li>
<li>Want your own design in Canva or a print shop? Use the SVG or PNG from here and do not stretch it.</li></ul>

<h2 id="test">Test it with your own UPI app before printing</h2>
<p>Open any UPI app on a second phone (or ask a friend), choose scan and point it at your screen. The app should show the payee name and UPI ID. Check that it is you. Then go back – do not enter a PIN. If the app shows a different name, or says the UPI ID is invalid, fix the ID and generate again.</p>
<p>If you only have one phone, download the PNG and use the scan-from-gallery or upload option on the scan screen, if your UPI app has one.</p>

<h2 id="safety">Safety: never scan to receive money</h2>
<p>NPCI\'s UPI Safety Shield gives five rules. They are worth printing next to your QR:</p>
<ul><li>Enter your UPI PIN only to send money. You never need it to receive money.</li>
<li>Verify the receiver\'s name before you pay.</li>
<li>Enter the PIN only on the UPI PIN screen of your app, and never share it.</li>
<li>Scan a QR code only to make a payment, not to receive one.</li>
<li>Do not install screen-sharing or SMS-forwarding apps because a stranger asked you to.</li></ul>
<p>The common trick goes like this: a “buyer” for something you are selling online sends you a QR and says “scan this to receive the money”. Scanning a QR always starts a payment from your account. If someone asks you to scan or enter your PIN to receive money, stop.</p>
<p>For shop owners: check your printed QR now and then. A sticker with someone else\'s QR pasted over yours is a simple fraud. Printing your name above the code, as the standee does, makes a swap easier to spot.</p>

<h2 id="limits">UPI payment limits</h2>
''' + table(['Payment type', 'Standard limit (per Google Pay help)'], [
    ['Person to person', '₹1 lakh from one bank account in 24 hours; 20 successful payments in 24 hours'],
    ['Merchant, standard', '₹1 lakh per day'],
    ['Verified merchant, most categories', '₹5 lakh per transaction, ₹10 lakh per day'],
    ['Any payment', 'under ₹1 does not go through; your bank may set lower limits'],
]) + '''
<p>A QR from this page is a normal pay-to-UPI-ID request, so the payer\'s usual limits apply. If a large payment fails, it is usually the payer\'s bank limit, not the QR.</p>

<h2 id="problems">Common mistakes</h2>
<ul><li><b>Bank account number typed instead of a UPI ID.</b> The page needs an ID with @. Get it from your UPI app.</li>
<li><b>Old UPI ID.</b> If you changed app or bank and removed the old ID, old QRs stop working. Make new ones.</li>
<li><b>Long note.</b> A long note makes the QR denser and harder to scan. Keep it to a few words, like a month or flat number.</li>
<li><b>Tiny print.</b> As a rule of thumb, keep the QR at least 2.5 cm across; smaller prints are hard for older phone cameras, especially in dim light.</li>
<li><b>Screenshot of a screenshot.</b> Each copy loses sharpness. Share the original PNG.</li></ul>

<h2 id="privacy">Your details stay on your device</h2>
<p>The QR, PNG, SVG and PDF are created by JavaScript inside your browser. Nothing is sent to our server or stored after you close the page. The reader below the generator also decodes images locally.</p>
''' + faq_html(FAQ, heading='FAQ').replace('<h2 style="margin-top:22px">FAQ</h2>', '<h2 id="faq" style="margin-top:22px">FAQ</h2>') + f'''
<p class="note">Sources (checked {DATE_EN}): <a href="{SRC_GPAY_DEV}" rel="nofollow">Google Pay for India developer docs – UPI parameters pa, pn, am, cu, tn, referring to the NPCI UPI Linking Specification</a>; <a href="{SRC_SPEC}" rel="nofollow">mirror of the NPCI document “UPI Linking Specifications”, version 1.6, November 2017 (labnol.org, not an NPCI site)</a>; <a href="{SRC_SHIELD}" rel="nofollow">NPCI – UPI Safety Shield</a>; <a href="{SRC_LIMITS}" rel="nofollow">Google Pay Help – Standard UPI transaction limits</a>. This site is not linked to NPCI, any bank or any UPI app.</p>'''

TOC = [('form', 'Generator'), ('reader', 'Read a UPI QR'), ('how', 'How to make it'), ('inside', 'What is inside'), ('amount', 'With or without amount'),
       ('types', 'Personal vs merchant'), ('examples', 'Examples'), ('print', 'Printing'), ('test', 'Test before printing'), ('safety', 'Safety'),
       ('limits', 'Limits'), ('problems', 'Common mistakes'), ('faq', 'FAQ')]


def main():
    tpl = 'in/electricity-cost-calculator.html'
    s = open(os.path.join(ORIG, tpl), encoding='utf-8').read()
    old = 'https://honglifecalc.com/' + tpl
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + TITLE, s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + DESC, s, count=1)
    s = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + H1, s, count=1)
    s = s.replace(old, URL)
    OG = 'https://honglifecalc.com/assets/og/in-upi-qr-code-generator.png'
    s = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + OG, s, count=1)
    s = re.sub(r'(<meta name="twitter:image" content=")[^"]*', lambda m: m.group(1) + OG, s, count=1)
    assert '/assets/og/in-upi-qr-code-generator.png' in s and 'loan-calculator.png' not in s
    assert old not in s
    s = re.sub(r'<meta name="(robots|googlebot)"[^>]*>', '', s)
    s = re.sub(r'<link rel="alternate" hreflang[^>]*>', '', s)
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": H1, "url": URL, "description": DESC,
           "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "inLanguage": "en-IN", "isAccessibleForFree": True,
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
    s = re.sub(r'<header class="hero">.*?</header>', '<header class="hero"><div class="in"><span class="year">🇮🇳 Free · no sign-up · nothing uploaded</span>'
               f'<h1>{H1}</h1><p>Make a UPI QR code with or without amount from your UPI ID – download PNG or a printable A5/A4 standee for your shop.</p></div></header>',
               s, count=1, flags=re.S)
    s = re.sub(r'<section class="app">.*?</section></section>', lambda m: '<section class="app">' + FORM + '</section>', s, count=1, flags=re.S)
    top = (f'<!--hl:deep--><div class="hl-by"><span>By <b>Hong Life Calculators</b></span><span>Checked <b>{DATE_EN}</b></span>'
           '<span>Format <b>NPCI UPI linking specification</b></span></div><details class="card hl-toc" open><summary>On this page</summary><ol>'
           + ''.join(f'<li><a href="#{i}">{n}</a></li>' for i, n in TOC) + '</ol></details>')
    s = s.replace('<section class="app">', top + '<section class="app">', 1)
    s = re.sub(r'<article class="card help">.*?</article>', lambda m: '<article class="card help">' + TBL_CSS + ANS + re.sub(r'<b>(.*?)</b>', lambda b: b.group(0) if re.search(r'\d', b.group(1)) else b.group(1), ART[len(ANS):]) + '</article>', s, count=1, flags=re.S)
    s = re.sub(r"<script>\n\(function\(\)\{'use strict';.*?</script>", lambda m: JS, s, count=1, flags=re.S)
    s = re.sub(r'<script src="/assets/hl-viz\.js[^"]*" defer></script>', '', s)
    s = s.replace('Estimates for information only – not financial advice.', 'The QR code is made in your browser; no data is uploaded.')
    s = s.replace('Last reviewed: November 2026', 'Last reviewed: December 2026')
    assert 'id="cc"' in s and 'hlqr-pay.js' in s and 'noindex' not in s and 'hl-ans' in s and 'id="faq"' in s
    assert 'Power (watts)' not in s and 'function calc()' not in s
    out = os.path.join(OUT, PATH.lstrip('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    print(out, len(s))


main()
