"""모든 언어 페이지 맨 위 머리글에 ☆ 즐겨찾기 · 즐겨찾기 목록 · 앱 설치 버튼을 넣고,
분야 타일 이름이 잘리는 문제(글자 아래쪽이 잘림, '단위 변환·그…'처럼 끊김)를 고친다. 배포 때 실행.
- JS: _site/assets/app.js, _site/ko/assets/app.js 끝에 덧붙임 (거의 모든 페이지가 둘 중 하나를 불러옴)
- CSS: _site/assets/hl-unify.css 끝에 덧붙임 (+ JS가 같은 CSS를 한 번 더 넣어 이 파일이 없는 페이지도 적용)
즐겨찾기는 이 기기 브라우저(localStorage 'hl-favs')에만 저장되고 서버로 보내지 않는다."""
import os, sys

root = sys.argv[1] if len(sys.argv) > 1 else '_site'
MARK = '/* hl-topbar v1 */'

CSS = (MARK + '\n'
       # 분야 타일 이름: 줄 높이를 넉넉히(윈도우 맑은 고딕에서 아래가 잘리던 문제), 좁으면 두 줄로 자연스럽게 줄바꿈
       'html body .hlh-tiles .hlh-tile b,html body .hl-home .hlh-tiles .hlh-tile b{line-height:1.45!important;padding:1px 0 2px!important;'
       'display:block!important;-webkit-line-clamp:unset!important;overflow:visible!important;white-space:normal!important;'
       'word-break:keep-all!important;overflow-wrap:anywhere!important;text-overflow:clip!important}'
       'html body .hl-home .hlh-tiles .hlh-tile{aspect-ratio:auto!important;min-height:104px!important;height:auto!important;overflow:visible!important}'
       'html body .hlh-tiles .hlh-tile span{line-height:1.4!important}'
       # 머리글 버튼 줄
       '.hl-tb{display:flex;align-items:center;gap:6px;margin-left:auto;flex:none}'
       '.hl-tb button{display:inline-flex;align-items:center;gap:5px;height:34px;padding:0 11px;border-radius:999px;border:1px solid #E3D7B8;background:#fff;color:#3A3220;'
       'font:inherit;font-size:13px;font-weight:700;cursor:pointer;white-space:nowrap;line-height:1}'
       '.hl-tb button:hover{border-color:#C9A227}.hl-tb svg{width:16px;height:16px;flex:none}'
       '.hl-tb .hl-tb-star[aria-pressed="true"]{background:#FFF4D6;border-color:#C9A227;color:#8A6414}'
       '.hl-tb .hl-tb-star[aria-pressed="true"] svg{fill:#E0A800;stroke:#B8862B}'
       '.hl-tb .hl-tb-n{min-width:18px;height:18px;padding:0 5px;border-radius:999px;background:#FBF4E4;color:#8A6414;font-size:11px;display:inline-grid;place-items:center}'
       '.hl-tb .hl-tb-app{background:#2B2A22;color:#fff;border-color:#2B2A22}'
       '.hl-appbtn{display:none!important}'
       '.hlu-groups{flex-wrap:wrap!important;overflow-x:visible!important;row-gap:6px}'
       '.hl-recent{flex-wrap:wrap!important}.hl-recent>div{min-width:0!important;flex:1 1 100%!important;max-width:100%!important}.hl-recent a{max-width:100%!important;overflow:hidden;text-overflow:ellipsis}'
       '@media(max-width:560px){.hl-tb button{padding:0 9px}.hl-tb .hl-tb-t{display:none}.hl-tb .hl-tb-app .hl-tb-t{display:inline}}'
       '@media(max-width:360px){.hl-tb .hl-tb-app .hl-tb-t{display:none}}'
       '.brandbar .in,.brand .in{display:flex;align-items:center;flex-wrap:nowrap;gap:8px;min-width:0}'
       '.brandbar .in .logo,.brand .in .logo{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}'
       '.brandbar .in .meta,.brand .in .flag,.brandbar .in .langs{min-width:0}'
       '@media(max-width:640px){.brandbar .in .meta{display:none}}'
       # 즐겨찾기 목록 창
       '.hl-fav{position:fixed;z-index:2147483000;top:62px;right:12px;width:min(340px,calc(100vw - 24px));max-height:70vh;overflow:auto;background:#fff;border:1px solid #E3D7B8;'
       'border-radius:16px;box-shadow:0 12px 32px rgba(0,0,0,.18);padding:12px}'
       '.hl-fav h3{margin:2px 4px 8px;font-size:15px}.hl-fav ul{list-style:none;margin:0;padding:0;display:grid;gap:6px}'
       '.hl-fav li{display:flex;align-items:center;gap:6px}.hl-fav li a{flex:1;min-width:0;padding:9px 11px;border-radius:10px;background:#FFFDF6;box-shadow:0 0 0 1px #F0E8D3;'
       'color:#2C3A4F;text-decoration:none;font-size:14px;line-height:1.35;overflow-wrap:anywhere}'
       '.hl-fav li button{flex:none;width:30px;height:30px;border-radius:999px;border:1px solid #E3D7B8;background:#fff;cursor:pointer;font-size:16px;color:#8A6414}'
       '.hl-fav p{margin:6px 4px;color:#6B6450;font-size:13.5px;line-height:1.55}'
       '.hl-tb-tip{position:fixed;z-index:2147483001;left:50%;bottom:24px;transform:translateX(-50%);width:min(420px,calc(100vw - 24px));background:#2B2A22;color:#fff;'
       'border-radius:14px;padding:12px 14px;font-size:14px;line-height:1.55;box-shadow:0 10px 28px rgba(0,0,0,.25)}'
       'html:not(#hlpro) body .brandbar .langs.hl-langs-moved,.brandbar .in .langs.hl-langs-moved{display:none!important}'
       'html body .brand .in,html body .brandbar .in{flex-wrap:nowrap!important}html body .brand .in .logo,html body .brandbar .in .logo{min-width:0;flex:0 1 auto;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}'
       '@media(max-width:430px){html body .brand .in .logo,html body .brandbar .in .logo{white-space:normal;word-break:keep-all;overflow-wrap:normal;line-height:1.15;text-overflow:clip}}'
       '@media(max-width:420px){html:not([lang^="ko"]) body .hl-tb .hl-tb-app .hl-tb-t{display:none!important}}'
       '.hl-flag{width:20px;height:15px;flex:none;border-radius:2px;box-shadow:0 0 0 1px rgba(0,0,0,.12);object-fit:cover;vertical-align:-2px}.hl-flag-g{box-shadow:none;font-size:14px;line-height:15px;text-align:center}.hl-cty .hl-cty-g a{display:inline-flex;align-items:center;gap:6px}.hl-tb .hl-tb-cty .hl-tb-dn{width:13px;height:13px;margin-left:-2px}'
       '.hl-cty .hl-cty-g{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px}.hl-cty .hl-cty-g a{padding:7px 11px;border-radius:999px;background:#FFFDF6;box-shadow:0 0 0 1px #F0E8D3;color:#2C3A4F;text-decoration:none;font-size:13.5px;line-height:1.2}'
       '.hl-cty .hl-cty-g a.on{background:#2B2A22;color:#fff;box-shadow:none}.hl-cty .hl-cty-g a:hover{box-shadow:0 0 0 1px #C9A227}.hl-cty p.hl-cty-r{margin:8px 4px 6px;font-size:12.5px;font-weight:700;color:#6B6450}.hl-cty{width:min(400px,calc(100vw - 24px))}@media(max-width:560px){html body .hl-fav.hl-cty{left:12px;right:12px;width:auto}}'
       'html body .hl-inst{box-sizing:border-box;margin:16px 0;padding:18px;border:1px solid #E5E7EB;border-radius:18px;background:#fff;color:#1F2937}.hl-inst h2{margin:0 0 6px;font-size:20px}.hl-inst .hl-inst-d{margin:0 0 12px;color:#4B5563;font-size:14.5px;line-height:1.6}'
       '.hl-inst .hl-inst-b{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}.hl-inst .hl-inst-b button{display:flex;flex-direction:column;align-items:center;gap:6px;padding:12px 6px;border-radius:14px;border:1px solid #E5E7EB;background:#fff;color:#1F2937;font:inherit;font-size:13.5px;font-weight:700;cursor:pointer;min-width:0}'
       '.hl-inst .hl-inst-b button svg{width:26px;height:26px}.hl-inst .hl-inst-b button span{overflow-wrap:anywhere;text-align:center;line-height:1.3}.hl-inst .hl-inst-b button[aria-selected="true"]{border-color:#2B2A22;box-shadow:0 0 0 1px #2B2A22;background:#FFFDF6}'
       '.hl-inst ol{margin:14px 0 0;padding-left:22px;display:grid;gap:9px}.hl-inst ol li{line-height:1.5}.hl-inst ol li span{display:block;color:#6B7280;font-size:13.5px}'
       '.hl-inst .hl-inst-go{margin-top:12px;display:inline-flex;align-items:center;gap:6px;height:40px;padding:0 16px;border-radius:999px;border:0;background:#2B2A22;color:#fff;font:inherit;font-size:14px;font-weight:700;cursor:pointer}.hl-inst .hl-inst-go svg{width:16px;height:16px}'
       '.hl-inst .hl-inst-dl{margin:12px 0 0;font-size:14px}.hl-inst .hl-inst-dl a{color:#12305C;font-weight:700;text-decoration:underline}'
       'html body .hl-dlc{box-sizing:border-box;margin:16px 0;padding:0!important;border:1px solid #E5E7EB;border-radius:16px;background:#fff}.hl-dlc a{display:flex;align-items:center;gap:12px;padding:14px 16px;text-decoration:none;color:#1F2937}'
       '.hl-dlc .hl-dlc-i{width:40px;height:40px;flex:none;border-radius:12px;background:#2B2A22;color:#fff;display:grid;place-items:center}.hl-dlc .hl-dlc-i svg{width:22px;height:22px}.hl-dlc b{display:block;font-size:16px}.hl-dlc small{display:block;color:#6B7280;font-size:13px;line-height:1.45}'
       '\n')

