# 폴란드(/pl/) 새 디자인 적용 보고 (2026-12-24)

올리지 않았음(커밋·푸시 안 함). 확인용 빌드 `/home/claude/_site_pl` = 배포 설정과 같은 101단계 스크립트(`/home/claude/rv10/wf.sh` 복사본 `/tmp/pl_work/wf.sh`, 유사도 자료 `rv10/sim.json`)를 `flock /tmp/rd_build.lock` 안에서 보통 복사로 돌린 것. 101단계 모두 끝 코드 0. 검사를 마친 뒤 디스크 때문에 지웠음(다시 만들기: `flock /tmp/rd_build.lock bash /tmp/pl_work/build.sh`). `_site`·`_site_final10`·`_site_g2` 는 건드리지 않음.

## 1. 만든 것

### 나라 데이터 `build/redesign/data/pl.json`
- 만드는 스크립트: `build/redesign/data/_make_pl.py` (고칠 때 이 파일을 고쳐 다시 돌림). 끝에 검사: 한글·키릴 글자, 포르투갈어·체코어·슬로바키아어·덴마크어·노르웨이어·독일어 낱말, 영어 화면 낱말(Save·Share·Copy link·Search 등)이 남으면 멈춤. 복수형 칸이 세 가지 꼴인지도 검사.
- 화면 글자 모두 폴란드어(기존 폴란드 쪽과 같은 반말 "Ty" 말투, „…” 따옴표). 로고 글자 `Hong Life`.
- 주소: 분야 `/pl/kategoria/<이름>.html`, 시험 `/pl/egzaminy/…`, 풀기 창 `sprawdz-odpowiedzi.html`, 글쓰기 창 `zadania-otwarte.html`, 공지 `/pl/aktualnosci.html`, 질문 `/pl/pytania.html`.
- 숫자·날짜: 천 단위는 띄어쓰기(줄 안 바뀌는 빈칸, 예 8 000), 소수점 쉼표, 날짜 `24.12.`(사이드바)·`22.03.2026`(시험 날짜), 시간 `2 godz. 30 min`.
- **복수형**: 1 kalkulator / 2–4·22–24 kalkulatory / 0·5–21·25 이상 kalkulatorów (21 은 단수 아님). 첫 화면 시험 수도 1 egzamin / 2–4 egzaminy / 5 이상 egzaminów. 0·1·2·3·4·5·11~14·21·22·24·25·101·102·112·122 로 직접 확인. 분야 쪽 실제 수: 4 kalkulatory(세금·B2B·자동차), 2 kalkulatory(기술), 9·10·11·14·31·55·68 kalkulatorów, 43 kalkulatory(단위 바꾸기). 별점 단추 1 gwiazdka / 2–4 gwiazdki / 5 gwiazdek.
- 나라 전용 분야 9개(머리글 줄): 일·급여(Praca i wynagrodzenie), 세금·부가세(Podatki i VAT), 사회보험·수당(ZUS i świadczenia), 자영업 계약·용역 계약(B2B i umowy), 주택·주택담보대출(Mieszkanie i kredyt hipoteczny), 저축·예금(Oszczędności i lokaty), 대출·가계(Kredyty i budżet), 생활 도구(Przydatne narzędzia), 학교·시험(Szkoła i egzaminy). 자동차·연료 분야(4개)는 전체 메뉴에.
- 공용 9개(사이드바 12칸): 투자, 건강·검사, 임신·아기, 수학, 물리·화학, 기술, 단위 바꾸기, 게임, 인공지능·사업. 게임·인공지능은 폴란드어 계산기가 없어 영어 모음 안내(검색 제외, 지어낸 계산기 없음).
- 분야 넣기: 폴더 규칙 20줄 + 개별 지정 약 90개. 기존 첫 화면 '수학' 칸에 섞여 있던 오로라·휴일·환율은 생활 도구로 옮김. 금액별 급여표·예금 예시·대출 예시·B2B 예시·병가 안내·실업수당 안내 쪽은 '예시'로.
- 뺀 쪽(`exclude`, 원래 모습 그대로): `kalkulator-procentu-skladanego-2.html`(달러 금액, 한국 계산기 링크), `kalkulator-zuzycia-pradu-2.html`(한국 전기 요금표) — 둘 다 원래 검색 제외·링크 없는 중복 쪽, 같은 주제의 제대로 된 폴란드 쪽이 있음.
- 짧은 카드 이름 26개(`label_names`), 소제목이 ✓ 두 줄로 나오던 4쪽은 기본 두 줄로(`cards`).
- 공유 단추: 페이스북 → 메신저 → 왓츠앱 → X → 링크 복사("Kopiuj link", 알림 "Link skopiowany"). 폴란드는 페이스북·메신저 사용이 가장 많아 앞에 둠(요청 목록 다섯 개 그대로, 순서만 바꿈).
- 안내 문구: 세무·법률·투자 안내(급여·세금·사회보험·자영업·주택·저축·대출·투자 분야 — "세무서·사회보험청·회사·은행에 확인"), 의료 안내(건강·임신 분야 — "의사·조산사 진료를 대신하지 않음").
- 사이드바 바로가기: 공식 기관 첫 화면 주소만 — podatki.gov.pl, zus.pl, nbp.pl, stat.gov.pl, cke.gov.pl, gov.pl, 그리고 knf.gov.pl(금융감독), cem.edu.pl(의사 시험 기관), biznes.gov.pl(사업자 포털), pacjent.gov.pl(환자 포털). 이 환경에서 직접 열어 보지는 못함 → 검토 때 한 번 눌러 확인 필요.
- 시즌 4개(지금 12~2월: 급여·크리스마스까지·휴일 2027·최저임금 2027), 주제 탭 6개, 다음 단계 묶음 7개, 이번 주 소개 띠 = 법률 수습 입학시험·증권 중개인 시험 정답 채점.
- 방문자 수·뉴스·다가오는 시험 날짜: 공식 자료가 없어 숨김.

