# 스웨덴(/se/) 새 디자인 적용 보고 (2026-12-24)

올리지 않았음(푸시·커밋 안 함). 확인용 빌드 `/home/claude/_site_se` 하나 = 배포 설정(`.github/workflows/pages.yml`)에서 만든 101단계(`/tmp/se_work/gen.py` → `wf.sh`, 데이터 가지는 받지 않고 저장소에 있는 `origin/data-*` 그대로, 유사도 자료는 `rv11/sim.json` 복사본)를 보통 복사로 처음부터 돌린 것. 빌드·정답 대조는 `flock /tmp/rd_build.lock` 안에서만 돌림. 세 번 빌드(고친 것 반영) — 세 번 모두 101단계 끝 코드 0. 검사를 마친 뒤 빌드 폴더는 지웠음. 빌드가 다시 쓰는 `build/new_pages.json` 은 원래대로 되돌림(바뀐 것 없음). `_site`·`_site_final11`·`_site_g2` 는 건드리지 않음.

## 1. 만든 것

### 나라 데이터 `build/redesign/data/se.json`
- 만드는 스크립트: `build/redesign/data/_make_se.py` (고칠 때 이 파일을 고쳐 다시 돌림). 한글, 덴마크·노르웨이 글자(æ·ø), 덴마크·노르웨이 낱말(værktøj, verktøy, Lagre, Gem, Kopiér, Søg, løn, ikke, også, og, af, eksamen, beregner, kalkulator …), 포르투갈어·터키어 낱말이 남으면 멈추는 검사 포함. 우리 글(화면 글자·분야)에 'kalkylator'(계산기) 낱말이 들어가면 멈춤.
- 화면 글자 전부 스웨덴어(`du` 말투 — 기존 스웨덴 쪽과 같음): 머리글·분야 줄·사이드바·카드·3단계·앱 설치(iPhone "Lägg till på hemskärmen", 안드로이드 "Installera app")·저장·공유·공지·질문·시험 첫 화면·회차·풀기 창·글쓰기 창.
- 주소도 스웨덴어: 분야 `/se/kategori/<이름>.html`, 시험 `/se/prov/`, 풀기 창 `/se/prov/svarsblad.html`(답안지), 글쓰기 창 `skrivuppgift.html`, 공지 `/se/uppdateringar.html`, 질문 `/se/fragor.html`.
- 분야 제목은 "Arbete och lön: verktyg 2026 | Hong Life" 꼴 — 계산기 낱말 없이.
- 숫자: 천 단위 띄어쓰기(줄바꿈 없는 띄어쓰기, 38 000), 소수점 쉼표, 금액 "kr". 날짜는 스웨덴식 `2026-12-24`(연-월-일) — 새 데이터 키 `date_iso`(아래 2장). 시간 "3 tim 40 min".
- 나라 전용 분야 9개(머리글 분야 줄): 일·급여(Arbete och lön), 세금·부담금(Skatt och avgifter: 부가세 25·12·6 %, 집수리·가사 공제 rot/rut, 등기 lagfart·저당 증서 pantbrev), 수당·연금(Bidrag och pension: 육아수당 föräldrapenning, 아동수당 barnbidrag, 공공 수당 모음, 연금), 주거·월세(Bostad och hyra), 저축·이자(Sparande och ränta), 대출·가계(Lån och budget), 자동차·연료(Bil och bränsle: 자동차세 fordonsskatt 포함), 생활 도구(Vardagsverktyg: 공휴일 röda dagar, 환율, 오로라 예보 포함), 시험·입학(Prov och antagning). 자영업 스웨덴어 계산기가 없어 그 분야는 만들지 않음.
- 공용 9개(사이드바 12칸): 주식·투자, 건강·테스트, 임신·아기, 수학, 물리·화학, 기술, 단위 바꾸기, 게임, 인공지능·사업. 게임·인공지능은 스웨덴어 계산기가 없어 영어 모음 안내(검색 제외, 지어낸 계산기 없음).
- 분야 넣기: 폴더 규칙 13줄 + 개별 지정 95개. 엔진이 스웨덴 폴더만 읽음 — 새 디자인 스웨덴 쪽 293개의 사이트 안 링크 29,864개 중 깨진 것 0, 다른 나라 계산기 없음.
- `/se/` 안의 영어 쪽 16개(`lang="en-SE"`·`en`: salary-after-tax-calculator, vat-calculator, stamp-duty-calculator, rot-rut-deduction-calculator 등, `/se/benefits/`)는 새 디자인에서 빼서(`exclude`) 원래 모습 그대로.
- 본문이 스웨덴어인데 원래 언어 표시가 `en-SE` 인 3쪽(`valutaomvandlare.html` 환율, `norrsken-prognos.html` 오로라, `helgdagar-2027.html` 공휴일): 덴마크 전기 요금 쪽과 같은 방법(`lang_fix` → `sv`, `page_sub`)으로 새 디자인에 넣고 남은 영어 틀 글자("Next, work out", "All calculators →", "You may also like", 영어 꼬리말 전체)를 다른 스웨덴 쪽과 같은 스웨덴어 꼬리말로 바꿈. 남은 영어 0.
- 스웨덴어 쪽 6곳의 '함께 볼 것' 목록·'함께 계산' 줄이 영어 쌍둥이 쪽(ROT and RUT deduction, Sweden salary after tax, Sweden stamp duty)으로 가던 것 → 같은 주제의 스웨덴어 쪽(Rot- och rutavdrag 2026, Lön efter skatt 2026, Lagfart och pantbrev 2026)으로 바꿈, 이미 목록에 그 스웨덴어 쪽이 있으면 뺌(`page_sub`). 결과: 새 디자인 스웨덴 쪽에서 영어 쪽으로 가는 눈에 보이는 링크 0.
- 목록 이름: "Hyra eller köpa-kalkylator" → "Hyra eller köpa bostad" 등 3개 짧은 이름(`label_names`), 꾸밈 태그 낱말 붙임(`label_inline_fix`: "<b>Norrsken</b>sprognos" → "Norrskensprognos").
- 공유 단추 순서: 왓츠앱 → 페이스북 → 메신저 → X → 링크 복사(요청대로, 이름 "Kopiera länk").
- 안내 문구: 세무·법률·투자 안내(급여·세금·수당·주거·저축·대출·주식 분야), 의료 안내(건강·임신 — "läkare, barnmorska").
- 시즌 4개(지금 12~2월 = 크리스마스·새해 새 금액·공휴일), 주제 탭 6개, 다음 단계 묶음 7개.
- 사이드바 바로가기: 공식 기관 첫 화면 주소만 — 국세청(skatteverket.se), 사회보험청(forsakringskassan.se), 연금청(pensionsmyndigheten.se), 중앙은행(riksbank.se), 통계청(scb.se), 대학 입학 안내(studera.nu)·대학위원회(uhr.se), 그리고 분야에 맞는 공식 기관 첫 화면(금융감독원 fi.se, 소비자청 konsumentverket.se, 측량청 lantmateriet.se, 교통청 transportstyrelsen.se, 보건 안내 1177.se, 공중보건청 folkhalsomyndigheten.se, 에너지 감독청 ei.se, 의회 riksdagen.se, 창업 안내 verksamt.se). 이 환경에서 직접 열어 보지는 못함(첫 화면 주소라 바뀔 일은 적음) → 검토 때 한 번 눌러 확인 필요.
- 방문자 수·뉴스·다가오는 시험 날짜: 공식 자료가 없어 숨김(대학위원회 일정표 쪽에 다음 시험 날짜가 없었음).

