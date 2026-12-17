/* hlqr-pay.js — Hong Life payment-QR engine (own code, MIT-compatible). Runs only in the browser; nothing is uploaded.
   QR drawing adapted from cokr_tools hlqr.js. Encoder: qrcode.js (Kazuhiko Arase, MIT). Self-check: jsQR (Apache-2.0).
   - HLPay.ready()            load the encoder
   - HLPay.make(text, ec)     QR object (UTF-8, byte mode)
   - HLPay.canvas / svg / png QR output
   - HLPay.read(canvasOrImg)  decode with jsQR -> text | null
   - HLPay.pdf(opt)           one-page PDF: JPEG page + vector QR on top
   - HLPay.pix(o)/parseEMV/crc16   Pix BR Code (EMV MPM, CRC16-CCITT-FALSE)
   - HLPay.upi(o)/parseUPI     UPI deep link (upi://pay?...) */
(function(){
'use strict';
var Q=window.HLPay={};
var BASE='/assets/tools/qr/',loads={};
function load(src){if(loads[src])return loads[src];loads[src]=new Promise(function(res,rej){var s=document.createElement('script');s.src=BASE+src;s.async=true;s.onload=function(){res()};s.onerror=function(){delete loads[src];rej(new Error('load '+src))};document.head.appendChild(s)});return loads[src]}
var TE=new TextEncoder();
Q.utf8=function(s){return Array.prototype.slice.call(TE.encode(String(s)))};
Q.ready=function(){return (window.qrcode?Promise.resolve():load('qrcode.js?v=1')).then(function(){window.qrcode.stringToBytes=Q.utf8;return true})};
Q.make=function(text,ec){var q=window.qrcode(0,ec||'M');q.addData(String(text),'Byte');q.make();return q};

/* crisp square modules: cell size is a whole number of pixels */
Q.canvas=function(q,o){o=o||{};var n=q.getModuleCount(),m=o.margin==null?4:o.margin,tot=n+2*m,cell=Math.max(1,Math[o.floor?'floor':'ceil']((o.px||1024)/tot)),px=cell*tot;
  var cv=o.cv||document.createElement('canvas');cv.width=cv.height=px;var c=cv.getContext('2d');c.fillStyle=o.bg||'#ffffff';c.fillRect(0,0,px,px);c.fillStyle=o.fg||'#000000';
  for(var r=0;r<n;r++)for(var k=0;k<n;k++)if(q.isDark(r,k))c.fillRect((k+m)*cell,(r+m)*cell,cell,cell);return cv};
Q.svg=function(q,o){o=o||{};var n=q.getModuleCount(),m=o.margin==null?4:o.margin,t=n+2*m,p='';
  for(var r=0;r<n;r++){var k=0;while(k<n){if(!q.isDark(r,k)){k++;continue}var s=k;while(k<n&&q.isDark(r,k))k++;p+='M'+(s+m)+' '+(r+m)+'h'+(k-s)+'v1h-'+(k-s)+'z'}}
  return '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+t+' '+t+'" width="'+(o.size||1024)+'" height="'+(o.size||1024)+'" shape-rendering="crispEdges"><rect width="100%" height="100%" fill="#ffffff"/><path fill="#000000" d="'+p+'"/></svg>'};
Q.blob=function(cv,type,qual){return new Promise(function(res,rej){cv.toBlob(function(b){b?res(b):rej(new Error('blob'))},type||'image/png',qual)})};
Q.download=function(blob,name){var a=document.createElement('a'),u=URL.createObjectURL(blob);a.href=u;a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(u);a.remove()},4000)};
Q.copy=function(text){if(navigator.clipboard&&window.isSecureContext)return navigator.clipboard.writeText(text).then(function(){return true},fallback);return Promise.resolve(fallback());
  function fallback(){var t=document.createElement('textarea');t.value=text;t.setAttribute('readonly','');t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();var ok=false;try{ok=document.execCommand('copy')}catch(e){}t.remove();return ok}};

/* read a QR back from a canvas or image (jsQR, loaded only when needed) */
Q.read=function(src){return load('jsQR.js?v=1').then(function(){var w=src.naturalWidth||src.width,h=src.naturalHeight||src.height,s=Math.min(1,1000/Math.max(w,h));
  var t=document.createElement('canvas');t.width=Math.max(1,Math.round(w*s));t.height=Math.max(1,Math.round(h*s));var c=t.getContext('2d');c.fillStyle='#fff';c.fillRect(0,0,t.width,t.height);c.drawImage(src,0,0,t.width,t.height);
  var d=window.jsQR(c.getImageData(0,0,t.width,t.height).data,t.width,t.height,{inversionAttempts:'attemptBoth'});
  if(!d)return null;if(d.binaryData&&d.binaryData.length){try{return new TextDecoder('utf-8',{fatal:true}).decode(new Uint8Array(d.binaryData))}catch(e){}}return d.data})};

/* ---------- tiny PDF writer: page-sized JPEG + vector QR modules ---------- */
function bytes(s){var a=new Uint8Array(s.length);for(var i=0;i<s.length;i++)a[i]=s.charCodeAt(i)&255;return a}
function f2(x){return (Math.round(x*1000)/1000).toString()}
/* opt: {wMm,hMm, jpeg:Uint8Array, jw, jh, q, qrX, qrY, qrSize (mm, top-left origin), margin (modules), title} */
Q.pdf=function(o){var K=72/25.4,W=o.wMm*K,H=o.hMm*K,parts=[],len=0,off=[];
  function add(x){var b=typeof x==='string'?bytes(x):x;parts.push(b);len+=b.length}
  function obj(n,body){off[n]=len;add(n+' 0 obj\n');add(body);add('\nendobj\n')}
  var cs='q '+f2(W)+' 0 0 '+f2(H)+' 0 0 cm /Im0 Do Q\n';
  if(o.q){var n=o.q.getModuleCount(),m=o.margin==null?4:o.margin,cell=o.qrSize/(n+2*m)*K,x0=o.qrX*K,y0=H-o.qrY*K;
    cs+='1 g '+f2(x0)+' '+f2(y0-o.qrSize*K)+' '+f2(o.qrSize*K)+' '+f2(o.qrSize*K)+' re f\n0 g\n';
    for(var r=0;r<n;r++){var k=0;while(k<n){if(!o.q.isDark(r,k)){k++;continue}var s=k;while(k<n&&o.q.isDark(r,k))k++;
      cs+=f2(x0+(s+m)*cell)+' '+f2(y0-(r+m+1)*cell)+' '+f2((k-s)*cell)+' '+f2(cell)+' re\n'}}
    cs+='f\n'}
  add('%PDF-1.4\n%\xE2\xE3\xCF\xD3\n');
  obj(1,'<< /Type /Catalog /Pages 2 0 R >>');
  obj(2,'<< /Type /Pages /Kids [3 0 R] /Count 1 >>');
  obj(3,'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 '+f2(W)+' '+f2(H)+'] /Resources << /XObject << /Im0 5 0 R >> >> /Contents 4 0 R >>');
  obj(4,'<< /Length '+cs.length+' >>\nstream\n'+cs+'endstream');
  off[5]=len;add('5 0 obj\n<< /Type /XObject /Subtype /Image /Width '+o.jw+' /Height '+o.jh+' /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length '+o.jpeg.length+' >>\nstream\n');add(o.jpeg);add('\nendstream\nendobj\n');
  var info=6;obj(info,'<< /Producer (Hong Life Calculators - honglifecalc.com) /Title ('+String(o.title||'QR').replace(/[^\x20-\x7E]/g,'').replace(/([()\\])/g,'\\$1')+') >>');
  var xref=len,x='xref\n0 7\n0000000000 65535 f \n';for(var i=1;i<=6;i++)x+=('0000000000'+off[i]).slice(-10)+' 00000 n \n';
  add(x+'trailer\n<< /Size 7 /Root 1 0 R /Info 6 0 R >>\nstartxref\n'+xref+'\n%%EOF\n');
  var out=new Uint8Array(len),p=0;parts.forEach(function(b){out.set(b,p);p+=b.length});return out};
Q.jpegBytes=function(cv,qual){return Q.blob(cv,'image/jpeg',qual||0.92).then(function(b){return b.arrayBuffer()}).then(function(a){return new Uint8Array(a)})};
/* fit text into width by shrinking the font (canvas) */
Q.fitText=function(c,text,x,y,maxW,size,weight,family,align){var s=size;do{c.font=(weight||'400')+' '+s+'px '+(family||'system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",Arial,sans-serif');if(c.measureText(text).width<=maxW||s<=8)break;s-=2}while(true);c.textAlign=align||'center';c.fillText(text,x,y);return s};

/* ---------- Pix BR Code (Banco Central do Brasil) ---------- */
Q.crc16=function(str){var b=Q.utf8(str),c=0xFFFF;for(var i=0;i<b.length;i++){c^=b[i]<<8;for(var j=0;j<8;j++)c=(c&0x8000)?((c<<1)^0x1021)&0xFFFF:(c<<1)&0xFFFF}return ('0000'+c.toString(16).toUpperCase()).slice(-4)};
/* plain ASCII for name/city/description: remove accents, drop other symbols */
Q.ascii=function(s){return String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[çÇ]/g,function(c){return c==='ç'?'c':'C'}).replace(/[^\x20-\x7E]/g,'').replace(/\s+/g,' ').trim()};
function tlv(id,v){var n=Q.utf8(v).length;if(n>99)throw new Error('len:'+id);return id+(n<10?'0':'')+n+v}
Q.cpfOk=function(d){if(!/^\d{11}$/.test(d)||/^(\d)\1{10}$/.test(d))return false;for(var t=9;t<11;t++){var s=0;for(var i=0;i<t;i++)s+=+d[i]*(t+1-i);var r=(s*10)%11%10;if(r!==+d[t])return false}return true};
/* CNPJ: numeric or the new alphanumeric format (12 chars A-Z/0-9 + 2 check digits; value = ASCII code - 48) */
Q.cnpjOk=function(c){if(!/^[0-9A-Z]{12}\d{2}$/.test(c)||/^(\d)\1{13}$/.test(c))return false;function dv(n){var s=0,w=2;for(var i=n-1;i>=0;i--){s+=(c.charCodeAt(i)-48)*w;w=w===9?2:w+1}var r=s%11;return r<2?0:11-r}return dv(12)===+c[12]&&dv(13)===+c[13]};
/* → {type, value} or {error} */
Q.pixKey=function(type,raw){raw=String(raw||'').trim();var d=raw.replace(/\D/g,'');
  if(type==='auto'){if(/^\d{3}\.\d{3}\.\d{3}-\d{2}$/.test(raw))type='cpf';else if(/^\d{2}\.?[0-9A-Za-z]{3}\.?[0-9A-Za-z]{3}\/[0-9A-Za-z]{4}-\d{2}$/.test(raw))type='cnpj';else if(/@/.test(raw))type='email';else if(/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(raw))type='evp';else if(/^\+/.test(raw))type='phone';
    else if(/[A-Za-z]/.test(raw.replace(/[.\/-]/g,''))&&raw.replace(/[.\/\-\s]/g,'').length===14)type='cnpj';else if(d.length===14)type='cnpj';else if(d.length===11)type=(Q.cpfOk(d)||!/^[1-9]\d9/.test(d))?'cpf':'phone';else if(d.length===13&&d.slice(0,2)==='55')type='phone';else return{error:'type'}}
  if(type==='cpf')return Q.cpfOk(d)?{type:type,value:d}:{type:type,error:'cpf'};
  if(type==='cnpj'){var c=raw.toUpperCase().replace(/[.\/\-\s]/g,'');return Q.cnpjOk(c)?{type:type,value:c}:{type:type,error:'cnpj'}}
  if(type==='phone'){if(d.length===11)d='55'+d;return /^55[1-9]\d9\d{8}$/.test(d)?{type:type,value:'+'+d}:{type:type,error:'phone'}}
  if(type==='email'){return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(raw)&&raw.length<=77&&/^[\x21-\x7E]+$/.test(raw)?{type:type,value:raw.toLowerCase()}:{type:type,error:'email'}}
  if(type==='evp'){var e=raw.toLowerCase();return /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/.test(e)?{type:type,value:e}:{type:type,error:'evp'}}
  return{error:'type'}};