### 시험 분야
- **공개**(`build/exams/ready.json` 에 `egzamin-wstepny-aplikacje: link` 추가, 증권 중개인 시험은 원래 있음 — 둘 다 공식 주소 연결 + 채점만, 시험지 재게시 없음):
  - 법률 수습 입학시험(Egzamin wstępny na aplikacje prawnicze, 150문항 A·B·C, 법무부): 공개 회차 8개 — 2025 집행관, 2024 공증인·집행관, 2019 변호사·법률고문 / 집행관, 2018 변호사·법률고문 / 공증인 / 집행관. 연도별 쪽 4개(2018·2019·2024·2025).
  - 증권 중개인 시험(Egzamin maklerski, 120문항 A–D, 금융감독위원회): 공개 회차 5개 — 2026년 3월 22일, 2024년 3월 17일, 2023년 10월 15일, 2023년 3월 19일, 2022년 10월 9일. 회차마다 쪽 하나("Egzamin maklerski 22 marca 2026: klucz odpowiedzi").
- **정답 대조(공식 문서를 직접 다시 읽음)**: 위 13회차 모두 공식 정답표를 이번에 열어 시험 파일과 한 칸씩 비교 → **모두 일치**(120/120 × 5, 150/150 × 8). 앞 담당의 두 번 판독과 이번 판독이 같아서, 대조 날짜가 없던 2023년 두 회차(증권)와 2018·2019년 다섯 회차(법률)에 `key_checked: 2026-12-24` 를 넣음(정답 값은 바꾸지 않음, `verify_local` 에 기록).
- **막힌 것**: 법무부 사이트의 2020~2026년 첨부 파일 대부분(특히 2021~2026 변호사·법률고문, 2025·2026 공증인, 2026 집행관)은 이 환경에서 열기가 거부됨(목록 쪽은 열리지만 첨부 주소는 허용 목록 밖). 그래서 그 회차는 정답이 없어 공개하지 않음 — 시험 목록·연도 쪽에서 '준비 중'.
- **준비 중으로 둔 것**(회색 'w przygotowaniu'):
  - 중학교 졸업 시험 E8(Egzamin ósmoklasisty, 시험 기관 CKE): 2025 수학 객관식 15문항 정답을 공식 채점 기준(OKE 포즈난 게시본)에서 다시 읽어 시험 파일과 일치 확인. 하지만 참·거짓 두 문장 묶음(7·11·12번: 두 칸 모두 맞아야 1점)과 빈칸 두 개 문항(1·4번)을 지금 풀기 창 정답 형식으로는 정확히 채점할 수 없음(순서 있는 참·거짓 묶음 형식이 없음) → 정확히 채점할 수 있을 때까지 공개하지 않음. 서술형 16~21번도 같은 이유.
  - 대입 시험 마투라(Matura, CKE): 같은 문제(참·거짓 묶음, 근거 번호를 고르는 문항, 부분 점수) + 시험 파일에 대조 날짜·시험 날짜 없음.
  - 의사 국가시험 LEK(CEM): 시험 파일에 회차·정답 없음. 치과의사 시험(LDEK)은 시험 파일 자체가 없어 화면에 넣지 않음(약속하지 않으려고).
