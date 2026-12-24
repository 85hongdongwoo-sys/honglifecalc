# 오스트리아(/at/) 새 디자인 적용 보고 (2026-12-24)

올리지 않았음(푸시·커밋 안 함). 확인용 빌드 `/home/claude/_site_at` = 깨끗한 바탕 `/home/claude/_site` 의 보통 복사본(링크 복사 아님) + 카드 그림 + 별점 파일 + `assets/app.js`(배포 때처럼 앞부분 = 지금 `overlay/assets/app.js`) + 배포 순서 네 단계(새 디자인 → 유사도 단계(`rv12/sim.json`) → 검색 제외 쪽 광고 빼기 → 사이트맵 정리). 빌드는 `flock /tmp/rd_build.lock` 안에서만 두 번 돌렸고(두 번째는 마지막 고침 반영), 검사가 끝난 뒤 지웠음. 다시 만들기: `bash /tmp/at_work/run_all.sh`. `_site`·`_site_final12` 는 건드리지 않았음. 빌드가 다시 쓰는 `build/new_pages.json` 은 빌드 앞 상태로 되돌려 놓음(바이트 비교 같음).

## 1. 만든 것

### 나라 데이터 `build/redesign/data/at.json`
- 만드는 스크립트 `build/redesign/data/_make_at.py` — 독일 데이터(`de.json`)를 틀로 읽어 오스트리아 독일어로 바꿔 씀. 고칠 때 스크립트를 고쳐 다시 돌리면 됨.
- 멈추는 검사: 한글, 독일 본국 낱말(Deutschland·Abitur·Heilpraktiker·Gesundheitsamt·Kindergeld·Elterngeld·Minijob·Tagesgeld·Dispo·Kaltmiete·Bauzins·Baufinanzierung·Sparerpauschbetrag·Krankenkasse·Abfindung·Januar·Rente·Erwartungshorizont 등), 스위스 낱말·표기(CHF·Franken·AHV·MWST·Kanton·Säule 3a·Strasse·massgebend·«» 따옴표), 포르투갈어 틀 낱말이 남으면 멈춤. 첫 화면 묶음 주소가 모두 `/at/` 이고 실제 파일인지, 오스트리아 폴더 모든 쪽이 분야에 들어갔는지, 글자 바꾸기 원문이 원래 쪽에 정말 있는지, 바꾼 뒤 그 쪽에 독일 낱말·영어 휴일 이름이 남지 않았는지도 검사.
- 페이지 언어: `/at/` 22쪽 모두 `lang="de-AT"` → 빼는 쪽 없음, 모든 쪽이 새 디자인에 들어감.
- 오스트리아식 표기: `ß` 그대로, 따옴표 „…“, 낱말 Gehalt·Lohnsteuer·Sozialversicherung·ÖGK·13./14. Gehalt·Pendlerpauschale·Pendlereuro·Abfertigung·Pension(“Rente” 대신)·Jänner·Fenstertage·Matura·Arbeitnehmerveranlagung·Finanzamt Österreich·AMS.
- 숫자: `€ 2.000,16` 꼴(천 단위 마침표, 기존 오스트리아 쪽과 같음), 날짜 `24.12.2026`(사이드바·공지 목록·시험 날짜).
- 주소: 분야 `/at/kategorie/<이름>.html`, 시험 `/at/pruefungen/`, 풀기 창 `auswerten.html`, 글쓰기 창 `aufsatz.html`, 공지 `/at/hinweise.html`, 질문 `/at/fragen.html`.
- 나라 전용 분야(분야 줄 9개): 일·급여 `Arbeit & Gehalt`(실수령·초과근무·퇴직금 3), 세금 `Steuern & Abgaben`(부가세·통근 공제 2), 가족·지원 `Familie & Leistungen`(가족 보너스·지원 안내 2), 주거 `Wohnen & Eigentum`(취득세·임대냐 매매냐 2), 저축·연금 `Sparen & Pension`(3), 가계·빚 `Budget & Schulden`(3), 자동차 `Auto & Verkehr`(자동차 보험세 1), 생활 도구 `Alltagshelfer`(4), 시험 `Matura & Studium`.
- 공용 9개(사이드바): 투자 `Rendite & Anlagen`(연평균 수익률 1개) + 계산기 없는 8개(건강·임신·수학·과학·정보기술·단위·게임·인공지능)는 영어 모음 안내(지어낸 계산기 없음, 검색 제외).
- 분야 넣기: 21쪽 모두 직접 지정. 엔진이 `/at/` 만 읽으므로 **기존 오스트리아 첫 화면에 걸려 있던 독일(/de/) 계산기 링크 13개(Elterngeld·Mutterschaftsgeld·Gewerbesteuer 등)는 새 분야·첫 화면에 0개**. 새 디자인 쪽 링크 4,050개 중 다른 나라 계산기로 가는 링크 0(남은 것은 공용 스타일 파일 `/de/de.css` 와 앱 설치 파일뿐), 깨진 링크 0.
- 카드·목록 짧은 이름(‘Rechner’ 낱말 없이): 예 `Brutto-Netto 2026 mit 13./14. Gehalt`, `Abfertigung Alt und Neu 2026`, `Pendlerpauschale und Pendlereuro 2026`, `Familienbonus Plus pro Kind`, `Euro umrechnen`, `Feiertage 2027 und Fenstertage`, `Wann bin ich schuldenfrei?`.
- 분야 쪽 제목: `Arbeit & Gehalt: online berechnen 2026 | Hong Life Calculators` 꼴(‘Rechner’ 대신 사람들이 치는 “berechnen”). 시험 첫 화면 제목 `Zentralmatura (SRDP) und MedAT: Matura & Studium | …`.
- 공유 단추 순서(지시대로): 왓츠앱 → 페이스북 → X → 링크 복사(`Link kopieren`) — 22쪽 모두 화면에서 확인.
- 안내 문구: 세무·법률·투자 안내(일·세금·가족·주거·저축·가계·자동차·투자 분야 — "재무청·건강보험공단(ÖGK)·사회보험 기관·노동시장청(AMS)·은행에 확인"), 의료 안내(건강·임신 분야).
- 사이드바 공식 기관 바로가기: 지시한 첫 화면 주소만 — `https://www.bmf.gv.at/`, `https://www.oesterreich.gv.at/`, `https://www.sozialversicherung.at/`, `https://www.oenb.at/`, `https://www.statistik.at/`, 시험 분야에 `https://www.matura.gv.at/`. 이 환경에서 직접 열어 보지는 못함.
- 분야 설명 글의 숫자는 기존 오스트리아 쪽에 이미 있는 것만(초과근무 50 %·100 %, 13./14. 월급). 새로 지어낸 숫자 없음.
- 시즌 4개(지금 12~2월 = "연말 · 2027년 새 값과 공휴일"), 주제 탭 6개, 다음 단계 묶음 10개. 이번 주 소개 띠는 공개 시험이 없어 뺌. 방문자 수·뉴스: 자료가 없어 숨김.

