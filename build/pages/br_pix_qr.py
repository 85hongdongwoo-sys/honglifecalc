"""Brasil: Gerador de QR Code Pix (BR Code estático) + Pix Copia e Cola + placa A4 em PDF.
Tudo no navegador (engine /assets/tools/qr/hlqr-pay.js + qrcode.js MIT + jsQR Apache-2.0, lazy).
Especificação: Banco Central do Brasil – Manual de Padrões para Iniciação do Pix (v2.10.0) e Manual do BR Code;
experiência do pagador: Requisitos Mínimos para a Experiência do Usuário (v7.3, dez/2025). Conferido em 18/12/2026.
O exemplo oficial do manual (CRC 1D3D) é reproduzido abaixo e verificado com o mesmo algoritmo do JS.
Template: /br/calculadora-desconto.html. Escreve overlay/br/gerador-qr-code-pix.html."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from enrich_lib import ORIG, OUT, TBL_CSS, TOP_CSS, table, faq_html

PATH = '/br/gerador-qr-code-pix.html'
URL = 'https://honglifecalc.com' + PATH
TITLE = 'Gerador de QR Code Pix grátis – com valor, Copia e Cola e placa'
H1 = 'Gerador de QR Code Pix'
DESC = ('Gere QR Code Pix grátis com sua chave (CPF, CNPJ, celular, e-mail ou aleatória), com ou sem valor. '
        'Baixe PNG, SVG e placa A4 para imprimir. Nada é enviado.')
DATE_PT = '18 de dezembro de 2026'

SRC_MANUAL = 'https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/II_ManualdePadroesparaIniciacaodoPix.pdf'
SRC_BRCODE = 'https://www.bcb.gov.br/content/config/Documents/BR_Code_MANUAL_Version_2_May_2020.pdf'
SRC_UX = 'https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/IV_RequisitosMinimosparaExperienciadoUsuario.pdf'


# ---- mesmo algoritmo do JS (CRC16-CCITT-FALSE: polinômio 0x1021, valor inicial 0xFFFF) ----
def crc16(s):
    c = 0xFFFF
    for b in s.encode('utf-8'):
        c ^= b << 8
        for _ in range(8):
            c = ((c << 1) ^ 0x1021) & 0xFFFF if c & 0x8000 else (c << 1) & 0xFFFF
    return '%04X' % c


def tlv(i, v):
    return i + '%02d' % len(v.encode('utf-8')) + v


def pix(key, name, city, amount='', txid='***', info=''):
    mai = tlv('00', 'br.gov.bcb.pix') + tlv('01', key) + (tlv('02', info) if info else '')
    s = ('000201' + tlv('26', mai) + '52040000' + '5303986' + (tlv('54', amount) if amount else '') + '5802BR'
         + tlv('59', name) + tlv('60', city) + tlv('62', tlv('05', txid)) + '6304')
    return s + crc16(s)


OFFICIAL = ('00020126580014br.gov.bcb.pix0136123e4567-e12b-12d1-a456-4266554400005204000053039865802BR'
            '5913Fulano de Tal6008BRASILIA62070503***63041D3D')
assert pix('123e4567-e12b-12d1-a456-426655440000', 'Fulano de Tal', 'BRASILIA') == OFFICIAL
EX2 = pix('123e4567-e12b-12d1-a456-426655440000', 'Fulano de Tal', 'BRASILIA', '150.00', 'ALUGUEL0127')


def brk(s):  # quebra a string longa para caber no celular
    return '<code class="pq-code">' + s + '</code>'


CSS = '''<style id="pq-css">
.app>#form,.app>#out{min-width:0;max-width:100%}@media(max-width:860px){section.app{grid-template-columns:minmax(0,1fr)!important}}
#out,#chkcard{overflow:hidden}
.f small{display:block;color:var(--muted,#5B6B82);font-size:12.5px;margin-top:2px}
.f input,.f select,.f textarea{width:100%;max-width:100%;box-sizing:border-box}
.pq-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px}
.pq-more{margin:4px 0 12px;border:1px dashed var(--line,#DCE2EC);border-radius:10px;padding:8px 12px}.pq-more summary{cursor:pointer;font-weight:700;font-size:14px}
.pq-btn{font:inherit;font-weight:700;font-size:14.5px;padding:10px 14px;border-radius:10px;border:1px solid var(--accent,#1F5FD1);background:var(--accent,#1F5FD1);color:#fff;cursor:pointer;min-height:44px;max-width:100%}
.pq-btn.g{background:#fff;color:var(--accent,#1F5FD1)}.pq-btn:disabled{opacity:.45;cursor:not-allowed}
.pq-btns{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
.pq-qr{display:grid;place-items:center;background:#fff;border:1px solid var(--line,#DCE2EC);border-radius:14px;padding:10px}
.pq-qr img{width:100%;max-width:300px;height:auto;image-rendering:pixelated;display:block}
.pq-empty{color:var(--muted,#5B6B82);text-align:center;padding:40px 10px;font-size:14.5px}
.pq-ok{background:#E9F7F0;border:1px solid #BFE6D2;color:#0B5E3F;border-radius:10px;padding:8px 12px;font-size:13.5px;margin:10px 0}
.pq-bad{background:#FDECEA;border:1px solid #F5C2BD;color:#8A1F17;border-radius:10px;padding:8px 12px;font-size:13.5px;margin:10px 0}
.pq-note{background:#FFF8E6;border:1px solid #F3DFA6;color:#6B4E00;border-radius:10px;padding:8px 12px;font-size:13px;margin:8px 0}
.pq-kv{display:grid;grid-template-columns:auto minmax(0,1fr);gap:4px 12px;font-size:14px;margin:10px 0}.pq-kv dt{color:var(--muted,#5B6B82)}.pq-kv dd{margin:0;font-weight:600;overflow-wrap:anywhere}
.pq-cc{width:100%;box-sizing:border-box;min-height:86px;font:13px/1.45 var(--mono,ui-monospace,Menlo,monospace);padding:10px;border:1px solid var(--line,#DCE2EC);border-radius:10px;background:#F7F9FC;color:var(--ink,#0E1A2E);resize:vertical;word-break:break-all}
.pq-h{font-size:15px;margin:16px 0 6px}
.pq-prev{display:block;width:100%;max-width:230px;margin:8px auto;border:1px solid var(--line,#DCE2EC);border-radius:6px;box-shadow:0 2px 10px rgba(10,20,40,.08)}
#chkcard{grid-column:1/-1}
.pq-code{display:block;font:12.5px/1.5 var(--mono,ui-monospace,Menlo,monospace);background:#F7F9FC;border:1px solid var(--line,#DCE2EC);border-radius:8px;padding:8px 10px;word-break:break-all;overflow-wrap:anywhere;margin:6px 0 12px}
#form [hidden],#out [hidden],#chkcard [hidden]{display:none!important}
.pq-local{display:inline-block;font-size:12.5px;font-weight:700;color:#0B5E3F;background:#E9F7F0;border:1px solid #BFE6D2;border-radius:999px;padding:3px 11px;margin:0 0 10px}
@media(max-width:600px){.pq-row{grid-template-columns:minmax(0,1fr)}}
</style>'''

FORM = '''<form class="card" id="form" onsubmit="return false" autocomplete="off"><h2>Dados do recebedor</h2>
<span class="pq-local">Feito no seu navegador · nada é enviado</span>
<div class="pq-row"><label class="f"><span>Tipo de chave</span><select id="kt">
<option value="auto">Detectar sozinho</option><option value="cpf">CPF</option><option value="cnpj">CNPJ</option><option value="phone">Celular</option><option value="email">E-mail</option><option value="evp">Chave aleatória</option></select></label>
<label class="f"><span>Chave Pix</span><input id="k" placeholder="CPF, CNPJ, celular, e-mail ou aleatória" spellcheck="false" autocapitalize="off"></label></div>
<label class="f"><span>Nome do recebedor</span><input id="nm" maxlength="40" placeholder="Ex.: Maria Souza"><small>Até 25 letras. Acentos são retirados no código. Use o nome como está na sua conta.</small></label>
<label class="f"><span>Cidade</span><input id="ct" maxlength="30" placeholder="Ex.: Sao Paulo"><small>Até 15 letras.</small></label>
<label class="f"><span>Valor (R$) – opcional</span><input id="va" inputmode="decimal" placeholder="Em branco = o cliente digita o valor"></label>
<details class="pq-more"><summary>Mais opções (identificador e descrição)</summary>
<label class="f"><span>Identificador (txid) – opcional</span><input id="tx" maxlength="25" placeholder="Ex.: PEDIDO123" spellcheck="false"><small>Só letras sem acento e números, até 25. Em branco vira ***.</small></label>
<label class="f"><span>Descrição – opcional</span><input id="ds" maxlength="72" placeholder="Ex.: Doces da Ana"><small>Texto curto que vai dentro do código. Nem todo app mostra.</small></label>
</details>
<p id="msg" aria-live="polite"></p>
</form><section class="card" id="out" aria-live="polite"><h2>Seu QR Code Pix</h2><div class="pq-qr"><div class="pq-empty" id="empty">Preencha a chave, o nome e a cidade.<br>O QR Code aparece aqui na hora.</div><img id="qimg" alt="QR Code Pix gerado" hidden></div>
<div id="chk"></div>
<dl class="pq-kv" id="sum" hidden></dl>
<h3 class="pq-h">Pix Copia e Cola</h3>
<textarea class="pq-cc" id="cc" readonly placeholder="O código aparece aqui."></textarea>
<div class="pq-btns"><button type="button" class="pq-btn" id="bcopy" disabled>Copiar código</button><button type="button" class="pq-btn g" id="bpng" disabled>Baixar PNG</button><button type="button" class="pq-btn g" id="bsvg" disabled>Baixar SVG</button></div>
<h3 class="pq-h">Placa para imprimir (A4)</h3>
<label class="f"><span>Título da placa</span><input id="pt" maxlength="40" value="Pague com Pix"></label>
<label class="f" style="display:flex;gap:8px;align-items:center"><input type="checkbox" id="pk" style="width:auto"><span>Mostrar a chave Pix na placa</span></label>
<img class="pq-prev" id="prev" alt="Prévia da placa A4" hidden>
<div class="pq-btns"><button type="button" class="pq-btn" id="bpdf" disabled>Baixar placa A4 (PDF)</button></div>
</section>
<section class="card" id="chkcard"><h2 id="conferir">Conferir um QR Code Pix ou Copia e Cola</h2>
<p style="margin:0 0 10px">Cole um código Pix Copia e Cola ou escolha a foto de um QR Code. A leitura também é feita só no seu aparelho.</p>
<textarea class="pq-cc" id="dc" placeholder="000201..." spellcheck="false"></textarea>
<div class="pq-btns"><label class="pq-btn g" style="display:inline-flex;align-items:center">Escolher imagem do QR<input type="file" id="df" accept="image/*" hidden></label></div>
<div id="dco" aria-live="polite"></div></section>'''

JS = r'''<script src="/assets/tools/qr/hlqr-pay.js?v=1" defer></script>
<script>
document.addEventListener('DOMContentLoaded',function(){'use strict';
const $=id=>document.getElementById(id),P=window.HLPay;
const ERR={cpf:'CPF inválido. Confira os 11 números – os dois últimos são dígitos verificadores.',cnpj:'CNPJ inválido. Confira os 14 caracteres (o novo CNPJ pode ter letras nas 12 primeiras posições).',
 phone:'Celular: digite DDD + número de 9 dígitos, ex.: 11 91234-5678. O +55 entra sozinho.',email:'E-mail inválido: sem espaços nem acentos, até 77 caracteres.',
 evp:'Chave aleatória: cole os 36 caracteres com os hífens, como aparece no app do banco.',type:'Não deu para saber o tipo da chave. Escolha o tipo na lista.'};
const TL={cpf:'CPF',cnpj:'CNPJ',phone:'Celular',email:'E-mail',evp:'Chave aleatória'};
let cur=null,qr=null,t=0,runId=0;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const brl=v=>Number(v).toLocaleString('pt-BR',{style:'currency',currency:'BRL'});
function showKey(k){if(k.type==='cpf')return k.value.replace(/^(\d{3})(\d{3})(\d{3})(\d{2})$/,'$1.$2.$3-$4');if(k.type==='cnpj')return k.value.replace(/^(.{2})(.{3})(.{3})(.{4})(\d{2})$/,'$1.$2.$3/$4-$5');
 if(k.type==='phone')return k.value.replace(/^\+55(\d{2})(\d{5})(\d{4})$/,'+55 ($1) $2-$3');return k.value}
function collect(){const errs=[],notes=[];const rawK=$('k').value.trim();let key=null;
 if(rawK){key=P.pixKey($('kt').value,rawK);if(key.error)errs.push(ERR[key.error]);else if($('kt').value==='auto'&&key.type==='cpf'&&/^\d{2}9/.test(key.value))notes.push('Esses 11 números foram lidos como CPF. Se for um celular, escolha “Celular” no tipo de chave.');else if($('kt').value==='auto'&&key.type==='phone'&&rawK.replace(/\D/g,'').length===11&&!/^\s*[+(]/.test(rawK))notes.push('Lido como celular '+key.value+'. Se for CPF, confira os dígitos: esse número não passa na conta do CPF.')}
 let nm=P.ascii($('nm').value),ct=P.ascii($('ct').value);
 if(nm.length>25){notes.push('O nome foi cortado em 25 caracteres: '+nm.slice(0,25));nm=nm.slice(0,25).trim()}
 if(ct.length>15){notes.push('A cidade foi cortada em 15 caracteres: '+ct.slice(0,15));ct=ct.slice(0,15).trim()}
 const am=P.brAmount($('va').value);if(am===null)errs.push('Valor inválido. Use só números, como 25 ou 25,90 (máximo 2 casas).');
 const tx=$('tx').value.trim();if(tx&&!/^[A-Za-z0-9]{1,25}$/.test(tx))errs.push('Identificador: só letras sem acento e números, sem espaço, até 25.');
 let ds=P.ascii($('ds').value);
 if(key&&!key.error){const room=99-18-4-key.value.length-4;if(ds.length>Math.min(72,room)){ds=ds.slice(0,Math.max(0,Math.min(72,room))).trim();notes.push(ds?'A descrição foi encurtada para caber no código: '+ds:'Não sobra espaço para descrição com essa chave; ela foi deixada de fora.')}}
 return{ok:!!(key&&!key.error&&nm&&ct&&am!==null&&!errs.length),missing:!rawK||!nm||!ct,errs,notes,key,nm,ct,am,tx,ds}}
function render(){const id=++runId,d=collect();
 $('msg').innerHTML=d.errs.map(e=>'<span class="pq-bad" style="display:block">'+esc(e)+'</span>').join('')+d.notes.map(e=>'<span class="pq-note" style="display:block">'+esc(e)+'</span>').join('');
 if(!d.ok){cur=null;qr=null;$('qimg').hidden=true;$('empty').hidden=false;$('empty').innerHTML=d.missing?'Preencha a chave, o nome e a cidade.<br>O QR Code aparece aqui na hora.':'Corrija o campo indicado ao lado.';
  $('cc').value='';$('sum').hidden=true;$('chk').innerHTML='';$('prev').hidden=true;['bcopy','bpng','bsvg','bpdf'].forEach(b=>$(b).disabled=true);return}
 const payload=P.pix({key:d.key.value,name:d.nm,city:d.ct,amount:d.am,txid:d.tx,info:d.ds});
 P.ready().then(()=>{if(id!==runId)return;qr=P.make(payload,'M');cur={d,payload};
  const cv=P.canvas(qr,{px:1024,margin:4});$('qimg').src=cv.toDataURL('image/png');$('qimg').hidden=false;$('empty').hidden=true;$('cc').value=payload;
  $('sum').innerHTML='<dt>Recebedor</dt><dd>'+esc(d.nm)+'</dd><dt>Cidade</dt><dd>'+esc(d.ct)+'</dd><dt>Chave</dt><dd>'+TL[d.key.type]+': '+esc(showKey(d.key))+'</dd><dt>Valor</dt><dd>'+(d.am?brl(d.am)+' (fixo)':'livre – o cliente digita')+'</dd><dt>Identificador</dt><dd>'+(d.tx?esc(d.tx):'*** (nenhum)')+'</dd>';$('sum').hidden=false;
  ['bcopy','bpng','bsvg','bpdf'].forEach(b=>$(b).disabled=false);$('chk').innerHTML='<div class="pq-note">Conferindo o QR…</div>';
  placa(2,true).then(c=>{if(id===runId){$('prev').src=c.toDataURL('image/jpeg',.85);$('prev').hidden=false}});
  P.read(cv).then(txt=>{if(id!==runId)return;const p=P.parseEMV(txt||'');$('chk').innerHTML=(txt===payload&&p.crcOk)?'<div class="pq-ok">Conferido: o QR foi lido de volta, o texto é idêntico ao Pix Copia e Cola e o CRC <b>'+p.crc+'</b> está correto.</div>':'<div class="pq-bad">Não consegui ler o QR de volta. Tente de novo ou diminua a descrição.</div>'}).catch(()=>{$('chk').innerHTML=''})})}
function sched(){clearTimeout(t);t=setTimeout(render,220)}
['kt','k','nm','ct','va','tx','ds'].forEach(i=>$(i).addEventListener('input',sched));$('kt').addEventListener('change',sched);
['pt','pk'].forEach(i=>$(i).addEventListener('input',()=>{if(cur)placa(2,true).then(c=>{$('prev').src=c.toDataURL('image/jpeg',.85)})}));$('pk').addEventListener('change',()=>{if(cur)placa(2,true).then(c=>{$('prev').src=c.toDataURL('image/jpeg',.85)})});
function fname(ext){return 'qr-code-pix-'+(cur.d.nm||'pix').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,30)+(cur.d.am?'-'+cur.d.am.replace('.','-'):'')+'.'+ext}
$('bcopy').addEventListener('click',()=>{if(!cur)return;P.copy(cur.payload).then(ok=>{$('bcopy').textContent=ok?'Copiado!':'Selecione e copie';setTimeout(()=>$('bcopy').textContent='Copiar código',1800)})});
$('bpng').addEventListener('click',()=>{if(!qr)return;P.blob(P.canvas(qr,{px:1024,margin:4})).then(b=>P.download(b,fname('png')))});
$('bsvg').addEventListener('click',()=>{if(!qr)return;P.download(new Blob([P.svg(qr,{size:1024})],{type:'image/svg+xml'}),fname('svg'))});
/* placa A4: s = pixels por mm; withQR = desenha o QR (prévia). No PDF o QR entra como vetor. */
const A4={w:210,h:297,qx:37.5,qy:78,qs:135};
function placa(s,withQR){return Promise.resolve().then(()=>{const d=cur.d,W=A4.w*s,H=A4.h*s,cv=document.createElement('canvas');cv.width=Math.round(W);cv.height=Math.round(H);const c=cv.getContext('2d');
 c.fillStyle='#ffffff';c.fillRect(0,0,W,H);c.fillStyle='#12305C';c.fillRect(0,0,W,46*s);c.fillStyle='#32BCAD';c.fillRect(0,46*s,W,2.2*s);
 c.fillStyle='#ffffff';c.textBaseline='middle';P.fitText(c,$('pt').value.trim()||'Pague com Pix',W/2,24*s,W-30*s,22*s,'800');
 c.fillStyle='#12305C';P.fitText(c,d.nm,W/2,63*s,W-30*s,11*s,'700');
 c.strokeStyle='#12305C';c.lineWidth=1.2*s;const r=6*s,x=(A4.qx-5)*s,y=(A4.qy-5)*s,w=(A4.qs+10)*s;c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+w,r);c.arcTo(x+w,y+w,x,y+w,r);c.arcTo(x,y+w,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath();c.stroke();
 if(withQR&&qr){const q=P.canvas(qr,{px:Math.round(A4.qs*s),margin:4});c.imageSmoothingEnabled=false;c.drawImage(q,A4.qx*s,A4.qy*s,A4.qs*s,A4.qs*s)}
 let yy=A4.qy+A4.qs+16;c.fillStyle='#0E1A2E';
 P.fitText(c,d.am?'Valor: '+brl(d.am):'Digite o valor no app do seu banco',W/2,yy*s,W-30*s,9*s,'700');yy+=11;
 if($('pk').checked){c.fillStyle='#3B4A63';P.fitText(c,'Chave ('+TL[d.key.type]+'): '+showKey(d.key),W/2,yy*s,W-30*s,6*s,'600');yy+=9}
 c.fillStyle='#3B4A63';const L=['1. Abra o app do seu banco e entre na área Pix.','2. Escolha ler QR Code e aponte a câmera.','3. Confira o nome do recebedor antes de confirmar.'];
 L.forEach((t,i)=>P.fitText(c,t,W/2,(yy+3+i*8)*s,W-36*s,5.2*s,'500'));
 c.fillStyle='#8A94A6';P.fitText(c,d.ct+(d.tx?' · '+d.tx:''),W/2,(H/s-12)*s,W-30*s,4*s,'500');
 return cv})}
$('bpdf').addEventListener('click',()=>{if(!cur)return;$('bpdf').disabled=true;placa(8,false).then(cv=>P.jpegBytes(cv,.9).then(j=>{
 const pdf=P.pdf({wMm:A4.w,hMm:A4.h,jpeg:j,jw:cv.width,jh:cv.height,q:qr,qrX:A4.qx,qrY:A4.qy,qrSize:A4.qs,margin:4,title:'Placa Pix '+cur.d.nm});
 P.download(new Blob([pdf],{type:'application/pdf'}),fname('pdf').replace('qr-code-pix','placa-pix'))})).finally(()=>{$('bpdf').disabled=false})});
/* conferir */
const NAMES={'00':'Versão do payload','01':'Tipo de QR (11 estático, 12 uso único)','26':'Conta Pix','52':'Categoria (MCC)','53':'Moeda (986 = real)','54':'Valor','58':'País','59':'Nome do recebedor','60':'Cidade','61':'CEP','62':'Dados adicionais','63':'CRC16'};
const SUB={'00':'GUI','01':'Chave','02':'Descrição','03':'Facilitador de saque','25':'URL (QR dinâmico)','05':'Identificador (txid)'};
function decode(txt){txt=String(txt||'').trim();if(!txt){$('dco').innerHTML='';return}
 const p=P.parseEMV(txt);if(!p.ok){$('dco').innerHTML='<div class="pq-bad">Isso não é um código Pix no formato BR Code (deve começar com 000201).</div>';return}
 const f=p.fields,pix=f['26']&&typeof f['26']==='object'&&String(f['26']['00']).toLowerCase()==='br.gov.bcb.pix';
 let h=(p.crcOk?'<div class="pq-ok">CRC <b>'+esc(p.crc)+'</b> correto: o código não foi alterado.</div>':'<div class="pq-bad">CRC não confere: o código está incompleto ou foi alterado. Não pague por ele.</div>');
 if(!pix)h+='<div class="pq-note">Não encontrei o identificador br.gov.bcb.pix. Pode ser outro tipo de QR de pagamento.</div>';
 if(f['26']&&f['26']['25'])h+='<div class="pq-note">É um QR dinâmico: os dados da cobrança ficam no servidor do banco (URL), não no código.</div>';
 h+='<dl class="pq-kv">';Object.keys(f).sort().forEach(k=>{const v=f[k];if(typeof v==='object')Object.keys(v).sort().forEach(s=>{h+='<dt>'+k+'.'+s+' '+(SUB[s]||'')+'</dt><dd>'+esc(v[s])+'</dd>'});else h+='<dt>'+k+' '+(NAMES[k]||'')+'</dt><dd>'+esc(v)+'</dd>'});
 $('dco').innerHTML=h+'</dl>'}
$('dc').addEventListener('input',()=>decode($('dc').value));
$('df').addEventListener('change',e=>{const f=e.target.files&&e.target.files[0];if(!f)return;const u=URL.createObjectURL(f),im=new Image();im.onload=()=>{P.read(im).then(t=>{URL.revokeObjectURL(u);if(t){$('dc').value=t;decode(t)}else $('dco').innerHTML='<div class="pq-bad">Não achei um QR Code legível nessa imagem. Tente uma foto mais de perto e sem reflexo.</div>'})};im.src=u});
render();
});
</script>'''

FAQ = [
 ('Gerar QR Code Pix aqui é grátis e seguro?',
  'É grátis e não pede cadastro. O código é montado no seu navegador: a chave, o nome e o valor não são enviados para nenhum servidor. O QR só indica para onde o dinheiro vai; ninguém consegue tirar dinheiro da sua conta com ele.'),
 ('Qual a diferença entre QR Code Pix estático e dinâmico?',
  'O estático guarda a chave, o nome, a cidade e, se você quiser, o valor dentro do próprio desenho. Pode ser usado várias vezes e não vence. O dinâmico guarda só um endereço (URL) de uma cobrança criada no sistema de um banco ou empresa de pagamento; por isso dá para ter vencimento, juros e uso único. Este gerador faz só o estático.'),
 ('QR Code Pix tem validade?',
  'O estático não traz data de validade. Ele continua funcionando enquanto a chave Pix existir e estiver ligada à mesma conta. Se você apagar ou mudar a chave, o QR antigo para de funcionar ou passa a apontar para a nova conta da chave, então gere outro e troque a placa.'),
 ('Dá para gerar QR Code Pix sem valor para imprimir?',
  'Dá. Deixe o campo Valor em branco. A pessoa lê o QR e digita quanto vai pagar no app dela. É o formato mais usado em placa de balcão, feira e delivery.'),
 ('E com valor fixo, o cliente pode mudar?',
  'Não. Pelas regras do Banco Central para os apps, quando o QR estático traz um valor, quem paga não pode alterá-lo. Quando não traz, quem paga tem de digitar o valor antes de confirmar.'),
 ('O que é o Pix Copia e Cola?',
  'É o mesmo conteúdo do QR Code em forma de texto, começando com 000201. Você manda por WhatsApp, e-mail ou mensagem; a pessoa copia e cola na opção Pix Copia e Cola do app. Serve para quem está pagando pelo próprio celular e não tem como apontar a câmera.'),
 ('Funciona com Nubank, Caixa, Banco do Brasil, Santander, PicPay e Mercado Pago?',
  'O código segue o padrão BR Code do Banco Central, que todos os participantes do Pix leem. O que importa é a chave estar cadastrada na sua conta, seja em qual banco for. Antes de imprimir, faça um teste: leia o QR com o celular de outra pessoa e veja se aparece o seu nome. Não precisa concluir o pagamento.'),
 ('O nome que eu digito é o que aparece para quem paga?',
  'Não conte com isso. As regras do Banco Central mandam o app de quem paga mostrar o nome do recebedor e o CPF (com parte escondida) ou o CNPJ antes de confirmar. Faça o teste com outro celular e veja o que aparece. Para evitar confusão, digite o nome como está na sua conta.'),
 ('Posso usar CPF como chave na placa? Aparece para todo mundo?',
  'Pode. O CPF fica dentro do QR, então quem ler o código com um leitor comum consegue ver os números. Se não quiser expor o CPF, use uma chave aleatória ou o e-mail. A opção “Mostrar a chave na placa” vem desmarcada.'),
 ('Para que serve o identificador (txid)?',
  'É um código curto, só com letras e números, para você saber de qual pedido ou mês é o pagamento. Dependendo do banco, ele aparece nos detalhes do Pix recebido. No QR estático ele é opcional; sem ele o código leva ***.'),
 ('Dá para ler um QR Code Pix para ver os dados (decode)?',
  'Sim. Na caixa “Conferir” logo abaixo do gerador, cole o Pix Copia e Cola ou escolha a foto de um QR. Aparecem chave, nome, cidade, valor, identificador e se o CRC está certo. Também roda só no seu aparelho.'),
 ('Posso colocar o QR Code no Canva ou num cartaz meu?',
  'Pode. Baixe o PNG ou o SVG e coloque na sua arte. Não mude a cor para algo claro, não estique só um lado e deixe uma borda branca em volta. Depois de imprimir, teste a leitura com um celular.'),
]

T_CAMPOS = table(['ID', 'Campo', 'Tamanho', 'O que vai'], [
    ['00', 'Versão do payload', '2', 'sempre 01'],
    ['26', 'Conta Pix', 'até 99', 'subcampos 00 = br.gov.bcb.pix (14), 01 = chave (até 77), 02 = descrição (opcional, até 72)'],
    ['52', 'Categoria do comércio', '4', '0000 quando não informado'],
    ['53', 'Moeda', '3', '986 (real)'],
    ['54', 'Valor', 'até 13', 'opcional; ponto como separador, ex.: 150.00'],
    ['58', 'País', '2', 'BR'],
    ['59', 'Nome do recebedor', '1 a 25', 'obrigatório'],
    ['60', 'Cidade', '1 a 15', 'obrigatório'],
    ['62', 'Dados adicionais', 'até 29', 'subcampo 05 = identificador (txid), até 25, ou ***'],
    ['63', 'CRC16', '4', 'conferência; polinômio 1021, valor inicial FFFF'],
])

T_CHAVES = table(['Tipo de chave', 'Como você pode digitar', 'Como entra no código'], [
    ['CPF', '123.456.789-09', '12345678909 (só números)'],
    ['CNPJ', '12.ABC.345/01DE-35 ou 00.038.166/0001-05', '12ABC34501DE35 (sem pontos, barra e traço)'],
    ['Celular', '(61) 91234-5678', '+5561912345678 (com +55 e DDD)'],
    ['E-mail', 'Fulano@Exemplo.com', 'fulano@exemplo.com (em minúsculas, sem espaços)'],
    ['Chave aleatória', '123e4567-e12b-12d1-a456-426655440000', 'os 36 caracteres com hífens'],
])

T_OFICIAL = table(['Trecho', 'Significa'], [
    ['000201', 'campo 00, 2 caracteres, valor 01'],
    ['26 58 …', 'conta Pix com 58 caracteres: 0014br.gov.bcb.pix + 0136 + a chave aleatória de 36'],
    ['52040000', 'categoria 0000'],
    ['5303986', 'moeda 986, o real'],
    ['5802BR', 'país BR'],
    ['5913Fulano de Tal', 'nome com 13 caracteres'],
    ['6008BRASILIA', 'cidade com 8 caracteres'],
    ['62070503***', 'dados adicionais: identificador *** (sem txid)'],
    ['63041D3D', 'CRC calculado sobre tudo o que vem antes, inclusive o 6304'],
])

T_TIPOS = table(['', 'QR estático (este gerador)', 'QR dinâmico'], [
    ['Onde ficam os dados', 'dentro do próprio QR', 'num endereço (URL) do banco ou da empresa de pagamento'],
    ['Valor', 'livre ou fixo', 'definido na cobrança'],
    ['Pode pagar várias vezes', 'sim', 'em geral é de uso único (campo 01 = 12)'],
    ['Vencimento, juros, multa', 'não', 'pode ter'],
    ['Precisa de contrato ou API', 'não', 'sim, com um banco ou PSP'],
    ['Bom para', 'placa de balcão, feira, doação, cobrança simples', 'loja virtual, boleto com Pix, pedidos com baixa automática'],
])

T_EX = table(['Caso', 'Chave', 'Valor', 'Identificador', 'Por quê'], [
    ['Barraca de feira', 'celular', 'em branco', '—', 'cada cliente paga um valor diferente'],
    ['Diarista cobrando R$ 150', 'chave aleatória', '150,00', 'DIARIA1201', 'valor fixo evita erro de digitação'],
    ['MEI de bolo no pote', 'CNPJ', 'em branco', '—', 'o cliente vê o nome da empresa'],
    ['Vaquinha da formatura', 'e-mail', 'em branco', 'FORMATURA', 'fácil de mandar pelo grupo como Copia e Cola'],
])

ANS = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       '<b>Resposta rápida:</b> digite a chave Pix, o nome e a cidade; o QR Code Pix estático aparece na hora, com o código Pix Copia e Cola ao lado. '
       'Deixe o valor em branco para o cliente digitar quanto vai pagar, ou preencha para fixar. Baixe em PNG ou SVG, ou a placa A4 em PDF para imprimir. '
       'Tudo é feito no seu navegador: a chave não sai do seu aparelho.</p>')

ART = ANS + '''<h2 id="como">Como gerar o QR Code Pix em 1 minuto</h2>
<ol><li>Escolha o tipo de chave ou deixe em “Detectar sozinho”. Cole a chave exatamente como ela aparece no app do seu banco, na área de chaves Pix.</li>
<li>Escreva o nome do recebedor e a cidade. São campos obrigatórios do padrão, mesmo que o app de quem paga mostre o nome cadastrado no banco.</li>
<li>Valor: em branco para valor livre, ou preencha para um valor fixo (aceita 25, 25,90 ou 1.250,00).</li>
<li>Se quiser, abra “Mais opções” e coloque um identificador, como PEDIDO123, para achar o pagamento no extrato.</li>
<li>Pronto: copie o Pix Copia e Cola, baixe o PNG ou o SVG, ou baixe a placa A4 em PDF.</li></ol>
<p>Depois de gerar, o próprio site lê o QR de volta e compara com o texto. A mensagem verde quer dizer que o desenho tem exatamente o mesmo conteúdo do Copia e Cola e que o código de conferência (CRC) está certo.</p>

<h2 id="campos">O que vai dentro de um QR Code Pix</h2>
<p>O QR Code Pix é um texto no padrão <b>BR Code</b>, que o Banco Central montou em cima do padrão internacional EMV para QR de pagamento. Cada informação vem em três partes: um número de campo com 2 dígitos, o tamanho com 2 dígitos e o conteúdo. Por isso todo código começa com 000201: campo 00, tamanho 02, conteúdo 01.</p>
''' + T_CAMPOS + '''
<p>O último campo, 63, é um CRC16: uma conta feita com todos os caracteres anteriores. Se alguém trocar uma letra do Copia e Cola, o CRC deixa de bater e o código deixa de ser válido. É por isso que não dá para “editar à mão” um código pronto: muda um número, tem de calcular o CRC de novo.</p>
<h3 id="oficial">O exemplo oficial do Banco Central, parte por parte</h3>
<p>O manual do Pix traz este código de exemplo, com uma chave aleatória, o nome Fulano de Tal e a cidade BRASILIA. Este gerador produz exatamente a mesma sequência, até o CRC <b>1D3D</b>:</p>
''' + brk(OFFICIAL) + T_OFICIAL + '''
<p>Com valor fixo de R$ 150,00 e o identificador ALUGUEL0127, o mesmo recebedor fica assim. Repare no campo 5406150.00 e no 62 maior:</p>
''' + brk(EX2) + '''

<h2 id="chaves">Tipos de chave Pix: como digitar cada uma</h2>
''' + T_CHAVES + '''
<ul><li><b>CPF e CNPJ</b> são conferidos pelos dígitos verificadores, então um número trocado já aparece como erro aqui. O CNPJ também pode ser no formato alfanumérico, com letras nas 12 primeiras posições, que já aparece no manual do Pix.</li>
<li><b>Celular</b> entra com +55, DDD e os 9 dígitos. Se você digitar só DDD e número, o +55 é colocado. Um detalhe: 11 números soltos podem ser um CPF ou um celular. Se o número passar na conta do CPF, o gerador entende CPF; se era celular, mude o tipo na lista.</li>
<li><b>E-mail</b> pode ter até 77 caracteres e não aceita espaço nem acento. O gerador passa o e-mail para minúsculas.</li>
<li><b>Chave aleatória</b> (EVP) é aquele código de 36 caracteres com quatro hífens que o banco cria para você. É a melhor escolha para placa e grupo de WhatsApp quando você não quer mostrar CPF, telefone ou e-mail: quem lê o QR vê só a sequência sem sentido.</li></ul>
<p>A tela de confirmação de um QR estático não precisa mostrar a sua chave, mas o código em si não é secreto: qualquer leitor de QR mostra o texto. Se privacidade importa, use a chave aleatória.</p>

<h2 id="estatico">Valor fixo ou livre, estático ou dinâmico</h2>
<p><b>Valor livre</b> é o QR sem o campo 54. Quem paga digita o valor. É o que funciona para balcão, feira, gorjeta, doação. <b>Valor fixo</b> leva o campo 54 e o app de quem paga não deixa alterar. Use quando o preço é sempre o mesmo, como mensalidade, diária ou um ingresso.</p>
''' + T_TIPOS + '''
<p>Este site faz só o QR estático porque o dinâmico depende de uma cobrança registrada no sistema de um banco ou de uma empresa de pagamento (PSP), com contrato e acesso à API do Pix. Para baixa automática de pedidos numa loja virtual, fale com o seu banco. Para receber de forma simples, o estático resolve.</p>

<h2 id="exemplos">Exemplos prontos</h2>
''' + T_EX + '''
<h3>1. Barraca de feira, valor livre</h3>
<p>Dona Lúcia vende frutas e usa a chave do celular. Ela gera o QR sem valor e imprime a placa A4. O cliente lê, digita R$ 18,50 e confirma. Uma placa serve o dia inteiro, para todo mundo. Como o celular dela aparece dentro do código, uma opção é criar uma chave aleatória só para a barraca.</p>
<h3>2. Diarista com valor fixo e identificador</h3>
<p>Paula cobra R$ 150 por diária. Ela gera um QR com valor 150,00 e identificador DIARIA1201, manda o PNG ou o Copia e Cola pelo WhatsApp, e a cliente não precisa digitar nada. No mês seguinte, gera outro com DIARIA0102. O identificador tem de ser só letras e números, sem espaço e sem acento.</p>
<h3>3. MEI com CNPJ no balcão</h3>
<p>Para quem vende como MEI, a chave CNPJ faz o app de quem paga mostrar o nome da empresa e o CNPJ inteiro, o que passa mais confiança. Imprima a placa A4, plastifique e cole no balcão na altura dos olhos.</p>
<h3>4. Vaquinha de formatura</h3>
<p>A comissão usa a chave e-mail da conta da turma, deixa o valor livre e põe FORMATURA no identificador. Em vez de imagem, manda o Pix Copia e Cola no grupo: no celular, copiar e colar é mais fácil do que ler um QR que está na mesma tela.</p>

<h2 id="imprimir">Como imprimir o QR Code Pix (placa A4)</h2>
<ul><li>Baixe a placa A4 em PDF e imprima em “tamanho real” ou 100%, não em “ajustar à página”. A área do QR, já com a borda branca, tem <b>13,5 cm</b> de lado; o desenho preto fica um pouco menor. Dá para ler de longe sem esforço.</li>
<li>O QR da placa é desenhado em vetor, então fica nítido em qualquer impressora. Para um adesivo menor, use o SVG (não perde qualidade) ou o PNG de mais de 1.000 pixels.</li>
<li>Não imprima menor que uns 3 cm de lado e mantenha a borda branca em volta do desenho. Contraste é tudo: preto no branco lê melhor que qualquer cor.</li>
<li>Papel brilhante e plástico de plastificação podem refletir luz. Se o celular falhar, incline a placa ou use plastificação fosca.</li>
<li>Antes de colar no balcão, leia o QR com o celular de outra pessoa e confira o nome. Não precisa pagar para testar: basta cancelar na tela de confirmação.</li></ul>
<p>Se você prefere fazer uma arte no Canva ou em outro editor, baixe o PNG ou o SVG daqui e use como imagem. Só não deforme o QR nem coloque texto por cima dele.</p>

<h2 id="bancos">Gerar no app do banco ou aqui?</h2>
<p>Os apps de banco e de carteira digital, como Nubank, Caixa, Banco do Brasil, Santander, PicPay e Mercado Pago, costumam ter uma opção de receber ou cobrar com QR Code. Quando você só precisa de um código rápido, é um bom caminho. Este gerador ajuda quando você quer outra coisa: um PNG de alta resolução ou SVG para gráfica, a placa A4 pronta, um identificador escolhido por você, ou gerar o mesmo QR no computador sem abrir o app. O código segue o mesmo padrão do Banco Central, então qualquer app que lê Pix lê este QR.</p>

<h2 id="seguranca">Segurança: o que quem paga deve conferir</h2>
<p>As regras do Banco Central para os apps (Requisitos Mínimos para a Experiência do Usuário) dizem o que aparece antes de confirmar um Pix por QR Code estático:</p>
<ul><li>o <b>nome</b> do recebedor e o CPF com parte escondida, ou o CNPJ completo;</li>
<li>o valor lido do QR, que não pode ser alterado; se o QR não tem valor, quem paga tem de digitar;</li>
<li>uma opção para cancelar. A tela de confirmação não precisa mostrar a chave Pix.</li></ul>
<p>Na prática, quem paga deve olhar o nome antes de digitar a senha. Para quem recebe, vale conferir a placa de vez em quando: um adesivo com outro QR colado por cima é um golpe simples. Se você manda o Copia e Cola por mensagem, mande também o seu nome, para o cliente comparar com o que o app mostra.</p>
<p>O QR Code Pix só serve para receber. Ele não dá acesso à sua conta, à sua senha nem ao saldo. Por isso não há problema em deixá-lo exposto, desde que você aceite que a chave escrita nele seja vista.</p>

<h2 id="erros">Erros comuns e por que o QR não funciona</h2>
<ul><li><b>Chave errada ou apagada.</b> O QR é aceito pelo app, mas aparece “chave não encontrada”. Copie a chave direto da área de chaves do seu banco.</li>
<li>Celular sem DDD ou com 8 dígitos. A chave de celular precisa de DDD e dos 9 dígitos.</li>
<li><b>Espaço ou acento no identificador.</b> O txid aceita só A–Z, a–z e 0–9, até 25.</li>
<li><b>Copia e Cola cortado.</b> Se o WhatsApp quebrar o texto ou alguém copiar sem o final, o CRC não bate. Use o botão “Copiar código” e mande numa mensagem separada.</li>
<li><b>Valor com vírgula no lugar errado.</b> Aqui você pode digitar 1.250,00; dentro do código ele vira 1250.00, com ponto, como pede o padrão.</li>
<li><b>QR esticado ou com cor clara.</b> Deformar ou clarear o desenho em outro programa é a causa mais comum de “não lê” em placas feitas à mão.</li></ul>

<h2 id="privacidade">Seus dados ficam no seu aparelho</h2>
<p>O QR, o PNG, o SVG e o PDF são criados por JavaScript dentro do seu navegador. Nada é enviado para o nosso servidor nem guardado depois que você fecha a página. A caixa de conferência também lê a imagem localmente.</p>
''' + faq_html(FAQ, heading='Perguntas frequentes').replace('<h2 style="margin-top:22px">Perguntas frequentes</h2>', '<h2 id="faq" style="margin-top:22px">Perguntas frequentes</h2>') + f'''
<p class="note">Fontes (conferidas em {DATE_PT}): <a href="{SRC_MANUAL}" rel="nofollow">Banco Central do Brasil – Manual de Padrões para Iniciação do Pix (versão 2.10.0)</a>; <a href="{SRC_BRCODE}" rel="nofollow">Banco Central do Brasil – Manual do BR Code (tamanhos dos campos, CRC16)</a>; <a href="{SRC_UX}" rel="nofollow">Banco Central do Brasil – Requisitos Mínimos para a Experiência do Usuário (versão 7.3)</a>. O exemplo oficial com CRC 1D3D foi reproduzido e conferido com o mesmo cálculo usado no gerador. Este site não é ligado ao Banco Central nem a nenhum banco.</p>'''

TOC = [('form', 'Gerador'), ('conferir', 'Conferir um código'), ('como', 'Como gerar'), ('campos', 'O que vai no QR'), ('chaves', 'Tipos de chave'),
       ('estatico', 'Valor fixo, estático e dinâmico'), ('exemplos', 'Exemplos'), ('imprimir', 'Imprimir a placa'), ('bancos', 'App do banco ou aqui'),
       ('seguranca', 'Segurança'), ('erros', 'Erros comuns'), ('faq', 'Perguntas frequentes')]


def main():
    tpl = 'br/calculadora-desconto.html'
    s = open(os.path.join(ORIG, tpl), encoding='utf-8').read()
    old = 'https://honglifecalc.com/' + tpl
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + TITLE, s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + DESC, s, count=1)
    s = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + H1, s, count=1)
    s = s.replace(old, URL)
    OG = 'https://honglifecalc.com/assets/og/br-gerador-qr-code-pix.png'
    s = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + OG, s, count=1)
    s = re.sub(r'(<meta name="twitter:image" content=")[^"]*', lambda m: m.group(1) + OG, s, count=1)
    assert '/assets/og/br-gerador-qr-code-pix.png' in s and 'loan-calculator.png' not in s
    assert old not in s
    s = re.sub(r'<meta name="(robots|googlebot)"[^>]*>', '', s)
    s = re.sub(r'<link rel="alternate" hreflang[^>]*>', '', s)
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": H1, "url": URL, "description": DESC,
           "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "inLanguage": "pt-BR", "isAccessibleForFree": True,
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Hong Life", "item": "https://honglifecalc.com/"},
              {"@type": "ListItem", "position": 2, "name": "Calculadoras do Brasil", "item": "https://honglifecalc.com/br/"},
              {"@type": "ListItem", "position": 3, "name": H1, "item": URL}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in FAQ]}]
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    s = s.replace('</head>', ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)
                  + CSS + TOP_CSS + '</head>', 1)
    s = re.sub(r'<header class="hero">.*?</header>', '<header class="hero"><div class="in"><span class="year">🇧🇷 Grátis · sem cadastro · nada sai do seu aparelho</span>'
               f'<h1>{H1}</h1><p>QR Code Pix estático com ou sem valor, Pix Copia e Cola e placa A4 para imprimir – no padrão BR Code do Banco Central.</p></div></header>',
               s, count=1, flags=re.S)
    s = re.sub(r'<section class="app">.*?</section></section>', lambda m: '<section class="app">' + FORM + '</section>', s, count=1, flags=re.S)
    top = (f'<!--hl:deep--><div class="hl-by"><span>Por <b>Hong Life Calculators</b></span><span>Conferido em <b>{DATE_PT}</b></span>'
           '<span>Fonte <b>Banco Central do Brasil (BR Code / Pix)</b></span></div><details class="card hl-toc" open><summary>Nesta página</summary><ol>'
           + ''.join(f'<li><a href="#{i}">{n}</a></li>' for i, n in TOC) + '</ol></details>')
    s = s.replace('<section class="app">', top + '<section class="app">', 1)
    s = re.sub(r'<article class="card help">.*?</article>', lambda m: '<article class="card help">' + TBL_CSS + ANS + re.sub(r'<b>(.*?)</b>', lambda b: b.group(0) if re.search(r'\d', b.group(1)) else b.group(1), ART[len(ANS):]) + '</article>', s, count=1, flags=re.S)
    s = re.sub(r"<script>\n\(function\(\)\{'use strict';.*?</script>", lambda m: JS, s, count=1, flags=re.S)
    s = re.sub(r'<script src="/assets/hl-viz\.js[^"]*" defer></script>', '', s)
    s = s.replace('Simulação aproximada; não é recomendação de investimento.', 'O QR Code é gerado no seu navegador; nenhum dado é enviado.')
    s = s.replace('Última revisão: novembro de 2026', 'Última revisão: dezembro de 2026')
    assert 'id="cc"' in s and 'hlqr-pay.js' in s and 'noindex' not in s and 'hl-ans' in s and '1D3D' in s and 'id="faq"' in s
    assert 'Preço original' not in s and 'calc()' not in s
    out = os.path.join(OUT, PATH.lstrip('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    print(out, len(s), 'EX2', EX2)


main()