- 줄임말: 시험 첫 화면 제목 "Aplikacje i egzamin maklerski z kluczem · punkty z E8 i matura", h1 "Szkoła i egzaminy: aplikacje prawnicze, egzamin maklerski, E8 i matura", 첫 줄에 E8·마투라(CKE)·LEK 를 '준비 중'이라고 분명히 적음. 제목에 E8·마투라를 넣은 것은 실제로 있는 점수 계산기(고교 입학 점수·대학 입학 점수·마투라 합격선) 때문이며 "정답"이 있다고 하지 않음. 시험 이름: "Egzamin ósmoklasisty (E8)", 증권 "Egzamin maklerski"(정식 이름 "egzamin na maklera papierów wartościowych" 은 목록 h1·설명·회차 첫 줄에), 법률 "Egzamin wstępny na aplikacje prawnicze"(정식 "aplikacja adwokacka, radcowska, notarialna i komornicza").
- 회차 제목 길이(사이트 이름 앞): 법률 61자, 증권 58~63자, 목록 47~67자.
- 풀기 창·글쓰기 창 글자 모두 폴란드어(정답 칸 "odp. D", 결과 "Poprawne / Błędne / Bez odpowiedzi / Punkty", 소수점 쉼표).
- **`check_solve.py /home/claude/_site_pl pl` → 끝 코드 0**: "자료 10개, 회차 16개, 문항 1,843개, 풀기 시험 87번(시간 끝 3·외국어 바꾸기 2) — 모두 일치". 끝의 브라우저 닫기 경고는 결과와 무관(다른 나라와 같음).

### 카드 그림
- `build/cards/scenes_pl.py` 새로 만듦(같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음). 폴란드 소품: 문화과학궁전을 떠올리게 하는 계단식 탑 윤곽, 지붕 난간이 있는 색색 연립주택(카미에니체), 굴뚝 둥지 위 황새, 민속 종이 오리기 무늬(비친카), 시내 전차, 타트라 산봉우리, 유리 크리스마스 장식 구슬, 작은 왕관 무늬 동전, 발트해 돛단배, 오로라 띠.
- 54장(계산기 52 + 시험 2), 모두 6~12KB 웹피. 모음 사진 `/home/claude/redesign_shots/cards_sheet_pl.png` 를 직접 보고 고친 것: 황새가 위로 잘리던 2장(둥지를 땅으로 내림), 주택담보 그림의 열쇠가 오른쪽에서 잘리던 것, 오로라가 심전도 선처럼 보이던 것(물결 띠로 새로 그림), 복리 그림 오른쪽 어색한 곡선(모래시계로), 평균 성적 그림의 회색 원통(체크 문서로), 병가 그림 달력 위치, 분수 그림 삼각자 잘림.
- `card_images.json`·`card_alt.json` 은 쓰기 직전에 다시 읽어 폴란드 키 54개씩만 더함(1,372 → 1,426, 다른 키 바뀐 것 0 — 쓰고 나서 검사). 그림 설명 글 54개 모두 폴란드어, 그림과 하나씩 대조.

## 2. 공용 파일에서 고친 것 (덧붙이기만)
- `build/redesign/patch_redesign.py` 2곳:
  - `plural_n()` 에 3줄: 페이지 언어가 폴란드어일 때만 폴란드식 복수형(21·31… 이 단수가 되지 않게). 러시아 등 다른 나라는 그대로.
  - 첫 화면 시험 수 글자를 `plural_n(D, 'cnt_exams', n)` 로 — `cnt_exams_forms` 가 없는 나라는 예전과 같은 글자.
- `build/ux/hl-rate.js`: `/pl/` 이면서 페이지 언어가 폴란드어일 때만 별점 칸 폴란드어("Czy to narzędzie było pomocne?", 별 이름 복수형, 평균 "Średnia 4,5 · liczba ocen: 12" — 소수점 쉼표). 다른 나라 줄 그대로(쓰기 직전에 다시 읽음, 문법 검사 통과).
- `overlay/assets/app.js`: 손대지 않음(폴란드어 최근 띠 "Ostatnio używane" 가 이미 있음).
- 시험 자료: `build/exams/ready.json`(폴란드 한 줄), `build/exams/pl/makler-papierow-wartosciowych.json`·`egzamin-wstepny-aplikacje.json`(대조 날짜·기록만).