/* Brazilian amount "1.234,56" / "1234.56" → "1234.56" | '' | null(invalid) */
Q.brAmount=function(s){s=String(s||'').replace(/[R$\s]/g,'');if(!s)return '';if(/,/.test(s))s=s.replace(/\./g,'').replace(',','.');else if(/^\d{1,3}(\.\d{3})+$/.test(s))s=s.replace(/\./g,'');
  if(!/^\d+(\.\d{1,2})?$/.test(s))return null;var v=Math.round(parseFloat(s)*100)/100;if(!(v>0))return null;var t=v.toFixed(2);return t.length<=13?t:null};
/* o: {key (normalised), name, city, amount ('' or "12.30"), txid ('' or [A-Za-z0-9]{1,25}), info} → payload string */
Q.pix=function(o){var mai=tlv('00','br.gov.bcb.pix')+tlv('01',o.key)+(o.info?tlv('02',o.info):'');
  var s='000201'+tlv('26',mai)+'52040000'+'5303986'+(o.amount?tlv('54',o.amount):'')+'5802BR'+tlv('59',o.name)+tlv('60',o.city)+tlv('62',tlv('05',o.txid||'***'))+'6304';
  return s+Q.crc16(s)};
/* EMV TLV parser → {ok, crcOk, fields:{id:value|{sub}}, error} */
Q.parseEMV=function(s){s=String(s||'').trim();var out={fields:{},list:[]};
  function parse(str,deep){var i=0,res={};while(i<str.length){var id=str.substr(i,2),ln=str.substr(i+2,2);if(!/^\d{2}$/.test(id)||!/^\d{2}$/.test(ln))throw new Error('tlv');var n=+ln,v=str.substr(i+4,n);if(v.length!==n)throw new Error('tlv');
    res[id]=(deep&&(id==='26'||id==='62'||(+id>=26&&+id<=51)))?parse(v,false):v;i+=4+n}return res}
  try{out.fields=parse(s,true)}catch(e){out.error='format';return out}
  var c=s.slice(-8);out.crcOk=/^6304[0-9A-Fa-f]{4}$/.test(c)&&Q.crc16(s.slice(0,-4))===c.slice(4).toUpperCase();out.crc=c.slice(4);out.ok=true;return out};