### 시험 분야 — 대학 입학 적성시험 högskoleprovet (HP)
- 공개 목록(`build/exams/ready.json`)에 이미 `se: hogskoleprovet: link` 가 있었고(이번에 바꾸지 않음), 시험 파일 `build/exams/se/hogskoleprovet.json` 에 정답 대조된 회차는 2020년 가을(2020-10-25) 하나.
- 이번에 공식 정답표(facit-hp-2020-10-25.pdf, studera.nu)를 다시 열어 4개 provpass(2 언어·3 수리·4 언어·5 수리, 각 40문항 = 160문항)를 한 문항씩 대조 → 모두 일치. 1번 provpass 는 시험용(utprövningspass)이라 채점에 안 들어감(정답표에 적힘). `key_checked` 를 2026-12-24 로, provpass 마다 55분(공식 안내) → `duration_min: 220`.
- 다른 회차(2017~2026): 공식 목록 쪽(studera.nu "Provfrågor och facit" 회차별 쪽)에서 2024 가을·봄 정답표 파일 이름(hogskoleprovet-facit-24b.pdf, -24a.pdf)과 시험용 provpass 번호(2024 가을 2번, 봄 3번)까지는 확인했으나, 이 환경에서 그 파일을 열 수 없어(허용 주소 밖) 정답 대조를 못 함 → 모두 '준비 중'(under arbete) 그대로. 시험 파일의 `todo_local`·`note_local` 에 적어 둠. 공식이 아닌 사이트의 정답표는 쓰지 않음.
- 이용 조건: 대학위원회 쪽에 다시 올려도 된다는 문구가 없고, 영어 지문(ELF)은 시험 뒤 1주만 보여 줄 권리가 있다고 적혀 있음 → 우리 서버에 시험지를 올리지 않고 공식 주소 연결 + 채점만(`link`).
- 점수 환산(normering, 0,0~2,0): 공식 환산표를 데이터에 넣지 않았으므로 환산 점수는 계산하지 않음. 화면에는 "대학위원회가 시험마다 환산한다"는 설명과 맞은 수·틀린 수·빈칸만.
- 줄임말: 시험 이름이 화면 어디서나 "Högskoleprovet (HP)"(`exam.abbr` + `abbr_fmt` "{name} ({ab})"). 시험 첫 화면 h1 "Prov och antagning: högskoleprovet (HP) och betyg", 시험별 목록 제목 "Högskoleprovet (HP): tidigare prov med facit 2020", 회차 제목 "Högskoleprovet (HP) Höstprovet 2020: facit och rättning"(56자, 65자 이하).
- 회차 쪽 주소: `/se/prov/hogskoleprovet/2020-hostprovet.html`(회차 이름의 "Vårprovet·Höstprovet·Extra vårprov" 를 '부'로 → 한 해 두세 번 치는 시험이 회차마다 따로 쪽이 됨, `part_from_label`·`part_rx`·`part_first`).
- 시험 첫 화면: 연도 줄 2017~2026(2020만 진하게), 대학 줄 "Högskoleprovet (HP)", 바로가기 줄에 성적 계산기 3개(Betygsräknare, Poäng på tentan, Provresultat i procent).
- **정답 끝까지 대조**: `python3 build/exams/check_solve.py /home/claude/_site_se se` → **끝 코드 0**, "자료 2개, 회차 4개, 문항 203개, 풀기 시험 63번(시간 끝 3·외국어 바꾸기 2), 글쓰기 0번 — 모두 일치"(2020 가을 160문항 + 스웨덴 풀기 창 합성 문항). 세 번째(마지막) 빌드에서도 같음. 첫 빌드 때 시험 파일에 넣은 설명 칸(`key_note`)을 검사 프로그램이 '모르는 칸'으로 잡아 끝 코드 1 → 그 칸을 `todo_local` 로 옮기고 다시 돌려 0.