## 3. 확인 (빌드 `/home/claude/_site_pl`, 지우기 전)
- 빌드: "redesign pl: 꾸민 쪽 365, 분야 18, 시험 회차 13, 새 주소 30", 101단계 실패 0.
- 다른 나라: `_site_final10` 과 모든 파일 비교 — 폴란드 밖에서 바뀐 것은 화면 파일 버전 글자(`ASSET_V` 20261223k → 20261224a, 내가 올린 것 아님 — 동시에 작업 중인 다른 담당)와 실시간 지진 지도 13쪽, 동시에 작업 중인 캐나다·콜롬비아·포르투갈 쪽뿐. 버전 글자를 맞추면 나머지 나라 8,130쪽 모두 같음. 루트 첫 화면도 버전 글자만.
- 검색 노출: 기존 폴란드 718쪽 — 제목·설명·대표 주소·다른 언어 연결·검색 제외·보류 표시·공유 미리보기·h1·언어 표시 바뀐 것 0, 구조화 데이터 문법 오류 0.
- 새 쪽 34개(분야 19, 시험 13, 공지·질문 2): 모두 유사도 측정 전 보류(검색 제외 + 보류 표시) — 규칙대로. 그래서 `sitemap.xml`·네이버 사이트맵 주소 목록은 바뀌지 않음. 그림 사이트맵에 검색에 열린 기존 폴란드 쪽 73개 주소가 카드 그림과 함께 더해짐. 구조화 데이터 문법 오류 0, h1 하나(풀기·글쓰기 창은 원래 없음).
- 내부 링크: 새 디자인 폴란드 쪽 링크 43,694개 — 깨진 링크 0. 다른 나라 계산기를 분야·카드에 넣은 것 0(남은 다른 나라 주소는 원래 본문에 있던 '다른 나라 급여·실업수당' 안내 링크와 공용 스타일 파일뿐).
- 화면(휴대폰 390 · 컴퓨터 1280, 미니 빌드 15쪽 + 최종 빌드 14쪽: 첫 화면, 분야 5개(빈 분야 포함), 계산기 6개, 시험 첫 화면, 시험 목록, 연도 쪽, 증권 회차, 풀기 창, 글쓰기 창, 공지, 질문): 화면보다 넓은 요소 0, 가로 스크롤 0, 잘린 글 0, 페이지 오류 0, 사이트 안 404 0, 한글 0. 사진 `/home/claude/redesign_shots/pl/`, 직접 봄. 정답 칸의 "Odpowiedź" 가 두 줄로 쪼개지던 것을 "odp." 로 고침.
- 확인하다 본 것: 미니 빌드에서 이번 주 소개 띠 글자가 어둡게 보였으나, 빌드 단계가 덧붙이는 글자색 보정이 빠진 미리보기 때문이었고 실제 빌드에서는 흰색(다른 나라와 같음).

## 4. 남은 것
- 배포 때 같이 올릴 것: `build/redesign/data/pl.json`, `_make_pl.py`, `build/cards/scenes_pl.py`, `build/cards/src/pl-*.svg`(54), `overlay/assets/cards/pl-*.webp`(54, 꼭 필요), `card_images.json`·`card_alt.json`, `patch_redesign.py`, `build/ux/hl-rate.js`, `build/exams/ready.json`, `build/exams/pl/` 두 파일, 이 보고서.
- 법률 수습 입학시험 2020~2026 정답표(약 40개 첨부)는 법무부 첨부 주소가 열리는 도구로 읽어 넣어야 함 — 넣고 대조 날짜를 적으면 자동으로 공개됨(그때 `check_solve.py` 다시).
- E8·마투라를 공개하려면 풀기 창에 '순서 있는 참·거짓 묶음' 정답 형식(두 칸 모두 맞아야 1점)이 필요함. 증권 2022년 3월 회차는 정답 열이 넷이라 어느 것이 1번 묶음인지 원본으로 확인 필요(지금 후보값만 있음).
- 연도 쪽의 부 제목이 "Egzamin wstępny na aplikacje prawnicze 2018 Aplikacja adwokacka i radcowska 2018: klucz i sprawdzanie" 처럼 연도가 두 번 나옴(엔진이 부 이름을 그대로 씀) — 읽는 데 문제는 없음.
- 폴란드 계산기 대부분이 원래 검색 제외라 첫 화면 '가장 많이 쓰는' 목록에는 검색에 열린 쪽만 나옴(엔진 규칙).
- 사이드바 공식 기관 주소는 이 환경에서 열지 못함 — 한 번 눌러 확인 필요.
- 확인용 스크립트·기록: `/tmp/pl_work/`(build.sh, wf.log, cs_pl.txt, shots.py, srv.py, render_pl.py, alt_pl.py, cmpkey.py, keys_apl.json).