### 원래 쪽의 독일 낱말·영어 고침 (`src_sub`, 빌드 때 원본에 적용)
- 저축 목표 쪽: **독일 세법 문장**("저축자 공제 1.000 € 넘는 이자는 과세")이 오스트리아 쪽에 남아 있었음 → "오스트리아에서는 저축 이자에 자본소득세(KESt)가 붙고 은행이 바로 떼어 감"(숫자 없이).
- 비상금 쪽 `Tagesgeldkonto` → 언제든 꺼낼 수 있는 저축 계좌(`täglich fälliges Sparkonto`). 순자산 쪽 입력 칸 `Tagesgeld`·`Baufinanzierung`·`Dispo` → `Sparbücher`·`Wohnkredit`·`Kontoüberziehung`. 빚 갚기 쪽 `Dispo`·`Dispozinsen` → `Kontoüberziehung`·`Überziehungszinsen`(설명 글 포함, 원래 검색 제외 쪽).
- 임대냐 매매냐 쪽: `Bauzins`·`Kaltmiete` → `Kreditzins`·`Nettomiete`, 부대비용에 `Grundbuchseintragung` 더함.
- 노후 쪽(원래 검색 제외): `Rentenlücke`·`gesetzliche Rente`·`für die Rente` → `Pensionslücke`·`gesetzliche Pension`·`für die Pension`(제목·설명 포함). 지원 안내 쪽 거르기 칸 `Rente` → `Pension`. 첫 화면 아래 남는 옛 목록 분야 이름 `Sparen & Rente` → `Sparen & Pension`.
- 할인 쪽 `Mehrwertsteuer` → `Umsatzsteuer`.
- **공휴일 쪽: 휴일 이름 밑에 영어 이름 20개**("New Year's Day", "Whit Monday" 등)가 보이던 것을 뺌. 지역 휴일의 주 번호("regional: 2, 6, 7, 8")를 주 이름("regional: Kärnten, Steiermark, Tirol, Vorarlberg" 등, 국제 표준 지역 번호 1~9 대조)으로. `Januar` → `Jänner`(13곳), "Bundesland bzw. Kanton" → "Bundesland". 화면에서 바뀐 것 직접 봄(영어 0, 주 이름 줄바꿈 정상).
- 휴대폰 390에서 가족 보너스 쪽 표 칸이 오른쪽에서 잘리던 것(긴 줄 이름 `Alleinverdiener-/Alleinerzieherabsetzbetrag` 때문에 값 칸이 눌림) → 빗금 뒤 띄어쓰기 + 보이지 않는 줄바꿈 표시. 잘림 0(원래 쪽부터 있던 문제).
- 원래 검색에 열린 쪽(`noindex` 없는 12쪽, 첫 화면 포함)의 제목·설명·대표 주소·다른 언어 연결·공유 미리보기·h1·구조화 데이터 바뀐 것 0. 바뀐 것은 원래 검색 제외인 노후 쪽 제목·설명과 빚 갚기 쪽 설명뿐.
- 그대로 둔 것: 퇴직금 쪽의 `Rente`(보험사가 주는 연금 — 오스트리아 법 용어로 맞음), 환율 쪽 `CHF`(통화 이름), 취득세 쪽 "독일에서 산다면?" 문답(비교 설명이라 맞음), 공휴일 쪽 `Brückentage`(오스트리아에서도 씀, 제목이 검색에 열려 있어 그대로).