### 카드 그림
- `build/cards/scenes_se.py` 새로 만듦(같은 생성기·규칙: 글자·숫자·얼굴 없음, 남보라·보라, 갈색·초록 없음, 장면마다 다름). 스웨덴 소재: 달라 목마(dalahäst, 남보라·하늘색·주황 무늬), 흰 모서리의 빨간 작은 집(stuga), 작은 왕관이 새겨진 크로나 동전, 가재(kräfta), 하지 기둥(majstång — 잎 없이 보라·분홍 꽃고리), 루치아 촛불 관, 군도 바위섬(skärgård), 세 왕관 방패, 오로라(하늘색·보라·분홍).
- 51장(계산기 50 + 시험 `exam:se/hogskoleprovet` 1). 모두 5~13KB 웹피.
- 모음 사진(`/home/claude/redesign_shots/cards_sheet_se.png`)을 직접 보고 고친 것: 막대그래프가 비어 나오던 2장(그래프 종류 이름 오류), 아래가 잘리던 돼지 저금통 2장·여행 가방·연료 소비 자동차, 겹치던 할부 장면(사슬·달력), 루치아 관 빛이 너무 커 둥근 지붕처럼 보이던 것.
- `card_images.json` 은 쓰기 직전에 다시 읽어 스웨덴 키 51개만 더함(`/tmp/se_work/render_se.py --write`). 파일 `overlay/assets/cards/se-*.webp`, 원본 `build/cards/src/se-*.svg`.
- 그림 설명 글: `build/redesign/card_alt.json` 에 스웨덴어 51개만 추가(쓰기 직전에 다시 읽음, `/tmp/se_work/alt_se.py`). 그림과 다른 표현 1곳 고침("spargris-burk" → 실제 그림인 "sparburk").

