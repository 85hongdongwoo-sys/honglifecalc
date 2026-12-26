# 스위스(/ch/) 새 디자인 적용 보고 (2026-12-24)

올리지 않았음(푸시·커밋 안 함). 확인용 빌드 `/home/claude/_site_ch` = 깨끗한 바탕 `/home/claude/_site` 의 보통 복사본(링크 복사 아님) + 카드 그림 + 별점 파일 + `assets/app.js`(배포 때처럼 앞부분 = 지금 `overlay/assets/app.js`, 뒷부분 = 뒤 단계가 덧붙인 것) + 배포 순서 네 단계(새 디자인 → 유사도 단계 → 검색 제외 쪽 광고 빼기 → 사이트맵 정리). 빌드는 `flock /tmp/rd_build.lock` 안에서만 돌렸고, 검사가 끝난 뒤 지웠음(다시 만들기: `bash /tmp/ch_work/run_all.sh`). `_site`·`_site_final11` 은 건드리지 않았음.

## 1. 만든 것

### 나라 데이터 `build/redesign/data/ch.json`
- 만드는 스크립트 `build/redesign/data/_make_ch.py` — 독일 데이터(`de.json`)를 틀로 읽어 스위스 표준독일어로 바꿔 씀. 고칠 때 스크립트를 고쳐 다시 돌리면 됨.
- 멈추는 검사: 한글, `ß`, 독일식 따옴표(„ “), 독일 본국 낱말(Deutschland·Gehalt·Urlaub·Tagesgeld·Dispo·Kaltmiete·Baufinanzierung·Grunderwerb·Finanzamt·Abitur·Heilpraktiker·Kindergeld·Elterngeld·Minijob·MwSt·€ 등), 포르투갈어 틀 낱말이 남으면 멈춤. 첫 화면 묶음 주소가 모두 `/ch/` 인지, 분야 지정·짧은 이름 주소가 실제 파일인지, 글자 바꾸기(`src_sub`) 원문이 원래 쪽에 정말 있는지도 검사.
- 페이지 언어: `/ch/` 22쪽 모두 `lang="de-CH"` — 프랑스어·이탈리아어 쪽이 없어서 빼는 쪽(`exclude`)도 없음. 모든 쪽이 새 디자인에 들어감.
- 스위스식 표기: `ß` → `ss`(Schliessen, Grössen, massgebend), 따옴표 «…», 낱말 Lohn·Ferien·MWST·AHV/IV/EO·ALV·BVG·Pensionskasse·Säule 3a·Krankenkasse·Kanton·Hypothek·Liegenschaft.
- 숫자: 천 단위 `’`(기존 스위스 쪽과 같은 `CHF 6’500` 꼴 — 지시의 1'000 과 같은 뜻, 기존 쪽 글자와 맞춤), 날짜 `24.12.2026`(사이드바·공지 목록), 시험 날짜도 같은 꼴.
- 주소: 분야 `/ch/kategorie/<이름>.html`, 시험 `/ch/pruefungen/`, 풀기 창 `auswerten.html`, 글쓰기 창 `aufsatz.html`, 공지 `/ch/hinweise.html`, 질문 `/ch/fragen.html`.
- 나라 전용 분야(분야 줄 9개): 일·급여 `Arbeit & Lohn`(3), 세금·부가세 `Steuern & MWST`(1), 사회보험 `Sozialversicherungen`(실업 일당·출산 수당·지원 안내 3), 주거 `Wohnen & Eigentum`(1), 노후·저축 `Vorsorge & Sparen`(4), 가계·빚 `Budget & Schulden`(3), 자동차 `Auto & Verkehr`(1), 생활 도구 `Alltagshelfer`(4), 시험 `Prüfungen & Studium`. 계산기가 없는 자영업 분야는 만들지 않음.
- 공용 9개(사이드바): 투자 `Rendite & Anlagen`(연평균 수익률 1개) + 계산기 없는 8개(건강·임신·수학·과학·정보기술·단위·게임·인공지능)는 영어 모음 안내(지어낸 계산기 없음, 검색 제외).
- 분야 넣기: 22쪽 모두 직접 지정(`overrides`). 엔진이 `/ch/` 만 읽으므로 **기존 스위스 첫 화면에 걸려 있던 독일(/de/) 계산기 링크 13개는 새 분야·첫 화면에 0개**. 새 디자인 쪽 링크 4,144개 중 다른 나라 계산기로 가는 링크 0(남은 것은 원래 있던 나라 목록과 공용 스타일 파일 `/de/de.css` 뿐), 깨진 링크 0.
- 카드·목록 짧은 이름(‘Rechner’ 낱말 없이): 예 `Brutto-Netto-Lohn 2026`, `Säule 3a: Steuerersparnis 2026`, `MWST hinzu- und herausrechnen`, `ALV-Taggeld 2026`, `Franken umrechnen`, `Wann bin ich schuldenfrei?`.
- 분야 쪽 제목: `Arbeit & Lohn: Werkzeuge 2026 | Hong Life Calculators` 꼴(‘Rechner’ 대신, 덴마크와 같은 방식). 시험 첫 화면 제목 `Prüfungen & Studium: EMS, Numerus clausus | …`.
- 공유 단추 순서(지시대로): 왓츠앱 → 페이스북 → X → 링크 복사(`Link kopieren`) — 화면에서 확인.
- 안내 문구: 세무·법률·투자 안내(일·세금·사회보험·주거·노후·가계·자동차·투자 분야 — "주 세무서·노령연금 지급 기관·연금기금·은행에 확인"), 의료 안내(건강·임신 분야).
- 사이드바 공식 기관 바로가기: 지시한 첫 화면 주소만 — 연방 세무청 `https://www.estv.admin.ch/`, 노령·장애 연금 안내 `https://www.ahv-iv.ch/`, 연방 통계청 `https://www.bfs.admin.ch/`, 중앙은행 `https://www.snb.ch/`, 연방 안내 `https://www.ch.ch/`, 시험 분야에 의대 적성시험 기관 `https://www.unifr.ch/ztd/`. 이 환경에서 직접 열어 보지는 못함.
- 분야 설명 글의 숫자는 지어내지 않음(설명 글에 새 숫자 없음, 법 조항 이름 `Art. 321c OR` 은 기존 쪽에 있는 것).
- 시즌 4개(지금 12~2월 = "연말 · 3a 저축과 2027년 새 값"), 주제 탭 5개, 다음 단계 묶음 10개. 이번 주 소개 띠는 공개 시험이 없어 뺌. 방문자 수·뉴스: 자료가 없어 숨김.

### 원래 쪽의 독일 낱말·규칙 고침 (`src_sub`, 빌드 때 원본에 적용)
- 저축 목표 쪽: **독일 세법 문장**("저축자 공제 1.000 € 넘는 이자는 과세")이 스위스 쪽에 남아 있었음 → "스위스에서 이자는 소득으로 과세, 은행 이자에는 원천징수세가 붙을 수 있고 세금 신고로 돌려받음"(숫자 없이).
- 비상금 쪽 `Tagesgeldkonto` → 언제든 꺼낼 수 있는 저축 계좌. 순자산 쪽 입력 칸 `Tagesgeld`·`Baufinanzierung`·`Dispo` → `Sparkonten`·`Hypothek`·`Kontoüberzug`. 빚 갚기 쪽 `Dispo`·`Ratenkredit` → `Kontoüberzug`·`Konsumkredit`(설명 글 포함, 원래 검색 제외 쪽).
- 임대냐 매매냐 쪽: `Bauzins`·`Kaltmiete`·`Grundsteuer`·`Grunderwerbsteuer, Notar, Makler` → `Hypothekarzins`·`Nettomiete`·`Liegenschaftssteuer`·`Handänderungssteuer, Notariat, Grundbuch`.
- 가계부 쪽 `Gehaltseingang` → `Lohneingang`. 공휴일 쪽 `Urlaubsplaner`·`Urlaubstag(e)` → `Ferienplaner`·`Ferientag(e)`, `maßgeblich` → `massgeblich`. 수익률 쪽 `gleichmäßige` → `gleichmässige`. 첫 화면 아래 남는 옛 목록의 분야 이름 `Arbeit & Gehalt` → `Arbeit & Lohn`.
- 휴대폰 390에서 표 칸 끝이 몇 픽셀 잘리던 긴 낱말 2개(실수령 쪽 `Hinterlassenenversicherung)`, 출산 수당 쪽 `Mutterschaftsentschädigung`)에 보이지 않는 줄바꿈 표시를 넣음 → 잘림 0(원래 쪽부터 있던 문제).
- 출산 수당 쪽의 `Urlaub`(스위스 법 용어 Mutterschafts-/Vaterschaftsurlaub), 부가세 쪽의 "독일에서 장보기" 예, 환율 쪽 유럽 중앙은행 이름은 스위스에 맞는 내용이라 그대로 둠.
- 원래 검색에 열린 쪽 12개의 제목·설명·대표 주소·다른 언어 연결·검색 제외 표시·h1·구조화 데이터 바뀐 것 0. 바뀐 것은 원래 검색 제외인 빚 갚기 쪽 설명 글(위 고침) 하나뿐.

### 시험 분야 (의대 적성시험 EMS)
- `build/exams/ch/ems.json` 확인·보강: 줄임말 `abbr: EMS`, 정식 이름, 이용 조건 메모, 대조 날짜 2026-12-24.
- 공식 문항 공개 여부를 찾아봄: 시험 기관(프라이부르크 대학 시험개발센터) 내려받기 쪽의 독일어 **연습판(Probelauf)은 swissuniversities 가 4월에 주는 비밀번호가 있어야 열림**. 기관이 권하는 "공개된 원본판"은 출판된 책이라 무료 공개가 아니고, 공식 정답표도 공개되어 있지 않음. → 공식 견본 + 공식 정답을 대조할 수 없어 **공개하지 않음, '준비 중'(in Vorbereitung)**. `ready.json` 은 건드리지 않음.
- 시험 첫 화면 `/ch/kategorie/pruefungen-und-studium.html`: h1 "Prüfungen & Studium: EMS und Numerus clausus", 첫 줄에 정식 이름 + 줄임말 + swissuniversities. 분류 줄 '의대 적성시험'에 회색 시험 이름, 목록에 '준비 중'. 스위스 폴더에 시험 관련 계산기가 없어 바로가기·계산기 칸 없음(지어내지 않음) → 공개 회차도 계산기도 없어 검색 제외·사이트맵 제외(엔진 규칙, 벨기에와 같음).
- 사이드바 '다가오는 일정': **2027/28 학년도 의대 지원 등록 마감 15.02.2027**(취리히대 안내 쪽 "12월 초~2월 15일") 하나만. 2027년 시험 날짜는 취리히대 쪽 "7. Juli 2027", 슈비츠 주 쪽 "voraussichtlich Freitag, 9. Juli 2027" 로 서로 달라 넣지 않음.
- 풀기·글쓰기 창: 글자 모두 독일어(스위스 표기), 소수점 쉼표, 내부 정답 기호 노출 없음.
- **정답 대조**: `python3 build/exams/check_solve.py /home/claude/_site_ch ch` → **끝 코드 0**, "자료 1개, 회차 3개, 문항 43개, 풀기 시험 48번(시간 끝 2·외국어 바꾸기 2) — 모두 일치"(공개 회차가 없어 합성 문항 자체 시험만 돎). 끝날 때 브라우저 정리 경고가 찍히지만 결과·끝 코드와 무관(다른 나라와 같음).

### 카드 그림
- `build/cards/scenes_ch.py` 새로 만듦(같은 생성기·같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다름). 스위스 소품은 이 파일 안에만: 눈 덮인 알프스 봉우리 줄(뾰족한 봉우리 하나), 넓은 지붕 산장, 끈 달린 소 방울, 케이블카 객실, 시계탑, 퐁뒤 냄비, 주머니칼, 5프랑 같은 동전, 지붕 아래 세 기둥(노후 3기둥).
- **22장** = 스위스 폴더의 모든 쪽(계산기 21 + 지원 안내 1) + 시험 1(`exam:ch/ems`). **30장 목표는 채우지 못함** — 스위스 폴더에 쪽이 22개뿐이라 그림을 붙일 자리가 없음(분야 쪽 칸은 그림 대신 아이콘을 씀). 모두 8~13KB 웹피.
- 모음 사진을 직접 보고 고친 것: 알프스 배경이 너무 옅어 보이지 않던 것(높이·진하기 올림), 부가세 장면의 소 방울이 영수증과 겹치고 오른쪽 끝에서 잘리던 것(자리 옮김). 모음 사진 `/home/claude/redesign_shots/cards_sheet_ch.png`.
- `card_images.json`·`card_alt.json` 은 쓰기 직전에 다시 읽어 스위스 키 22개만 더함(기존 값 바뀐 것 0 확인). 설명 글은 스위스 표준독일어(`ß` 없음, `Strasse` 등), 그림과 하나씩 대조.

## 2. 공용 파일에서 고친 것 (가장 작게, 다른 나라에는 영향 없음)
- `build/redesign/rdlib.py` `fmt_d()` 한 줄: 날짜 틀에 `{y}`(연도) 자리 추가. 날짜 틀에 `{y}` 를 쓰는 데이터는 스위스뿐이라 다른 나라 결과 같음.
- `build/redesign/patch_redesign.py` 공지 목록 한 줄: 데이터 키 `notices_date_local` 이 있을 때만 날짜를 나라 꼴로(스위스 `23.12.2026`). 다른 나라는 그대로 `2026-12-23`.
- `build/ux/hl-rate.js` 한 줄: 스위스 쪽(`/ch/` 이면서 언어 독일어)일 때 별점 칸을 독일어로("War dieser Rechner hilfreich?", 별 "1 Stern / 2 Sterne", `ß` 없음, 존댓말). 독일·다른 나라 조건은 그대로.
- `overlay/assets/app.js` 한 줄: 언어가 `de-CH` 일 때만 닫기 단추 "Schließen" → "Schliessen". 최근 쓴 계산기 띠·입력값 복원 알림은 기존 독일어 글(`ß` 없음)을 그대로 씀.
- 화면 파일 버전(`ASSET_V`)은 올리지 않음(공용 화면 css·js 를 바꾸지 않음).

## 3. 확인 (`/home/claude/_site_ch`, 지우기 전)
- 빌드: 네 단계 모두 끝 코드 0. "redesign ch: pages decorated 21, categories 17, exam rounds 0, new urls 11"(첫 화면 + 21쪽 꾸밈, 분야 17 + 시험 첫 화면).
- 휴대폰 390 · 컴퓨터 1280, 20쪽(첫 화면, 분야 5개(빈 분야 '건강' 포함), 계산기 8개(실수령·3a·부가세·출산 수당·공휴일·환율·임대냐 매매냐·저축 목표) + 지원 안내, 시험 첫 화면, 풀기 창, 글쓰기 창, 공지, 질문): 화면보다 넓은 요소 0, 가로 스크롤 0, 잘린 글 0(위 표 칸 고친 뒤), 페이지 오류 0, 사이트 안 404 0, 쪽마다 h1 하나(풀기·글쓰기 창은 다른 나라처럼 h1 없음·검색 제외). 사진 `/home/claude/redesign_shots/ch/`(이름-m.png 390, 이름-pc.png 1280) — 직접 봄.
- 언어: 새 디자인 스위스 쪽 44개 보이는 글·속성 글(검색 칸 안내·그림 설명·단추 이름)에서 한글 0, `ß` 0, 독일식 따옴표 0, 영어 틀 글자 0, 독일 본국 낱말 0(남은 것은 위에서 말한 스위스 내용 3곳뿐). 모든 쪽 `lang="de-CH"`. 브라우저로 띄워 별점 칸 독일어, 닫기 단추 "Schliessen" 확인.
- 계산: 실수령·부가세·3a·저축 목표·임대냐 매매냐·순자산·빚 갚기·비상금·실업 일당·출산 수당·초과근무·시급·가계부·할인·자동차 수입·노후 16개 — 원래 쪽과 새 쪽의 결과 숫자가 하나도 빠짐없이 같음(글자를 바꾼 쪽도 계산은 그대로).
- 사이트맵: 스위스 주소 12개(원래와 같음). 새 쪽 11개(분야·공지·질문)는 유사도 단계가 **측정 전 보류(검색 제외)**로 표시해 사이트맵에서 빠짐 — 다른 나라 새 쪽과 같은 정상 동작, 다음 유사도 측정 뒤 열림. 그림 사이트맵에 스위스 그림 11장.
- 다른 나라: 엔진 변경은 모두 스위스 데이터 키가 있을 때만 동작(날짜 `{y}`·공지 날짜), 별점·닫기 단추는 스위스 주소·언어 조건 — 다른 나라 결과를 바꾸지 않음.

## 4. 남은 것
- 배포 때 같이 올릴 것: `build/redesign/data/ch.json`, `build/redesign/data/_make_ch.py`, `build/cards/scenes_ch.py`, `build/cards/src/ch-*.svg`(22), `overlay/assets/cards/ch-*.webp`(22, **꼭 필요**), 바뀐 `build/redesign/card_images.json`·`card_alt.json`·`build/redesign/rdlib.py`·`build/redesign/patch_redesign.py`·`build/ux/hl-rate.js`·`overlay/assets/app.js`·`build/exams/ch/ems.json`, 이 보고서.
- 카드 그림 22장(30장 목표 미달) — 스위스 계산기가 늘면 같은 파일에 장면을 더하면 됨.
- 의대 적성시험: 비밀번호 없는 공식 견본과 공식 정답이 나오면 회차·정답·대조 날짜를 넣고 `ready.json` 에 올린 뒤 `check_solve.py` 다시. 2027년 시험 날짜는 swissuniversities 공식 발표를 확인한 뒤 `upcoming` 에 넣기.
- 사이드바 공식 기관 주소와 등록 마감 출처 쪽은 이 환경에서 직접 눌러 보지 못함 → 검토 때 확인.
- 스위스 계산기 21개 중 9개는 원래 검색 제외라 첫 화면 '가장 많이 쓰는' 목록에는 검색에 열린 쪽만 나옴(엔진 규칙). 분야 쪽·시즌 묶음에는 모두 나옴.
- 빌드 단계가 다시 쓰는 `build/new_pages.json` 은 빌드 앞 상태로 되돌려 놓았음. 그 뒤 같은 시간에 빌드한 다른 담당이 이 파일을 다시 바꾼 상태로 보임(내 빌드가 끝난 뒤 시각) — 올리기 전에 확인 필요.
- 원래 있던 것(이번에 고치지 않음): 한국에서 접속할 때만 뜨는 영어 띠 "In South Korea? …"(다른 나라와 같음).
- 확인용 스크립트: `/tmp/ch_work/`(빌드 `build.sh`·`run_all.sh`·`fix_appjs.py`, 그림 `render_ch.py`·`alt_ch.py`, 사진 `shots.py`, 말 검사 `lang.py`, 계산 비교 `calc.py`, 표 칸 `td.py`, 기록 `build.log`·`cs.txt`).