### 시험 분야 (중앙 졸업시험 Zentralmatura, 의대 입학시험 MedAT)
- 시험 파일 4개(`build/exams/at/`) 확인·보강: 줄임말 `abbr`(SRDP·MedAT), 분류(`matura`·`medizin`), 공식 첫 화면 주소, 대조 날짜 2026-12-24, 남은 일 메모. 정답 칸은 건드리지 않음(모두 비어 있음).
- **중앙 졸업시험 정답 대조를 못 함**: 공식 사이트 `www.matura.gv.at` 이 이 작업 환경에서 열리지 않음(직접 받기 = 프록시 차단 403, 웹 읽기 도구 = 사이트 규칙 파일을 읽지 못해 거부). 검색으로 회차 내려받기 쪽 주소("Haupttermin 2023/24 – Mathematik (AHS)" 등)는 찾았지만 열 수 없었음. 공식 정답지(Korrekturheft)와 회차마다 대조할 수 없고 이용 조건(재게시 가능 여부)도 확인할 수 없어 **공개하지 않음, '준비 중'**(`ready.json` 은 건드리지 않음). 같은 파일이 민간 사이트(mathago.at)에 있으나 공식 대조 자료로 쓰지 않음.
- 의대 입학시험: 문항·정답 비공개 → '준비 중'.
- 시험 첫 화면 `/at/kategorie/matura-und-studium.html`: h1 "Matura & Studium: Zentralmatura (SRDP) und MedAT", 첫 줄에 정식 이름 "Standardisierte Reife- und Diplomprüfung (SRDP, „Zentralmatura“) … Aufnahmetest Medizin (MedAT)". 분류 줄 두 개(중앙 졸업시험 3과목 / 의대 입학시험)에 회색 시험 이름, 탭 3개(Zentralmatura · Aufnahmetest Medizin · Alle), 목록에 '준비 중'. 오스트리아 폴더에 시험 관련 계산기가 없어 바로가기·계산기 칸 없음 → 공개 회차도 계산기도 없어 검색 제외·사이트맵 제외(엔진 규칙, 스위스·벨기에와 같음).
- 사이드바 '다음 일정': **법령 공보(BGBl. II Nr. 19/2025, 연방 법령 정보 시스템)의 "2026·2027·2028년 표준 시험 날짜 규정"**에서 읽은 날짜만 — 겨울 회차 2027: 독일어 11.01.2027, 영어 12.01.2027, 수학 13.01.2027 / 본 회차 2027: 독일어 05.05.2027, 수학 10.05.2027, 영어 11.05.2027. 화면에는 가까운 4개가 D-날짜로 나옴. 의대 입학시험 2027 날짜는 공식 출처를 못 찾아 넣지 않음.
- 풀기·글쓰기 창: 글자 모두 독일어, 소수점 쉼표, 평가 기준 이름 "Amtliches Korrekturheft"(독일의 “Erwartungshorizont” 대신), 내부 정답 기호 노출 없음.
- **정답 대조**: `python3 build/exams/check_solve.py /home/claude/_site_at at` → **끝 코드 0**, "자료 1개, 회차 3개, 문항 43개, 풀기 시험 48번(시간 끝 2·외국어 바꾸기 2) — 모두 일치"(공개 회차가 없어 합성 문항 자체 시험만 돎). 두 빌드 모두 같음. 끝날 때 브라우저 정리 경고가 찍히지만 결과·끝 코드와 무관(다른 나라와 같음).