### 별점 칸·최근 쓴 계산기 띠
- `build/ux/hl-rate.js`: 스웨덴어 쪽(`/se/` 이면서 언어 `sv`, + 위 3쪽)에서 "Var verktyget till hjälp?", 별 이름 "1 stjärna / 2 stjärnor", 평균은 쉼표 소수점 "Snitt 4,5 · 12 betyg". 영어 쪽·다른 나라는 그대로(사이트 주소로 띄워 확인: 스웨덴어 쪽 스웨덴어, `/se/` 영어 쪽 영어, 덴마크 덴마크어).
- `overlay/assets/app.js` 글 목록(`RT`)에 `sv` 한 줄: 최근 쓴 계산기 띠 "Senast använda", 입력값 불러오기 알림 "Dina senaste siffror har hämtats igen" / "Rensa"(확인함).
- 같은 시간에 스위스 담당도 `app.js` 를 고침 — 내 줄만 끼워 넣었고 두 줄 모두 남아 있음, 문법 검사 통과.

## 2. 공용 엔진에서 고친 것 (더하기만, 다른 나라 결과 바뀜 0)
- `build/redesign/rdlib.py` `fmt_d()` 와 `build/pages/gen_exams.py` `fmt_date()`: 데이터 키 `date_iso: true` 이면 날짜를 `2026-12-24` 그대로(각 2줄). 키가 없는 나라는 그대로.
- `build/pages/gen_exams.py` 회차 블록 제목: 데이터 키 `exam.cad_trim: true` 이고 묶음 이름이 없을 때 "Höstprovet 2020 : facit" 의 콜론 앞 빈칸을 뺌(1줄). 키가 없는 나라(미국 등)는 바이트까지 그대로.
- 화면 파일 버전(`ASSET_V`)은 바꾸지 않음(공용 화면 파일 rd.js·rd.css 를 고치지 않았으므로).