/* ---------- UPI deep link (NPCI UPI Linking Specification) ---------- */
function enc(s){return encodeURIComponent(s).replace(/[!'()*]/g,function(c){return '%'+c.charCodeAt(0).toString(16).toUpperCase()})}
Q.vpaOk=function(v){return /^[A-Za-z0-9][A-Za-z0-9._-]{0,254}@[A-Za-z][A-Za-z0-9.-]{1,63}$/.test(v)};
Q.inAmount=function(s){s=String(s||'').replace(/[₹,\s]|Rs\.?|INR/gi,'');if(!s)return '';if(!/^\d+(\.\d{1,2})?$/.test(s))return null;var v=Math.round(parseFloat(s)*100)/100;if(!(v>=1))return null;return v.toFixed(2)};
/* o: {pa, pn, am ('' or "250.00"), tn} */
Q.upi=function(o){return 'upi://pay?pa='+enc(o.pa).replace(/%40/g,'@')+'&pn='+enc(o.pn)+(o.am?'&am='+o.am:'')+'&cu=INR'+(o.tn?'&tn='+enc(o.tn):'')};
Q.parseUPI=function(s){s=String(s||'').trim();var m=/^upi:\/\/([a-z]+)\?(.*)$/i.exec(s);if(!m)return null;var r={_action:m[1].toLowerCase()};
  m[2].split('&').forEach(function(p){if(!p)return;var i=p.indexOf('='),k=i<0?p:p.slice(0,i),v=i<0?'':p.slice(i+1);try{v=decodeURIComponent(v.replace(/\+/g,'%20'))}catch(e){}r[k]=v});return r};
})();