### 카드 그림
- `build/cards/scenes_at.py` 새로 만듦(같은 생성기·같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다름). 오스트리아 소품은 이 파일 안에만: 대관람차(프라터), 고딕 성당 첨탑과 지그재그 기와 지붕, 십자가가 선 둥근 알프스 봉우리, 쟁반 위 커피잔과 물 한 잔(빈 카페), 초콜릿 케이크 조각, 에델바이스, 노면 전차, 스키 리프트와 스키, 은박에 싼 둥근 초콜릿, 바로크 궁전, 유로 동전, 13·14번째 월급 봉투 두 개.
- **25장** = 오스트리아 폴더의 모든 쪽(계산기 20 + 지원 안내 1) + 시험 4(`exam:at/zentralmatura-mathematik-ahs`·`-deutsch`·`-englisch`·`exam:at/medat`). **30장 목표는 채우지 못함** — 오스트리아 폴더에 쪽이 21개뿐이라 그림을 붙일 자리가 없음(스위스 22장과 같은 사정). 모두 8~13KB 웹피.
- 모음 사진을 직접 보고 고친 것: 50/30/20 장면의 유리병이 납작한 상자처럼 겹치던 것(크기·간격 조정), 궁전이 큰 노란 덩어리로 보이던 것(남보라로), 궁전이 배경과 너무 비슷하던 것(진하게), 날짜 계산 장면의 초콜릿이 너무 작던 것, 케이크 접시가 물웅덩이처럼 보이던 것, 스키 리프트 의자가 작던 것. 모음 사진 `/home/claude/redesign_shots/cards_sheet_at.png`.
- `card_images.json`·`card_alt.json` 은 쓰기 직전에 다시 읽어 오스트리아 키 25개만 더함(1635 → 1660, 기존 값 바뀐 것 0 확인). 설명 글은 오스트리아 독일어(Kuvert·Füllfeder·Straßenbahn 등), 그림과 하나씩 대조.

