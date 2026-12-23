/* 홍라이프 — 도구 별점 + 나만 보는 의견 (두 사이트 공용, 2026-12-10)
   서버: build/worker/hl-rate.js (Cloudflare Worker). API 주소가 비어 있으면 아무것도 안 보여요. */
(function () {
  'use strict';
  var API = window.HLRATE_API || 'https://hl-rate.85hongdongwoo.workers.dev';
  if (!API || API.indexOf('__') === 0) return;
  var site = /honglifecalc\.com$/.test(location.hostname) ? 'calc' : 'kr';
  var P = site + ':' + location.pathname.replace(/\/index\.html$/, '/');
  var ko = /^ko/i.test(document.documentElement.lang || '') || site === 'kr';
  var PT = { q: 'Esta calculadora ajudou?', thx: 'Obrigado!', avg: 'Média', ppl: 'avaliações', ask: 'Quer sugerir algo ou apontar um erro? Só quem fez o site lê — nada é publicado.', ph: 'Ex.: quero baixar o resultado em planilha', send: 'Enviar', sent: 'Enviado — obrigado!', err: 'Tente de novo daqui a pouco.', change: 'Toque numa estrela de novo para mudar a nota.' };
  /* 독일(/de/) 페이지 — 독일어 (2026-12-23). 다른 독일어권(/at/ /ch/)은 지금처럼 영어 그대로 */
  var DE = (!ko && /^\/de\//.test(location.pathname)) ? { q: 'War dieser Rechner hilfreich?', thx: 'Danke!', avg: 'Durchschnitt', ppl: 'Bewertungen', ask: 'Fehlt etwas oder stimmt etwas nicht? Das liest nur der Betreiber – nichts wird veröffentlicht.', ph: 'z. B. Ergebnis als Tabelle herunterladen', send: 'Senden', sent: 'Gesendet – danke!', err: 'Bitte gleich noch einmal versuchen.', change: 'Tippe erneut auf einen Stern, um die Bewertung zu ändern.', star: ' Stern', stars: ' Sterne' } : null;
  var JA = (!ko && /^\/jp\//.test(location.pathname)) ? { q: 'このツールは役に立ちましたか？', thx: 'ありがとうございます！', avg: '平均', ppl: '件', ask: '追加してほしい機能や直してほしい点があれば教えてください。公開されず、作成者だけが読みます。', ph: '例：結果を表で保存したい', send: '送信', sent: '送信しました。ありがとうございます！', err: 'しばらくしてからもう一度お試しください。', change: '星をもう一度押すと変更できます。', star: ' つ星', stars: ' つ星' } : null; /* 일본 (jp 2026-12-23) */
  var FR = (!ko && /^\/fr\//.test(location.pathname)) ? { q: 'Ce calculateur vous a-t-il aidé ?', thx: 'Merci !', avg: 'Moyenne', ppl: 'avis', ask: 'Une idée ou une erreur à signaler ? Seul l’auteur du site le lit – rien n’est publié.', ph: 'ex. télécharger le résultat en tableau', send: 'Envoyer', sent: 'Envoyé – merci !', err: 'Réessayez dans un instant.', change: 'Touchez à nouveau une étoile pour modifier votre note.', star: ' étoile', stars: ' étoiles' } : null; /* France (fr 2026-12-23) */
  var ES = (!ko && /^\/es\//.test(location.pathname)) ? { q: '¿Te ha servido esta calculadora?', thx: '¡Gracias!', avg: 'Media', ppl: 'valoraciones', ask: '¿Quieres sugerir algo o avisar de un error? Solo lo lee quien hace la web; no se publica nada.', ph: 'p. ej., descargar el resultado en una tabla', send: 'Enviar', sent: 'Enviado. ¡Gracias!', err: 'Inténtalo de nuevo dentro de un momento.', change: 'Vuelve a tocar una estrella para cambiar tu valoración.', star: ' estrella', stars: ' estrellas' } : null; /* España (es 2026-12-23) */
  var MX = (!ko && /^\/mx\//.test(location.pathname)) ? { q: '¿Te sirvió esta calculadora?', thx: '¡Gracias!', avg: 'Promedio', ppl: 'opiniones', ask: '¿Algo que debamos agregar o corregir? Solo lo lee quien hizo el sitio; no se publica.', ph: 'ej. descargar el resultado en una tabla', send: 'Enviar', sent: 'Enviado. ¡Gracias!', err: 'Inténtalo de nuevo en un momento.', change: 'Toca otra estrella para cambiar tu calificación.', star: ' estrella', stars: ' estrellas' } : null; /* México (mx 2026-12-23) */
  var ID = (!ko && /^\/id\//.test(location.pathname)) ? { q: 'Apakah kalkulator ini membantu?', thx: 'Terima kasih!', avg: 'Rata-rata', ppl: 'penilaian', ask: 'Ada yang perlu ditambah atau diperbaiki? Hanya pembuat situs yang membaca ini — tidak dipublikasikan.', ph: 'mis. unduh hasilnya dalam bentuk tabel', send: 'Kirim', sent: 'Terkirim — terima kasih!', err: 'Coba lagi sebentar lagi.', change: 'Ketuk bintang lagi untuk mengubah penilaianmu.', star: ' bintang', stars: ' bintang' } : null; /* Indonesia (id 2026-12-23) */
  var ZH = (!ko && /^\/zh\//.test(location.pathname)) ? { q: '这个计算器对你有帮助吗？', thx: '谢谢！', avg: '平均', ppl: '人评分', ask: '有想增加或需要改正的地方吗？只有网站作者能看到，不会公开。', ph: '例如：把结果下载成表格', send: '发送', sent: '已发送，谢谢！', err: '请稍后再试。', change: '再点一次星星就能修改评分。', star: ' 星', stars: ' 星' } : null; /* 中国 (zh 2026-12-23) */
  var TR = (!ko && /^\/tr\//.test(location.pathname) && /^tr/i.test(document.documentElement.lang || '')) ? { q: 'Bu araç işinize yaradı mı?', thx: 'Teşekkürler!', avg: 'Ortalama', ppl: 'değerlendirme', ask: 'Eklememizi ya da düzeltmemizi istediğiniz bir şey var mı? Yalnızca site sahibi okur, yayımlanmaz.', ph: 'Örn. sonucu tablo olarak indirmek istiyorum', send: 'Gönder', sent: 'Gönderildi, teşekkürler!', err: 'Lütfen biraz sonra yeniden deneyin.', change: 'Puanınızı değiştirmek için yıldıza yeniden dokunun.', star: ' yıldız', stars: ' yıldız' } : null; /* Türkiye — yalnızca Türkçe sayfalar (tr 2026-12-23) */
  var VN = (!ko && /^\/vn\//.test(location.pathname) && /^vi/i.test(document.documentElement.lang || '')) ? { q: 'Công cụ này có giúp ích cho bạn không?', thx: 'Cảm ơn bạn!', avg: 'Trung bình', ppl: 'lượt đánh giá', ask: 'Bạn muốn chúng tôi thêm hoặc sửa điều gì? Chỉ người làm trang web đọc, không công khai.', ph: 'Ví dụ: tải kết quả về dạng bảng', send: 'Gửi', sent: 'Đã gửi, cảm ơn bạn!', err: 'Vui lòng thử lại sau ít phút.', change: 'Chạm lại vào ngôi sao để đổi đánh giá.', star: ' sao' } : null; /* Việt Nam — chỉ trang tiếng Việt (최종 검토 4, 2026-12-23) */
  var NL = (!ko && /^\/nl\//.test(location.pathname) && /^nl/i.test(document.documentElement.lang || '')) ? { q: 'Had je hier iets aan?', thx: 'Bedankt!', avg: 'Gemiddeld', ppl: 'beoordelingen', ask: 'Mist er iets of klopt er iets niet? Alleen de maker leest dit – er wordt niets gepubliceerd.', ph: 'bijv. de uitkomst als tabel downloaden', send: 'Versturen', sent: 'Verstuurd – bedankt!', err: 'Probeer het zo nog eens.', change: 'Tik nog een keer op een ster om je beoordeling te wijzigen.', star: ' ster', stars: ' sterren' } : null; /* Nederland — alleen Nederlandstalige pagina's (nl 2026-12-23) */
  var NB = (!ko && /^\/no\//.test(location.pathname) && /^(nb|no)/i.test(document.documentElement.lang || '')) ? { q: 'Var dette verktøyet nyttig?', thx: 'Takk!', avg: 'Snitt', ppl: 'vurderinger', ask: 'Savner du noe, eller er noe feil? Bare den som lager siden, leser dette – ingenting blir publisert.', ph: 'f.eks. laste ned resultatet som tabell', send: 'Send', sent: 'Sendt – takk!', err: 'Prøv igjen om litt.', change: 'Trykk på en stjerne igjen for å endre vurderingen.', star: ' stjerne', stars: ' stjerner' } : null; /* Norge — bare norske sider (no 2026-12-23) */
  var TW = (!ko && /^\/tw\//.test(location.pathname) && /^zh/i.test(document.documentElement.lang || '')) ? { q: '這個工具對你有幫助嗎？', thx: '謝謝！', avg: '平均', ppl: '人評分', ask: '有想新增或需要修正的地方嗎？只有網站作者看得到，不會公開。', ph: '例如：把結果下載成表格', send: '送出', sent: '已送出，謝謝！', err: '請稍後再試。', change: '再點一次星星就能修改評分。', star: ' 星', stars: ' 星' } : null; /* 台灣 — 只用在繁體中文頁面 (최종 검토 5, 2026-12-23) */
  var T = TW ? TW : NB ? NB : NL ? NL : DE ? DE : JA ? JA : FR ? FR : ES ? ES : MX ? MX : ID ? ID : ZH ? ZH : TR ? TR : VN ? VN : (!ko && /^pt/i.test(document.documentElement.lang || '')) ? PT : ko ? { q: '이 도구 어땠나요?', thx: '고마워요!', avg: '평균', ppl: '명', ask: '바라는 점이나 고쳤으면 하는 점이 있으면 남겨 주세요. 공개되지 않고 만든 사람에게만 전달돼요.', ph: '예: 결과를 엑셀로 받고 싶어요', send: '보내기', sent: '전달했어요. 고마워요!', err: '잠시 뒤 다시 해 주세요.', change: '별을 다시 누르면 바꿀 수 있어요.' }
    : { q: 'Was this tool helpful?', thx: 'Thanks!', avg: 'Average', ppl: 'ratings', ask: 'Anything we should add or fix? Only the maker sees this — it is never published.', ph: 'e.g. Let me download the result as a spreadsheet', send: 'Send', sent: 'Sent — thank you!', err: 'Please try again in a moment.', change: 'Tap a star again to change your rating.' };
  var anchor = document.getElementById('tool') || document.getElementById('bw') || document.getElementById('sk') || document.getElementById('hl-steps') || document.getElementById('out');
  if (!anchor) return;
  var host = anchor.closest('section') || anchor;
  if (document.querySelector('.hlrate')) return;
  function ls(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  var cid = ls('hlrate:cid'); if (!cid) { cid = (Math.random().toString(36).slice(2) + Date.now().toString(36) + Math.random().toString(36).slice(2)).replace(/[^a-z0-9]/g, '').slice(0, 24); ls('hlrate:cid', cid); }
  var mine = +ls('hlrate:' + P) || 0;
  var acc = site === 'calc' ? '#4F46E5' : '#14286A', star = site === 'calc' ? '#7C3AED' : '#F5B301';
  var css = '.hlrate{margin:14px 0 0;padding:16px 18px;border:1px solid #E5E7EB;border-radius:18px;background:#fff;color:#0F172A}' +
    '.hlrate .r1{display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px}.hlrate b{font-size:16px}' +
    '.hlrate .st{display:inline-flex;gap:2px}.hlrate .st button{width:40px;height:40px;border:0;background:none;font-size:28px;line-height:1;color:#CBD5E1;cursor:pointer;padding:0}' +
    '.hlrate .st button.on{color:' + star + '}.hlrate .st button:focus-visible{outline:3px solid rgba(79,70,229,.35);border-radius:8px}' +
    '.hlrate .av{font-size:14px;color:#475569}.hlrate .fb{margin-top:10px}.hlrate .fb p{margin:0 0 6px;font-size:14px;color:#475569}' +
    '.hlrate textarea{width:100%;box-sizing:border-box;min-height:70px;font:16px/1.4 inherit;padding:10px 12px;border:1px solid #CBD5E1;border-radius:12px;resize:vertical}' +
    '.hlrate .sd{margin-top:6px;min-height:40px;padding:0 16px;border-radius:10px;border:0;background:' + acc + ';color:#fff;font:600 14px inherit;cursor:pointer}' +
    '.hlrate .ms{font-size:13px;color:#047857;margin-left:8px}';
  var stl = document.createElement('style'); stl.textContent = css; document.head.appendChild(stl);
  var box = document.createElement('section'); box.className = 'hlrate'; box.setAttribute('aria-label', T.q);
  box.innerHTML = '<div class="r1"><b>' + T.q + '</b><span class="st" role="radiogroup" aria-label="' + T.q + '">' +
    [1, 2, 3, 4, 5].map(function (i) { return '<button type="button" role="radio" aria-checked="false" aria-label="' + i + (ko ? '점' : DE ? (i > 1 ? DE.stars : DE.star) : JA ? JA.star : FR ? (i > 1 ? FR.stars : FR.star) : ES ? (i > 1 ? ES.stars : ES.star) : MX ? (i > 1 ? MX.stars : MX.star) : ID ? ID.star : ZH ? ZH.star : TR ? TR.star : VN ? VN.star : NL ? (i > 1 ? NL.stars : NL.star) : NB ? (i > 1 ? NB.stars : NB.star) : TW ? TW.star : ' star' + (i > 1 ? 's' : '')) + '" data-s="' + i + '">★</button>'; }).join('') +
    '</span><span class="av"></span></div><div class="fb" hidden><p>' + T.ask + '</p><textarea maxlength="600" placeholder="' + T.ph + '"></textarea><button type="button" class="sd">' + T.send + '</button><span class="ms" aria-live="polite"></span></div>';
  host.after(box);
  var btns = box.querySelectorAll('.st button'), av = box.querySelector('.av'), fb = box.querySelector('.fb');
  function paint(v) { btns.forEach(function (b) { var on = +b.dataset.s <= v; b.classList.toggle('on', on); b.setAttribute('aria-checked', String(+b.dataset.s === v)); }); }
  function showAvg(d) { if (d && d.n >= 3) av.textContent = T.avg + ' ' + d.avg.toFixed(1) + ' · ' + d.n.toLocaleString() + (ko ? T.ppl : ' ' + T.ppl); else if (mine) av.textContent = T.change; }
  paint(mine); if (mine) fb.hidden = false;
  fetch(API + '/r?p=' + encodeURIComponent(P)).then(function (r) { return r.json(); }).then(showAvg).catch(function () {});
  btns.forEach(function (b) {
    b.addEventListener('mouseenter', function () { paint(+b.dataset.s); });
    b.addEventListener('mouseleave', function () { paint(mine); });
    b.addEventListener('click', function () {
      mine = +b.dataset.s; ls('hlrate:' + P, String(mine)); paint(mine); fb.hidden = false; av.textContent = T.thx;
      fetch(API + '/r', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ p: P, s: mine, c: cid }) })
        .then(function (r) { return r.json(); }).then(function (d) { if (d && d.ok) showAvg(d); }).catch(function () {});
      try { if (window.gtag) gtag('event', 'tool_rating', { rating: mine, page_path: location.pathname }); } catch (e) {}
    });
  });
  box.querySelector('.sd').addEventListener('click', function () {
    var ta = box.querySelector('textarea'), ms = box.querySelector('.ms'), t = ta.value.trim();
    if (t.length < 2) { ta.focus(); return; }
    fetch(API + '/f', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ p: P, t: t, s: mine, l: document.documentElement.lang }) })
      .then(function (r) { if (!r.ok) throw 0; ta.value = ''; ms.textContent = T.sent; })
      .catch(function () { ms.style.color = '#B91C1C'; ms.textContent = T.err; });
  });
})();