## 3. 확인 (마지막 빌드)
- 새 디자인 단계 기록: "redesign se: pages decorated 268, categories 17, exam rounds 1, new urls 20".
- 다른 나라: `_site_final11` 과 비교해 br·jp·dk·no·de·fr·ru·my·tr·in·pl·uk·en·ko 폴더 바뀐 파일은 지진 지도 4쪽(실시간 자료 시각)뿐, 루트 첫 화면 같음. 공용 파일은 `assets/app.js`(스웨덴·스위스 줄), `assets/hl-rate.js`, 카드 그림 추가(au·ch·se), 검색 목록 `assets/search/{au,ch,se}.json` 만 바뀜(au·ch 는 다른 담당 작업).
- 검색 노출: 기존 스웨덴 쪽 635개 — 제목·설명·대표 주소·다른 언어 연결·검색 제외 표시·공유 미리보기·구조화 데이터·h1 바뀐 것 0(첫 화면 h1 꾸밈 태그 `<b>`→`<em>` 하나만, 글자 같음 — 다른 나라와 같은 엔진 동작). 새 쪽 구조화 데이터 문법 오류 0, div 수 일치. 언어 표시는 3쪽만 `en-SE`→`sv`.
- 새 쪽 20개(분야 18 + 시험 목록·회차 + 공지·질문 등)는 유사도 측정 전이라 모두 보류(검색 제외 + `hl-sim-hold`) — 정해진 규칙대로. 그래서 사이트맵의 스웨덴 주소 수는 12 → 12(빠진 것 0). 다음 유사도 측정 뒤 열림.
- 휴대폰 390 · 컴퓨터 1280, 21쪽(첫 화면, 분야 5개(빈 분야 '게임' 포함), 계산기 9개(실수령·부가세·육아수당·등기·오로라·체질량·환율·출산 예정일·공휴일), 시험 첫 화면, 시험 목록, 회차, 풀기 창, 글쓰기 창, 공지, 질문): 화면보다 넓은 요소 0, 가로 스크롤 0, 페이지 오류 0, 쪽마다 h1 하나(풀기·글쓰기 창은 다른 나라처럼 h1 없음·검색 제외). 사진 `/home/claude/redesign_shots/se/`(이름-m.png 390, 이름-pc.png 1280, 모음 `sheet_m.png`·`sheet_pc.png`·`final_m4.png`) 직접 봄. 잘린 글 없음.
- 언어: 새 디자인 스웨덴 쪽 293개(속성 글 — 검색 칸 안내·그림 설명·단추 이름 — 포함)에서 원본에 없던 한글 0, 포르투갈어 0, 덴마크·노르웨이어 낱말·글자 0, 영어 화면 낱말 0(걸린 것은 여행 계산기 설명의 도시 이름 "New York" 하나). 공유 단추 "WhatsApp | Facebook | Messenger | X | Kopiera länk".
- 계산: 실수령·부가세·육아수당·등기·아동수당·대출·복리·체질량·자동차세·세전 역산·rot/rut·환율 12개 — 같은 값을 넣으면 원본 결과 숫자가 새 쪽에 하나도 빠짐없이 그대로 나옴.
- 고친 뒤 다시 본 것: 회차 제목 "Höstprovet 2020: facit och rättning"(빈칸 없음), 시험 띠 "Provtillfällen: 1 · officiellt facit · resultat direkt"(처음엔 "1 provpass" 로 나와 실제 4개 provpass 와 어긋나 고침), 영어 꼬리말·영어 쌍둥이 링크 0.

## 4. 남은 것
- 배포 때 같이 올릴 것: `build/redesign/data/se.json`, `build/redesign/data/_make_se.py`, `build/cards/scenes_se.py`, `build/cards/src/se-*.svg`(51), `overlay/assets/cards/se-*.webp`(51, **꼭 필요**), 바뀐 `build/redesign/card_images.json`·`card_alt.json`, `build/redesign/rdlib.py`, `build/pages/gen_exams.py`, `build/exams/se/hogskoleprovet.json`, `build/ux/hl-rate.js`, `overlay/assets/app.js`, 이 보고서.
- 시험 회차 늘리기: studera.nu 회차별 쪽의 공식 정답표(facit) 파일을 열 수 있는 환경에서 provpass 마다 대조해 `key`·`sections`(시험용 provpass 빼고)·`key_checked` 를 넣으면 자동 공개. 2024 가을(시험용 2번)·봄(시험용 3번)은 파일 이름까지 확인해 둠.
- 사이드바 공식 기관 주소는 열어 보지 못함 → 검토 때 확인.
- 원래 있던 것(이번에 고치지 않음): 환율 쪽 결과 줄 "€8.91"(점 소수점)·오로라 쪽 Kp "4.67" 은 원래 쪽 계산 글자 그대로, 환율·오로라 쪽에는 원래 별점 칸이 없음, 한국에서 접속할 때만 뜨는 영어 띠 "In South Korea? …", 최근 쓴 계산기 띠에 다른 나라·영어 쪽 이름도 섞이는 것(방문 기록 그대로 — 모든 나라 같은 동작).
- 분야 안 카드 순서: 스웨덴 인기 순위 자료가 없어 폴더 순서대로 나옴. 인기 자료가 생기면 자동으로 바뀜.