## 2. 공용 파일에서 고친 것 (가장 작게, 다른 나라에는 영향 없음)
- `build/redesign/assets/rd.js` 한 줄: 페이지 언어가 정확히 `de-AT` 일 때만 화면 숫자(첫 화면 '이렇게 써요' 예시·방문자 수)를 독일식 꼴로. 브라우저는 `de-AT` 숫자를 띄어쓰기로 써서 "3 500" 으로 나왔음 → "3.500"(기존 오스트리아 쪽 표기와 같게, 화면에서 확인). 다른 언어는 조건에 안 걸림.
- `build/ux/hl-rate.js` 한 줄: 오스트리아 쪽(`/at/` 이면서 언어 독일어)일 때 별점 칸을 독일어로("War dieser Rechner hilfreich?", 별 "1 Stern / 2 Sterne", 존댓말) — 화면에서 확인. 독일·스위스·다른 나라 조건은 그대로. 위쪽 주석 한 줄(“/at/ /ch/ 는 영어 그대로”)을 지금 상태에 맞게 고침.
- `overlay/assets/app.js` 는 고치지 않음: 최근 쓴 계산기 띠 "Zuletzt genutzt"·입력값 복원 알림·닫기 단추 "Schließen" 이 이미 독일어로 나오고 오스트리아에 맞음(화면에서 확인).
- 화면 파일 버전 번호(`ASSET_V`)는 올리지 않음 — 다른 담당과 같은 시간에 고치는 줄이라 건드리지 않았음. 올리기 전 묶음 검토에서 `rd.js` 가 바뀐 것을 반영해 한 번 올려야 예전 `rd.js` 를 기억한 브라우저에서도 "3.500" 으로 나옴(그 전까지는 그 예시 숫자만 "3 500").

## 3. 확인 (`/home/claude/_site_at`, 지우기 전)
- 빌드: 네 단계 모두 끝 코드 0(두 번). "redesign at: pages decorated 21, categories 17, exam rounds 0, new urls 11"(첫 화면 + 21쪽 꾸밈, 분야 17 + 시험 첫 화면).
- 휴대폰 390 · 컴퓨터 1280, 22쪽(첫 화면, 분야 5개(빈 분야 '건강' 포함), 계산기 10개(실수령·퇴직금·부가세·가족 보너스·공휴일·환율·임대냐 매매냐·저축 목표·취득세·초과근무), 지원 안내, 시험 첫 화면, 풀기 창, 글쓰기 창, 공지, 질문): 화면보다 넓은 요소 0, 가로 스크롤 0, 잘린 글 0(위 표 칸 고친 뒤), 페이지 오류 0, 사이트 안 404 0, 쪽마다 h1 하나(풀기·글쓰기 창은 다른 나라처럼 h1 없음·검색 제외). 사진 `/home/claude/redesign_shots/at/`(이름-m.png 390, 이름-pc.png 1280) — 첫 화면·시험 첫 화면·공휴일·가족 보너스 표는 직접 봄.
- 언어: 새 디자인 오스트리아 쪽 44개 보이는 글·속성 글(검색 칸 안내·그림 설명·단추 이름)에서 한글 0, 스위스 낱말 0, 독일 본국 낱말 0, 영어 틀 글자 0(남은 것은 위에서 말한 오스트리아 내용 3곳뿐). 모든 쪽 `lang="de-AT"`. 브라우저로 띄워 별점 칸·최근 쓴 계산기 띠 독일어 확인.
- 계산: 실수령·퇴직금·초과근무·부가세·통근 공제·가족 보너스·취득세·자동차 보험세·저축 목표·임대냐 매매냐·순자산·빚 갚기·비상금·가계부·할인·노후·수익률·날짜 18개 — 기본값과 값을 바꾼 뒤 모두, 원래 쪽 결과 숫자가 새 쪽에 하나도 빠짐없이 나옴(글자를 바꾼 쪽도 계산은 그대로).
- 사이트맵: 오스트리아 주소 11개(`_site_final12` 와 같음). 새 쪽 11개(분야·공지·질문)는 유사도 단계가 **측정 전 보류(검색 제외)**로 표시해 사이트맵에서 빠짐 — 다른 나라 새 쪽과 같은 정상 동작. 환율 쪽이 검색 제외인 것은 유사도 자료(독일 환율 쪽과 겹침)의 보류로, 지금 올라간 빌드(`_site_final12`)와 같음 — 이번 작업과 무관.
- 다른 나라: 엔진 변경은 `de-AT` 언어·`/at/` 주소 조건에서만 동작, 카드 파일은 오스트리아 키만 더함 → 다른 나라 결과를 바꾸지 않음.