JS = r'''
/* hl-topbar v1 — 즐겨찾기(☆)·즐겨찾기 목록·앱 설치 버튼 (모든 언어) */
(function(){var w=window,d=document;if(d.querySelector(".hl-tb"))return;
var L=(d.documentElement.lang||"en").toLowerCase(),L2=L.slice(0,2),ZT=/^zh-(tw|hk|hant)/.test(L);
var T={ko:["즐겨찾기","즐겨찾기 목록","앱 설치","즐겨찾기한 계산기가 없어요. 계산기 페이지 위쪽 ☆을 누르면 여기에 모여요.","빼기","아이폰: 아래쪽 공유 버튼(□↑) → '홈 화면에 추가'를 누르면 앱처럼 쓸 수 있어요.","브라우저 메뉴(⋮ 또는 …)에서 '앱 설치' 또는 '홈 화면에 추가'를 누르면 앱처럼 쓸 수 있어요.","이미 앱으로 설치돼 있어요.","이 기기에만 저장돼요."],
en:["Favorite","Favorites","Install app","No favorites yet. Tap ☆ at the top of any calculator to save it here.","Remove","iPhone: tap Share (□↑) → 'Add to Home Screen' to use it like an app.","Open the browser menu (⋮ or …) and choose 'Install app' or 'Add to Home screen'.","Already installed as an app.","Saved on this device only."],
ja:["お気に入り","お気に入り一覧","アプリを追加","お気に入りはまだありません。計算ページ上部の☆を押すとここに保存されます。","削除","iPhone：共有ボタン(□↑)→「ホーム画面に追加」でアプリのように使えます。","ブラウザのメニュー(⋮/…)から「アプリをインストール」または「ホーム画面に追加」を選んでください。","すでにアプリとして追加済みです。","この端末にのみ保存されます。"],
zh:ZT?["收藏","收藏清單","安裝 App","還沒有收藏。點計算頁上方的☆即可存到這裡。","移除","iPhone：點分享(□↑)→「加入主畫面」即可像 App 一樣使用。","在瀏覽器選單(⋮ 或 …)選擇「安裝應用程式」或「加到主畫面」。","已安裝為 App。","只儲存在這台裝置。"]:["收藏","收藏列表","安装应用","还没有收藏。点计算页上方的☆即可保存到这里。","移除","iPhone：点分享(□↑)→「添加到主屏幕」即可像应用一样使用。","在浏览器菜单(⋮ 或 …)选择「安装应用」或「添加到主屏幕」。","已安装为应用。","仅保存在本设备。"],
es:["Favorito","Favoritos","Instalar app","Aún no hay favoritos. Toca ☆ arriba en cualquier calculadora para guardarla aquí.","Quitar","iPhone: toca Compartir (□↑) → 'Agregar a inicio'.","Abre el menú del navegador (⋮ o …) y elige 'Instalar app' o 'Agregar a la pantalla de inicio'.","Ya está instalada como app.","Solo se guarda en este dispositivo."],
fr:["Favori","Favoris","Installer l’app","Aucun favori. Touchez ☆ en haut d’un calculateur pour l’enregistrer ici.","Retirer","iPhone : Partager (□↑) → « Sur l’écran d’accueil ».","Ouvrez le menu du navigateur (⋮ ou …) puis « Installer l’application » ou « Ajouter à l’écran d’accueil ».","Déjà installée comme app.","Enregistré sur cet appareil uniquement."],
de:["Favorit","Favoriten","App installieren","Noch keine Favoriten. Tippe oben in einem Rechner auf ☆, um ihn hier zu speichern.","Entfernen","iPhone: Teilen (□↑) → „Zum Home-Bildschirm“.","Öffne das Browsermenü (⋮ oder …) und wähle „App installieren“ oder „Zum Startbildschirm hinzufügen“.","Bereits als App installiert.","Nur auf diesem Gerät gespeichert."],
pt:["Favorito","Favoritos","Instalar app","Ainda não há favoritos. Toque em ☆ no topo de uma calculadora para salvá-la aqui.","Remover","iPhone: toque em Compartilhar (□↑) → 'Adicionar à Tela de Início'.","Abra o menu do navegador (⋮ ou …) e escolha 'Instalar app' ou 'Adicionar à tela inicial'.","Já instalado como app.","Salvo só neste aparelho."],
it:["Preferito","Preferiti","Installa app","Nessun preferito. Tocca ☆ in alto in un calcolatore per salvarlo qui.","Rimuovi","iPhone: Condividi (□↑) → 'Aggiungi alla schermata Home'.","Apri il menu del browser (⋮ o …) e scegli 'Installa app' o 'Aggiungi a schermata Home'.","Già installata come app.","Salvato solo su questo dispositivo."],
nl:["Favoriet","Favorieten","App installeren","Nog geen favorieten. Tik bovenaan een rekenhulp op ☆ om hem hier te bewaren.","Verwijderen","iPhone: Deel (□↑) → 'Zet op beginscherm'.","Open het browsermenu (⋮ of …) en kies 'App installeren' of 'Toevoegen aan startscherm'.","Al geïnstalleerd als app.","Alleen op dit apparaat bewaard."],
pl:["Ulubione","Lista ulubionych","Zainstaluj","Brak ulubionych. Dotknij ☆ u góry kalkulatora, aby zapisać go tutaj.","Usuń","iPhone: Udostępnij (□↑) → „Do ekranu początk.”.","Otwórz menu przeglądarki (⋮ lub …) i wybierz „Zainstaluj aplikację” lub „Dodaj do ekranu głównego”.","Już zainstalowano jako aplikację.","Zapisane tylko na tym urządzeniu."],
id:["Favorit","Daftar favorit","Pasang aplikasi","Belum ada favorit. Ketuk ☆ di atas kalkulator untuk menyimpannya di sini.","Hapus","iPhone: ketuk Bagikan (□↑) → 'Tambah ke Layar Utama'.","Buka menu browser (⋮ atau …) lalu pilih 'Instal aplikasi' atau 'Tambahkan ke layar utama'.","Sudah terpasang sebagai aplikasi.","Hanya disimpan di perangkat ini."],
ms:["Kegemaran","Senarai kegemaran","Pasang apl","Belum ada kegemaran. Ketik ☆ di atas kalkulator untuk simpan di sini.","Buang","iPhone: ketik Kongsi (□↑) → 'Tambah ke Skrin Utama'.","Buka menu pelayar (⋮ atau …) dan pilih 'Pasang apl' atau 'Tambah ke skrin utama'.","Sudah dipasang sebagai apl.","Disimpan pada peranti ini sahaja."],
ru:["Избранное","Список избранного","Установить","Пока нет избранного. Нажмите ☆ вверху калькулятора, чтобы сохранить его здесь.","Убрать","iPhone: «Поделиться» (□↑) → «На экран Домой».","Откройте меню браузера (⋮ или …) и выберите «Установить приложение» или «Добавить на главный экран».","Уже установлено как приложение.","Сохраняется только на этом устройстве."],
tr:["Favori","Favoriler","Uygulamayı yükle","Henüz favori yok. Bir hesaplayıcının üstündeki ☆ simgesine dokunun.","Kaldır","iPhone: Paylaş (□↑) → 'Ana Ekrana Ekle'.","Tarayıcı menüsünü (⋮ veya …) açıp 'Uygulamayı yükle' veya 'Ana ekrana ekle'yi seçin.","Zaten uygulama olarak yüklü.","Yalnızca bu cihazda saklanır."],
vi:["Yêu thích","Danh sách yêu thích","Cài ứng dụng","Chưa có mục yêu thích. Chạm ☆ ở đầu trang máy tính để lưu vào đây.","Bỏ","iPhone: chạm Chia sẻ (□↑) → 'Thêm vào MH chính'.","Mở menu trình duyệt (⋮ hoặc …) và chọn 'Cài đặt ứng dụng' hoặc 'Thêm vào màn hình chính'.","Đã cài như ứng dụng.","Chỉ lưu trên thiết bị này."],
hi:["पसंदीदा","पसंदीदा सूची","ऐप इंस्टॉल","अभी कोई पसंदीदा नहीं। किसी कैलकुलेटर के ऊपर ☆ दबाएँ।","हटाएँ","iPhone: शेयर (□↑) → 'होम स्क्रीन में जोड़ें'।","ब्राउज़र मेनू (⋮ या …) खोलकर 'ऐप इंस्टॉल करें' या 'होम स्क्रीन में जोड़ें' चुनें।","पहले से ऐप के रूप में इंस्टॉल है।","केवल इस डिवाइस पर सहेजा जाता है।"],
ar:["المفضلة","قائمة المفضلة","ثبّت التطبيق","لا توجد مفضلة بعد. اضغط ☆ أعلى أي حاسبة لحفظها هنا.","إزالة","آيفون: مشاركة (□↑) ← «إضافة إلى الشاشة الرئيسية».","افتح قائمة المتصفح (⋮ أو …) واختر «تثبيت التطبيق» أو «إضافة إلى الشاشة الرئيسية».","مثبّت بالفعل كتطبيق.","يُحفظ على هذا الجهاز فقط."],
sv:["Favorit","Favoriter","Installera app","Inga favoriter än. Tryck på ☆ högst upp i en kalkylator.","Ta bort","iPhone: Dela (□↑) → 'Lägg till på hemskärmen'.","Öppna webbläsarens meny (⋮ eller …) och välj 'Installera app' eller 'Lägg till på startskärmen'.","Redan installerad som app.","Sparas bara på den här enheten."],
da:["Favorit","Favoritter","Installer app","Ingen favoritter endnu. Tryk på ☆ øverst i en beregner.","Fjern","iPhone: Del (□↑) → 'Føj til hjemmeskærm'.","Åbn browsermenuen (⋮ eller …) og vælg 'Installer app' eller 'Føj til startskærm'.","Allerede installeret som app.","Gemmes kun på denne enhed."],
no:["Favoritt","Favoritter","Installer app","Ingen favoritter ennå. Trykk på ☆ øverst i en kalkulator.","Fjern","iPhone: Del (□↑) → 'Legg til på Hjem-skjerm'.","Åpne nettlesermenyen (⋮ eller …) og velg 'Installer app' eller 'Legg til på startskjermen'.","Allerede installert som app.","Lagres bare på denne enheten."]};
T.nb=T.no;var S=T[L2]||T.en;
var SV='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M12 3.5l2.6 5.3 5.8.8-4.2 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8-4.2-4.1 5.8-.8z"/></svg>';
var LV='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M8 6h12M8 12h12M8 18h12M4 6h.01M4 12h.01M4 18h.01"/></svg>';
var AV='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>';
function get(){try{return JSON.parse(localStorage.getItem("hl-favs")||"[]")}catch(e){return[]}}
function put(a){try{localStorage.setItem("hl-favs",JSON.stringify(a.slice(0,60)))}catch(e){}}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
var path=location.pathname.replace(/index\.html$/,"");
var isHub=/^\/([a-z]{2,3}\/)?$/.test(path)||/^\/(ko|en)\/$/.test(path);
var h1=d.querySelector("h1"),title=((h1&&h1.textContent)||d.title.split("|")[0]).replace(/\s+/g," ").trim().slice(0,70);
if(!d.getElementById("hl-tb-css")){var st=d.createElement("style");st.id="hl-tb-css";st.textContent=__CSS__;(d.head||d.documentElement).appendChild(st)}
var host=d.querySelector(".brandbar .in")||d.querySelector(".brand .in");
var bar=d.createElement("div");bar.className="hl-tb";
var star=null;
if(!isHub){star=d.createElement("button");star.type="button";star.className="hl-tb-star";star.innerHTML=SV+'<span class="hl-tb-t">'+esc(S[0])+"</span>";bar.appendChild(star)}
var lst=d.createElement("button");lst.type="button";lst.className="hl-tb-list";lst.setAttribute("aria-label",S[1]);lst.innerHTML=LV+'<span class="hl-tb-t">'+esc(S[1])+'</span><span class="hl-tb-n"></span>';bar.appendChild(lst);
var app=d.createElement("button");app.type="button";app.className="hl-tb-app";app.innerHTML=AV+'<span class="hl-tb-t">'+esc(S[2])+"</span>";
var standalone=(w.matchMedia&&w.matchMedia("(display-mode: standalone)").matches)||navigator.standalone;
if(!standalone)bar.appendChild(app);
if(host){host.appendChild(bar)}else{bar.style.cssText="position:fixed;top:8px;right:8px;z-index:2147482000";d.body.appendChild(bar)}
function sync(){var a=get(),on=a.some(function(x){return x.u===path});if(star){star.setAttribute("aria-pressed",on?"true":"false");star.title=S[0]}
  var n=lst.querySelector(".hl-tb-n");n.textContent=a.length;n.style.display=a.length?"":"none"}
sync();
if(star)star.onclick=function(){var a=get(),i=-1;a.forEach(function(x,k){if(x.u===path)i=k});if(i>=0)a.splice(i,1);else a.unshift({u:path,t:title});put(a);sync();
  try{w.gtag&&gtag("event","fav_"+(i>=0?"remove":"add"))}catch(e){}};
var pane=null;
function close(){if(pane){pane.remove();pane=null}}
lst.onclick=function(e){e.stopPropagation();if(pane){close();return}var a=get();pane=d.createElement("div");pane.className="hl-fav";pane.setAttribute("role","dialog");
  pane.innerHTML="<h3>★ "+esc(S[1])+"</h3>"+(a.length?"<ul>"+a.map(function(x,k){return'<li><a href="'+esc(x.u)+'">'+esc(x.t)+'</a><button type="button" data-k="'+k+'" aria-label="'+esc(S[4])+'">×</button></li>'}).join("")+"</ul>":"<p>"+esc(S[3])+"</p>")+"<p>"+esc(S[8])+"</p>";
  d.body.appendChild(pane);pane.addEventListener("click",function(ev){ev.stopPropagation();var b=ev.target.closest("button[data-k]");if(!b)return;var a=get();a.splice(+b.getAttribute("data-k"),1);put(a);sync();close();lst.click()})};
d.addEventListener("click",close);d.addEventListener("keydown",function(e){if(e.key==="Escape")close()});
var deferred=null,tip=null;
w.addEventListener("beforeinstallprompt",function(e){deferred=e});
w.addEventListener("appinstalled",function(){app.remove()});
function say(m){if(tip)tip.remove();tip=d.createElement("div");tip.className="hl-tb-tip";tip.setAttribute("role","status");tip.textContent=m;d.body.appendChild(tip);setTimeout(function(){tip&&tip.remove();tip=null},9000)}
app.onclick=function(){try{w.gtag&&gtag("event","a2hs_topbar")}catch(e){}
  if(deferred){deferred.prompt();(deferred.userChoice||Promise.resolve({})).then(function(r){if(r&&r.outcome==="accepted")app.remove()});deferred=null;return}
  var ua=navigator.userAgent||"";if(/iPhone|iPad|iPod/.test(ua)){say(S[5]);return}
  say(S[6])};

/* 나라 선택(언어 칩 → 아래로 열리는 목록, 2026-12-18) */
var KN={ko:"한국",jp:"일본",zh:"중국",tw:"대만",in:"인도(영어)",hi:"인도(힌디어)",id:"인도네시아",ph:"필리핀",vn:"베트남",my:"말레이시아",sg:"싱가포르",au:"호주",nz:"뉴질랜드",us:"미국",ca:"캐나다",mx:"멕시코",br:"브라질",arg:"아르헨티나",co:"콜롬비아",cl:"칠레",pe:"페루",uk:"영국",ie:"아일랜드",de:"독일",at:"오스트리아",ch:"스위스",fr:"프랑스",be:"벨기에",es:"스페인",pt:"포르투갈",it:"이탈리아",nl:"네덜란드",pl:"폴란드",se:"스웨덴",no:"노르웨이",dk:"덴마크",ru:"러시아",tr:"튀르키예",ar:"사우디아라비아",ae:"아랍에미리트",eg:"이집트",ng:"나이지리아",za:"남아프리카공화국",en:"전 세계(영어)"};
var NN={ko:"한국",jp:"日本",zh:"中国",tw:"台灣",in:"India",hi:"भारत (हिन्दी)",id:"Indonesia",ph:"Philippines",vn:"Việt Nam",my:"Malaysia",sg:"Singapore",au:"Australia",nz:"New Zealand",us:"United States",ca:"Canada",mx:"México",br:"Brasil",arg:"Argentina",co:"Colombia",cl:"Chile",pe:"Perú",uk:"United Kingdom",ie:"Ireland",de:"Deutschland",at:"Österreich",ch:"Schweiz",fr:"France",be:"Belgique",es:"España",pt:"Portugal",it:"Italia",nl:"Nederland",pl:"Polska",se:"Sverige",no:"Norge",dk:"Danmark",ru:"Россия",tr:"Türkiye",ar:"السعودية",ae:"UAE",eg:"مصر",ng:"Nigeria",za:"South Africa",en:"International (English)"};
var RG=[["ko","jp","zh","tw","in","hi","id","ph","vn","my","sg","au","nz"],["us","ca","mx","br","arg","co","cl","pe"],["uk","ie","de","at","ch","fr","be","es","pt","it","nl","pl","se","no","dk","ru","tr"],["ar","ae","eg","ng","za","en"]];
var CW={ko:["나라","나라별 계산기","이 계산기 다른 언어로",["아시아·오세아니아","아메리카","유럽","중동·아프리카·전 세계"]],en:["Country","Calculators by country","This calculator in other languages",["Asia & Oceania","Americas","Europe","Middle East, Africa & Global"]],ja:["国","国別の計算ツール","この計算ツールの他の言語"],zh:["国家","按国家选择计算器","此计算器的其他语言"],es:["País","Calculadoras por país","Esta calculadora en otros idiomas"],pt:["País","Calculadoras por país","Esta calculadora em outros idiomas"],fr:["Pays","Calculateurs par pays","Ce calculateur dans d’autres langues"],de:["Land","Rechner nach Land","Dieser Rechner in anderen Sprachen"],it:["Paese","Calcolatori per paese","Questo calcolatore in altre lingue"],nl:["Land","Rekenhulpen per land","Deze rekenhulp in andere talen"],pl:["Kraj","Kalkulatory według kraju","Ten kalkulator w innych językach"],ru:["Страна","Калькуляторы по странам","Этот калькулятор на других языках"],tr:["Ülke","Ülkeye göre hesaplayıcılar","Bu hesaplayıcı diğer dillerde"],id:["Negara","Kalkulator per negara","Kalkulator ini dalam bahasa lain"],ms:["Negara","Kalkulator mengikut negara","Kalkulator ini dalam bahasa lain"],vi:["Quốc gia","Máy tính theo quốc gia","Máy tính này bằng ngôn ngữ khác"],hi:["देश","देश के अनुसार कैलकुलेटर","यह कैलकुलेटर अन्य भाषाओं में"],ar:["الدولة","الحاسبات حسب الدولة","هذه الحاسبة بلغات أخرى"],sv:["Land","Kalkylatorer per land","Den här kalkylatorn på andra språk"],da:["Land","Beregnere efter land","Denne beregner på andre sprog"],no:["Land","Kalkulatorer etter land","Denne kalkulatoren på andre språk"]};
CW.nb=CW.no;var C=CW[L2]||CW.en;if(ZT)C=["國家/地區","依國家選擇計算機","此計算機的其他語言"];
var FL={ko:"kr",jp:"jp",zh:"cn",tw:"tw","in":"in",hi:"in",id:"id",ph:"ph",vn:"vn",my:"my",sg:"sg",au:"au",nz:"nz",us:"us",ca:"ca",mx:"mx",br:"br",arg:"ar",co:"co",cl:"cl",pe:"pe",uk:"gb",ie:"ie",de:"de",at:"at",ch:"ch",fr:"fr",be:"be",es:"es",pt:"pt",it:"it",nl:"nl",pl:"pl",se:"se",no:"no",dk:"dk",ru:"ru",tr:"tr",ar:"sa",ae:"ae",eg:"eg",ng:"ng",za:"za"};
function flag(c){return FL[c]?'<img class="hl-flag" src="/assets/flags/'+FL[c]+'.svg" width="20" height="15" alt="" loading="lazy" decoding="async">':'<span class="hl-flag hl-flag-g">🌐</span>'}
var GV='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.8 2.6 15.2 0 18M12 3c-2.6 2.8-2.6 15.2 0 18"/></svg>';
var nav=d.querySelector(".brandbar .in .langs");
var seg=(path.split("/")[1]||"").toLowerCase(),cur=KN[seg]?seg:(L2==="ko"?"ko":"");
var NM=L2==="ko"?KN:NN;
var cty=d.createElement("button");cty.type="button";cty.className="hl-tb-cty";cty.setAttribute("aria-label",C[1]);cty.setAttribute("aria-haspopup","dialog");
cty.innerHTML=(cur&&FL[cur]?flag(cur):GV)+'<span class="hl-tb-t">'+esc(cur?NM[cur]:C[0])+'</span><svg class="hl-tb-dn" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M6 9l6 6 6-6"/></svg>';
bar.insertBefore(cty,bar.firstChild);
if(nav)nav.classList.add("hl-langs-moved");
var cp=null;function cclose(){if(cp){cp.remove();cp=null;cty.setAttribute("aria-expanded","false")}}
cty.onclick=function(e){e.stopPropagation();close();if(cp){cclose();return}
  var h="";
  if(nav){var ls2=nav.querySelectorAll("a[href]");if(ls2.length>1){h+="<h3>"+esc(C[2])+'</h3><div class="hl-cty-g">';
    for(var i=0;i<ls2.length;i++){var a=ls2[i];h+='<a href="'+esc(a.getAttribute("href"))+'"'+(a.getAttribute("aria-current")?' class="on"':"")+'>'+esc(a.textContent.trim())+"</a>"}h+="</div>"}}
  h+="<h3>"+esc(C[1])+"</h3>";
  RG.forEach(function(g,k){if(C[3])h+='<p class="hl-cty-r">'+esc(C[3][k])+"</p>";h+='<div class="hl-cty-g">';
    g.forEach(function(c){h+='<a href="/'+c+'/"'+(c===cur?' class="on" aria-current="true"':"")+' translate="no">'+flag(c)+esc(NM[c])+"</a>"});h+="</div>"});
  cp=d.createElement("div");cp.className="hl-fav hl-cty";cp.setAttribute("role","dialog");cp.setAttribute("aria-label",C[1]);cp.innerHTML=h;
  d.body.appendChild(cp);cty.setAttribute("aria-expanded","true");cp.addEventListener("click",function(ev){ev.stopPropagation()});
  try{w.gtag&&gtag("event","country_menu")}catch(x){}};
d.addEventListener("click",cclose);d.addEventListener("keydown",function(e){if(e.key==="Escape")cclose()});
var _lo=lst.onclick;lst.onclick=function(e){cclose();_lo.call(this,e)};

/* 페이지 안 '앱으로 설치' 칸: 아이폰·아이패드 / 안드로이드 / PC·맥 (2026-12-18) */
var IW={ko:["앱으로 설치하고 바로 열기","홈 화면이나 바탕화면에 아이콘을 두면 다음부터 한 번에 열려요. 무료이고 따로 내려받는 파일은 없어요.","아이폰·아이패드","안드로이드","PC·맥북",
  [["사파리로 이 페이지를 열어요","크롬 등 다른 앱이면 주소를 복사해 사파리에서 열어 주세요."],["아래쪽 공유 버튼(□↑)을 눌러요","아이패드는 주소창 오른쪽 위에 있어요."],["'홈 화면에 추가'를 눌러요","목록을 위로 밀면 보여요."],["오른쪽 위 '추가'를 누르면 끝","홈 화면에 홍라이프 아이콘이 생겨요."]],
  [["크롬으로 이 페이지를 열어요",""],["오른쪽 위 ⋮ 메뉴를 눌러요",""],["'앱 설치' 또는 '홈 화면에 추가'를 눌러요","삼성 인터넷은 아래쪽 ≡ 메뉴 → '현재 페이지 추가' → '홈 화면'이에요."],["'설치'를 누르면 끝","앱 목록과 홈 화면에 아이콘이 생겨요."]],
  [["크롬이나 엣지로 이 페이지를 열어요","맥은 크롬·엣지 또는 사파리(맥OS 소노마 이상)를 쓰면 돼요."],["주소창 오른쪽 설치 아이콘(⊕ 모양 화면)을 눌러요","안 보이면 ⋮ 메뉴 → '전송, 저장, 공유' → '페이지를 앱으로 설치'예요."],["'설치'를 누르면 끝","시작 메뉴·바탕화면(윈도우)이나 Dock·런치패드(맥)에 생겨요."],["맥 사파리라면: 메뉴 막대 '파일' → 'Dock에 추가'","Dock에 아이콘이 생겨요."]],
  "지금 바로 설치","이미 앱으로 쓰고 있어요."],
 en:["Install as an app","Put an icon on your home screen or desktop and open this in one tap next time. It's free, and there's nothing to download.","iPhone & iPad","Android","PC & Mac",
  [["Open this page in Safari","In Chrome or another app, copy the link and open it in Safari."],["Tap Share (□↑) at the bottom","On iPad it's at the top right, next to the address bar."],["Tap 'Add to Home Screen'","Scroll the list up if you don't see it."],["Tap 'Add' at the top right","The Hong Life icon appears on your home screen."]],
  [["Open this page in Chrome",""],["Tap the ⋮ menu at the top right",""],["Tap 'Install app' or 'Add to Home screen'","Samsung Internet: ≡ menu at the bottom → 'Add page to' → 'Home screen'."],["Tap 'Install'","The icon appears in your app list and home screen."]],
  [["Open this page in Chrome or Edge","On a Mac you can also use Safari (macOS Sonoma or later)."],["Click the install icon at the right of the address bar","No icon? ⋮ menu → 'Cast, save and share' → 'Install page as app'."],["Click 'Install'","It shows up in the Start menu (Windows) or Dock and Launchpad (Mac)."],["Using Safari on a Mac? Menu bar 'File' → 'Add to Dock'","The icon appears in your Dock."]],
  "Install now","You're already using the app."]};
var I=IW[L2]||(function(){var e=IW.en.slice();e[0]=S[2];e[5]=[[S[5],""]];e[6]=[[S[6],""]];e[7]=[[S[6],""]];e[1]="";e[8]=S[2];e[9]=S[7];return e})();
var main=d.querySelector("main.wrap")||d.querySelector("main")||d.querySelector(".wrap");
if(main&&!isHub&&!standalone&&!d.querySelector(".hl-inst")&&path.indexOf("/download/")<0){
  var ua2=navigator.userAgent||"",dev=/iPhone|iPad|iPod/.test(ua2)||(/Macintosh/.test(ua2)&&navigator.maxTouchPoints>1)?0:(/Android/.test(ua2)?1:2);
  var IC=['<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/></svg>',
   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="3" width="12" height="18" rx="2"/><path d="M6 6.5h12M6 17.5h12"/></svg>',
   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M8 20h8M12 16v4"/></svg>'];
  var box=d.createElement("section");box.className="card hl-inst";
  var hb='<h2>'+esc(I[0])+'</h2>'+(I[1]?'<p class="hl-inst-d">'+esc(I[1])+'</p>':'')+'<div class="hl-inst-b" role="tablist">';
  for(var j=0;j<3;j++)hb+='<button type="button" role="tab" data-i="'+j+'" aria-selected="'+(j===dev)+'">'+IC[j]+'<span>'+esc(I[2+j])+'</span></button>';
  hb+='</div><div class="hl-inst-p" role="tabpanel"></div>';box.innerHTML=hb;
  var pn=box.querySelector(".hl-inst-p");
  function show(k){var st=I[5+k],o='<ol>';st.forEach(function(s){o+='<li><b>'+esc(s[0])+'</b>'+(s[1]?'<span>'+esc(s[1])+'</span>':'')+'</li>'});o+='</ol>';
    if(k>0)o+='<button type="button" class="hl-inst-go">'+AV+esc(I[8])+'</button>';pn.innerHTML=o;
    var bs=box.querySelectorAll(".hl-inst-b button");for(var q=0;q<bs.length;q++)bs[q].setAttribute("aria-selected",String(q===k));
    var go=pn.querySelector(".hl-inst-go");if(go)go.onclick=function(){app.onclick()}}
  box.querySelector(".hl-inst-b").addEventListener("click",function(e){var b=e.target.closest("button[data-i]");if(!b)return;show(+b.getAttribute("data-i"));try{w.gtag&&gtag("event","install_tab_"+b.getAttribute("data-i"))}catch(x){}});
  show(dev);
  var ft=main.querySelector(":scope>footer");if(ft)main.insertBefore(box,ft);else main.appendChild(box);
}

/* 무료 설치 프로그램 안내 (2026-12-18): 한국어 → /ko/download/, 그 밖의 모든 언어 → 영어 공용 /en/download/ */
var DLU=L2==="ko"?"/ko/download/":"/en/download/";
var DLW=L2==="ko"?["윈도우·맥에 설치하는 무료 프로그램도 있어요: 화면 녹화·동영상 편집·녹음기·달력","무료 프로그램 받기","화면 녹화·동영상 편집·녹음기·달력 · 광고·회원가입 없음"]:["Prefer a real program? Free Windows & Mac apps: Screen Recorder, Video Editor, Voice Recorder, Calendar","Free programs to download","Screen Recorder, Video Editor, Voice Recorder, Calendar · No ads, no sign-up"];
if(path.indexOf("/download/")<0){
  var ip=d.querySelector(".hl-inst .hl-inst-b");
  if(ip){var dl1=d.createElement("p");dl1.className="hl-inst-dl";dl1.innerHTML='<a href="'+DLU+'">'+esc(DLW[0])+' →</a>';ip.parentNode.appendChild(dl1)}
  if(main&&isHub&&!d.querySelector(".hl-dlc")){var dc=d.createElement("section");dc.className="card hl-dlc";
    dc.innerHTML='<a href="'+DLU+'"><span class="hl-dlc-i" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12M7 10l5 5 5-5M4 19h16"/></svg></span><span><b>'+esc(DLW[1])+'</b><small>'+esc(DLW[2])+'</small></span></a>';
    var ft2=main.querySelector(":scope>footer");if(ft2)main.insertBefore(dc,ft2);else main.appendChild(dc)}
}

/* 어두운 배경(풀밭·남색 상자) 위 어두운 글자 → 흰색으로 (모든 페이지) */
function lum(c){var m=c&&c.match(/[\d.]+/g);if(!m)return 1;var a=m.length>3?+m[3]:1;if(a<.5)return -1;return(.2126*m[0]+.7152*m[1]+.0722*m[2])/255}
function bgOf(e){while(e&&e.nodeType===1){var cs=getComputedStyle(e),l=lum(cs.backgroundColor);if(l>=0)return l;if(cs.backgroundImage&&cs.backgroundImage!=="none"&&e!==d.documentElement){var g=cs.backgroundImage.match(/rgba?\([^)]*\)/);if(/gradient/.test(cs.backgroundImage)&&g){var l3=lum(g[0]);if(l3>=0)return l3}return .3}e=e.parentElement}return 1}
function fix(){var all=d.body?d.body.getElementsByTagName("*"):[],i,e,own,n;for(i=0;i<all.length;i++){e=all[i];if(/^(INPUT|SELECT|TEXTAREA|OPTION|SVG|PATH|SCRIPT|STYLE|IMG|CANVAS)$/i.test(e.tagName))continue;
  own=!1;for(n=e.firstChild;n;n=n.nextSibling)if(n.nodeType===3&&n.nodeValue.trim()){own=!0;break}if(!own)continue;
  var c=getComputedStyle(e).color;if(lum(c)>.55)continue;if(bgOf(e)<.36){e.style.setProperty("color","#fff","important");if(e.tagName==="A")e.style.setProperty("text-decoration","underline")}}}
if(d.readyState==="complete")fix();else w.addEventListener("load",fix);setTimeout(fix,2500);

/* 좌우 폭 맞추기: 본문 밖에 붙은 상자(머리 그림·공유·최근 사용·바닥글)를 본문 카드와 같은 좌우 선에 맞춤 */
function align(){try{var m=d.querySelector("main.wrap,main,.wrap");if(!m)return;var k=m.children,ref=null,i;
  for(i=0;i<k.length;i++){var r0=k[i].getBoundingClientRect(),cs0=getComputedStyle(k[i]);if(r0.width>120&&r0.height>40&&cs0.position!=="fixed"&&cs0.position!=="absolute"){ref=r0;break}}
  if(!ref)return;var W=d.documentElement.clientWidth,L=Math.round(ref.left),R=Math.round(W-ref.right);if(L<0||R<0||L+R>W*.5)return;
  var t=d.querySelectorAll("body>header.hero,body>.hl-share,body>.hl-rel,body>footer,body>.hl-recent");
  for(i=0;i<t.length;i++){var e=t[i];e.style.setProperty("box-sizing","border-box","important");e.style.setProperty("width","auto","important");e.style.setProperty("max-width","none","important");
    e.style.setProperty("margin-left",L+"px","important");e.style.setProperty("margin-right",R+"px","important")}}catch(x){}}
if(d.readyState==="complete")align();else w.addEventListener("load",align);setTimeout(align,1200);setTimeout(align,3200);
var at;w.addEventListener("resize",function(){clearTimeout(at);at=setTimeout(align,150)});
})();
'''


def main():
    import json
    n = 0
    AF = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ux', 'hl-appfold.js'), encoding='utf-8').read()  # 앱으로 열면 긴 설명 접기
    for rel in ('assets/app.js', 'ko/assets/app.js'):
        p = os.path.join(root, rel)
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read()
        if 'hl-topbar v1' in s:
            continue
        open(p, 'a', encoding='utf-8').write('\n' + JS.replace('__CSS__', json.dumps(CSS)) + '\n' + AF)
        n += 1
    p = os.path.join(root, 'assets', 'hl-unify.css')
    if os.path.exists(p):
        s = open(p, encoding='utf-8').read()
        if MARK not in s:
            open(p, 'a', encoding='utf-8').write('\n' + CSS)
            n += 1
    print('topbar patched files:', n)


if __name__ == '__main__':
    main()
