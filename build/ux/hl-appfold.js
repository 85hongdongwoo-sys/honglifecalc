/* 앱으로 받아서 열면(standalone) 긴 설명은 접어 두고, 단추를 누르면 펼친다. 웹·검색에는 영향 없음 (2026-12-26 사용자 요청) */
(function(w,d){
  var app=(w.matchMedia&&w.matchMedia("(display-mode: standalone)").matches)||w.navigator.standalone;
  if(!app)return;
  function run(){
    if(d.querySelector(".hl-af"))return;
    var Q="#hl-explain,article.help,.hl-guide";
    /* 이미 앱으로 열었으니 앱 받는 방법은 숨긴다 */
    [].forEach.call(d.querySelectorAll(".rd-inst"),function(e){e.style.display="none"});
    /* 도구 = section.app, 없으면(옛 틀) 설명·머리글 밖의 첫 입력칸. 도구가 없는 읽는 쪽은 접지 않는다 */
    var tool=d.querySelector("section.app")||[].filter.call(d.querySelectorAll("main input,main select,main textarea,.wrap input,.wrap select,.wrap textarea"),function(e){return e.type!=="hidden"&&e.type!=="search"&&!e.closest(Q+",header,nav,footer,aside,[role=search]")})[0];
    if(!tool)return;
    var L=[].filter.call(d.querySelectorAll(Q),function(e){return !e.contains(tool)&&!tool.contains(e)});
    L=L.filter(function(e){return !L.some(function(x){return x!==e&&x.contains(e)})});
    if(!L.length)return;
    var T={ko:["설명 펼치기","설명 접기"],en:["Show explanation","Hide explanation"],ja:["説明を開く","説明を閉じる"],"zh-tw":["展開說明","收起說明"],zh:["展开说明","收起说明"],hi:["जानकारी खोलें","जानकारी बंद करें"],es:["Ver explicación","Ocultar explicación"],pt:["Ver explicação","Ocultar explicação"],fr:["Voir les explications","Masquer les explications"],de:["Erklärung anzeigen","Erklärung ausblenden"],it:["Mostra spiegazione","Nascondi spiegazione"],nl:["Uitleg tonen","Uitleg verbergen"],pl:["Pokaż wyjaśnienie","Ukryj wyjaśnienie"],ru:["Показать пояснение","Скрыть пояснение"],tr:["Açıklamayı göster","Açıklamayı gizle"],sv:["Visa förklaring","Dölj förklaring"],da:["Vis forklaring","Skjul forklaring"],no:["Vis forklaring","Skjul forklaring"],nb:["Vis forklaring","Skjul forklaring"],ms:["Tunjuk penerangan","Sembunyi penerangan"],id:["Tampilkan penjelasan","Sembunyikan penjelasan"],vi:["Xem giải thích","Ẩn giải thích"],ar:["عرض الشرح","إخفاء الشرح"]};
    var g=(d.documentElement.lang||"en").toLowerCase(),t=T[g]||T[g==="zh-hk"||g==="zh-hant"?"zh-tw":g.split("-")[0]]||T.en;
    var st=d.createElement("style");
    st.textContent="html.hl-afx .hl-afh{display:none!important}.hl-af{display:flex;align-items:center;justify-content:center;gap:8px;box-sizing:border-box;width:100%;margin:16px 0;padding:14px 16px;border:1px solid #d5d3ee;border-radius:14px;background:#f4f3fc;color:#3f3a8a;font-family:inherit;font-size:16px;font-weight:500;line-height:1.4;cursor:pointer}.hl-af i{width:8px;height:8px;border:solid currentColor;border-width:0 2px 2px 0;transform:rotate(45deg);margin-top:-4px}.hl-af[aria-expanded=true] i{transform:rotate(225deg);margin-top:4px}";
    d.head.appendChild(st);
    L.forEach(function(e){e.classList.add("hl-afh")});
    var b=d.createElement("button"),s=d.createElement("span"),i=d.createElement("i");
    b.type="button";b.className="hl-af";b.appendChild(s);b.appendChild(i);
    function set(o){d.documentElement.classList.toggle("hl-afx",!o);b.setAttribute("aria-expanded",String(o));s.textContent=t[o?1:0]}
    b.onclick=function(){set(b.getAttribute("aria-expanded")!=="true")};
    L[0].parentNode.insertBefore(b,L[0]);
    function hash(){var h;try{h=location.hash&&d.getElementById(decodeURIComponent(location.hash.slice(1)))}catch(x){}
      if(h&&L.some(function(e){return e.contains(h)})){set(true);h.scrollIntoView()}}
    set(false);hash();w.addEventListener("hashchange",hash);
  }
  if(d.readyState==="complete")run();else w.addEventListener("load",run);
})(window,document);