## 4. 남은 것
- **사용자 결정 필요 — 중앙 졸업시험 공개**: 이 환경에서 `www.matura.gv.at` 접속을 허용해 주면(설정 → 기능의 허용 도메인), 본·가을·겨울 회차마다 공식 정답지(Korrekturheft)로 닫힌 형식(골라 쓰기·짝짓기·빈칸 고르기)은 정확 채점, 열린 문항은 글쓰기·스스로 채점(공식 정답지 연결)으로 넣고, 이용 조건(재게시 가능 여부, 안 되면 연결만)을 확인한 뒤 `ready.json` 에 올리고 `check_solve.py` 를 다시 돌리면 됨. 2017~2026 수학(AHS)·독일어·영어 회차가 후보.
- 의대 입학시험: 문항이 공개되지 않는 한 계속 '준비 중'. 2027 시험 날짜는 공식 발표를 확인한 뒤 `upcoming` 에 넣기.
- 배포 때 같이 올릴 것: `build/redesign/data/at.json`, `build/redesign/data/_make_at.py`, `build/cards/scenes_at.py`, `build/cards/src/at-*.svg`(25), `overlay/assets/cards/at-*.webp`(25, **꼭 필요**), 바뀐 `build/redesign/card_images.json`·`card_alt.json`·`build/redesign/assets/rd.js`·`build/ux/hl-rate.js`·`build/exams/at/*.json`(4), 이 보고서.
- 카드 그림 25장(30장 목표 미달) — 오스트리아 계산기가 늘면 같은 파일에 장면을 더하면 됨.
- 사이드바 공식 기관 주소와 시험 날짜 출처 쪽은 이 환경에서 직접 눌러 보지 못함(날짜는 법령 공보 원문을 웹 읽기 도구로 두 번 읽어 확인) → 검토 때 확인.
- 오스트리아 계산기 20개 중 10개는 원래 검색 제외(환율 쪽은 유사도 보류)라 첫 화면 '가장 많이 쓰는' 목록에는 검색에 열린 쪽만 나옴(엔진 규칙). 분야 쪽·시즌 묶음에는 모두 나옴.
- 원래 있던 것(이번에 고치지 않음): 한국에서 접속할 때만 뜨는 영어 띠 "In South Korea? …"(다른 나라와 같음).
- 확인용 스크립트: `/tmp/at_work/`(빌드 `build.sh`·`run_all.sh`, 그림 `render_at.py`·`alt_at.py`, 사진 `shots.py`, 말 검사 `lang.py`, 계산 비교 `calc.py`, 검색 노출 비교 `seo.py`, 기록 `build.log`·`cs.txt`, 시험 파일 원본 `exams_orig/`).
