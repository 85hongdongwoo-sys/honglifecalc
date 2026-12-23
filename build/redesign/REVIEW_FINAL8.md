# 최종 검토 8 — 사우디아라비아(/ar/, 첫 오른쪽→왼쪽 나라)·싱가포르(/sg/)·아르헨티나(/arg/)·아일랜드(/ie/) (2026-12-23)

## 결론
| 나라 | 판정 |
|---|---|
| 사우디아라비아 (/ar/) | **배포 가능** — 오른쪽→왼쪽 화면 정상, 아랍어(현대 표준) 틀 글자 이상 없음 |
| 싱가포르 (/sg/) | **배포 가능** (아래 고친 것 2·3 반영 뒤) |
| 아르헨티나 (/arg/) | **배포 가능** (아래 고친 것 4 반영 뒤) |
| 아일랜드 (/ie/) | **배포 가능** |
| 이미 올라간 22개 나라·첫 화면 | 영향 없음 — 버전 글자, 이미 올라간 배포 설정(새 디자인 뒤 유사도 단계)이 하는 보류 표시, 공용 파일 덧붙임, 고친 것 1(검색 제외 표시 두 번 → 한 번)뿐 |

올리기(푸시·커밋)는 하지 않음.

## 고친 것 (가장 작은 변경)
1. **검색 제외 표시가 두 번 들어가던 것** — `build/redesign/patch_redesign.py` `run()` 에 2줄(설명 2줄 + 코드 1줄). 나라 첫 화면이 유사도 보류이면 그 머리 부분(분석·광고 줄)을 새 쪽에 복사할 때 `robots`·`hl-sim-hold` 표시까지 따라와, 계산기 없는 분야 쪽에서는 엔진의 검색 제외 줄과 겹쳐 `<meta name="robots">` 가 두 번 들어감(싱가포르·아르헨티나·아일랜드 각 12쪽, 뉴질랜드·나이지리아 각 12쪽, 남아공 13쪽 — 모두 73쪽). 게다가 물려받은 보류 표시 때문에 새 디자인 뒤 유사도 단계가 그 쪽을 건너뛰어, 나중에 측정에서 5% 미만이 나와도 첫 화면이 보류인 한 풀리지 않는 구조였음. → 머리 복사본에서는 늘 두 표시를 빼고(인도 `tpl_from` 과 같은 처리), 새 쪽 검색 제외는 엔진(`noindex=…`)과 새 디자인 뒤 유사도 단계가 정함. 결과: 두 번 든 쪽 73 → 0, 검색 제외·보류 쪽 수·사이트맵은 고치기 전과 완전히 같음(새 쪽 743개 모두 아직 측정 전이라 보류 — 아래 4장).
2. **싱가포르 상환표 카드 설명의 미국 철자** — 분야·첫 화면·다음 단계 카드에 원래 쪽 설명 "amortization schedule"이 보였음. 아일랜드와 같은 데이터 키(`cards`)로 "repayment schedule" 문장. `_make_sg.py` 1줄 → `sg.json` 다시 만듦(바뀐 키 `cards` 하나뿐, 말 검사 통과). 원래 쪽 제목·설명(검색 값)은 그대로.
3. **싱가포르 "1 calculators"** — 계산기 1개인 분야 3쪽(생활 도구·투자·지원 제도). 아일랜드와 같은 `cat_n_forms`·`cnt_calcs_forms` 2줄 → "1 calculator". `_make_sg.py` → `sg.json`(바뀐 키 그 둘뿐).
4. **아르헨티나 분야 쪽 숫자 칸 "0 en preparación"** — 숫자 칸 셋째 줄은 다른 나라에서 '0 가입'(es "0 registro", us "0 sign-ups") 뜻인데 아르헨티나만 '준비 중'으로 들어가 "0 준비 중"으로 읽혔음(18쪽). `_make_arg.py` 1줄 → "registro"(스페인 쪽과 같은 말, 아르헨티나에서도 같은 낱말). 바뀐 키 그 하나뿐.
- 화면 파일 버전 `ASSET_V`: `20261223i` → `20261223j` (한 번만, `build/redesign/rdlib.py`).

## 1. 처음부터 새로 만들기 (배포 설정 그대로)
- `.github/workflows/pages.yml` 에서 스크립트를 다시 만듦(`/home/claude/rv6/gen.py` → `/home/claude/rv8/base.sh` 97단계 + `rest.sh` 4단계: 새 디자인 → **새 디자인 쪽 유사도 단계(두 번째 유사도 단계)** → 검색 제외 쪽 광고 빼기 → 사이트맵 정리). 유사도 자료는 `origin/data-sim` 의 `sim.json`(원격과 같은 커밋 확인, 지난번과 바이트까지 같음). 다른 데이터 브랜치도 원격과 같음(지진만 원격이 새것 — 비교를 깨끗하게 하려고 받지 않음).
- 보통 복사만 씀(링크 복사 안 씀), `flock /tmp/rd_build.lock` 으로 감쌈. 고친 것 반영 때문에 세 번 만들었고 마지막 빌드가 `/home/claude/_site_final8`. **세 번 모두 101단계 끝 코드 0.**
- 바탕 97단계 기록은 지난번(최종 검토 7)과 같음 — 다른 줄은 덮어쓴 파일 수(새 카드 그림 128장), 지진·오로라 자료 시각뿐.
- 새 디자인 단계 숫자: ar 꾸민 쪽 270·분야 17·새 주소 18, arg 45·17·10, sg 22·18·11, ie 22·18·11. 나머지 22개 나라 숫자는 지난번과 같음.
- 두 번째 유사도 단계 "kept 9233 held 6044", 광고 빼기 10,083곳, 사이트맵 정리 17줄.
- 빌드가 다시 쓴 `build/new_pages.json` 은 원래대로 되돌림, 저장소 안 임시 유사도 파일은 지움(사본 `/home/claude/rv8/sim.json`).

## 2. 언어
검사 방법: 네 나라에서 새 디자인이 들어간·새로 생긴 쪽 전부(ar 293·arg 68·sg 46·ie 46)의 보이는 글과 그림 설명·단추 이름·안내 글·공유 문구 속성을 뽑아, 바탕(새 디자인 앞) 같은 쪽에 없던 낱말만 모아 봄. 그리고 실제 사이트 주소로 띄워 별점 칸·최근 쓴 계산기 띠·입력값 되살림 알림·공유 단추·꼬리말을 직접 읽음.
- **한글 0** (네 나라 모두, 화면·속성 모두).
- **사우디(현대 표준 아랍어)**: 새로 생긴 라틴 낱말은 상표(Chrome·Safari·Edge·Dock·X·Hong Life), 공식 주소 이름 my.gov.sa, 단위·공식 이름(BMI·MBTI·DMS·Zeller 등, 원래 쪽 설명에서 옮겨온 것)뿐. 틀 글자 122개·시험 글자 모두 읽어 봄 — 맞음. 복수형: "1 أداة / 2 أداتان / 3·5·6·7·9·10 أدوات / 11·29·44·55·68 أداة"(아랍어 규칙대로). 숫자는 서양 숫자(12,000). 별점 칸 «هل أفادتك هذه الأداة؟», 최근 띠 «آخر الأدوات المستخدمة», 되살림 알림 «استرجعنا آخر القيم التي أدخلتها · مسح», 공유 «واتساب / X (تويتر) / تيليجرام / نسخ الرابط», 꼬리말 아랍어. 쪽 표시 `lang="ar" dir="rtl"`(293쪽), 분야 앱 설명서 `"dir": "rtl"`.
- **싱가포르(영국식 철자)**: 미국식 철자 검사 → 고친 것 2 뒤 0. "Check out this calculator:"(공유 문구)는 철자 문제가 아니고 싱가포르에서 흔한 말이라 그대로. 별점 "Was this tool helpful?", 최근 띠 "Recently used", 공유 왓츠앱 → 텔레그램 → 페이스북 → 링크 복사. `lang="en-SG"`(정부 지원 안내 1쪽은 원래 `en`, 검색 값이라 그대로).
- **아일랜드(영국식 철자)**: 미국식 철자 0. 공유 왓츠앱 → 페이스북 → X → 링크 복사, 공유 문구 "Have a look at this calculator:". `lang="en-IE"`(안내 1쪽 원래 `en`).
- **아르헨티나(vos 말투)**: 새 틀 글자 전부 vos(Cargá·Mirá·Tocá·Guardala·Elegí·querés…), 스페인·멕시코 낱말 0(걸린 "móvil"은 공식 이름 "Salario mínimo vital y móvil", "calcula·alquila·busca"는 3인칭 문장). 별점 «¿Te sirvió esta calculadora?», 최근 띠 "Usadas hace poco", 되살림 "Cargamos tus últimos datos · Borrar", 공유 왓츠앱 → 페이스북 → X → 텔레그램 → "Copiar link". 고친 것 4 뒤 "1 calculadora / 5 calculadoras", "0 registro". `lang="es-AR"`(68쪽 모두). `es-AR` 글 묶음(`app.js`)은 `<html lang="es-AR">` 쪽에서만 쓰임 — 아르헨티나 폴더 밖에 그런 쪽 0.
- 그림 설명 글: 네 나라 카드 그림 892개(ar 474·arg 224·sg 101·ie 93) 모두 설명 있음, 그림 파일 모두 있음, 자기 나라 그림만 씀(ar-·arg-·sg-·ie-). 아랍어 설명에 라틴 낱말 0, 아르헨티나 설명에 스페인식 낱말 0, 싱가포르·아일랜드 설명에 미국 철자 0. `card_images.json`·`card_alt.json` 은 네 나라 128개만 더해졌고 원래 968개 값 바뀐 것 0(파일 안 순서만 정렬됨).
- 남은 것(원래 쪽 본문, 이번에 손대지 않음 — 검색 값·유사도 값): 아르헨티나 일반 계산기 10쪽 본문·제목의 스페인식 말투(나라 보고서 그대로), 싱가포르 상환표 쪽 자체의 "Amortization" 제목, 풀기 창 안내 "Marcá a la derecha…"(휴대폰에서는 답안지가 아래에 있음 — 뜻은 통함).

## 3. 오른쪽→왼쪽이 다른 나라에 번지지 않는지
- 공용 화면 파일에 더해진 규칙은 모두 `html[dir=rtl]` 로 시작(`rd.css` 35줄, `rd-exam.css` 12줄). `rd.js` 는 `dir="rtl"` 일 때만 방향을 뒤집고(왼쪽→오른쪽 쪽은 계산식이 같음), 서양 숫자 지정은 페이지 언어가 `ar` 일 때만. 엔진(`rdlib.py`) 은 데이터에 `"dir": "rtl"`·`font_css` 가 있을 때만 움직임.
- **실제 계산된 화면 모양 비교**: 브라질 첫 화면·자동차 분야·실수령 계산기·풀기 창, 일본 첫 화면·인공지능 분야·풀기 창, 덴마크 첫 화면, 말레이시아 분야, 미국 세금 분야, 그리고 새 디자인 없는 아랍어 나라(아랍에미리트 `/ae/`·이집트 `/eg/`)를 지난 빌드(`_site_final7`)와 이번 빌드에서 390·1280 폭으로 띄워, 모든 요소의 여백·정렬·방향·글꼴·위치·크기 18가지 값을 비교 → **모두 같음**(풀기 창 시간 막대 너비 0.01px 만 다름 — 시간이 흐른 몫). 사진 비교에서 보인 차이는 늦게 뜨는 그림·시간에 따른 것뿐(사진 직접 봄).
- 사우디 쪽 직접 확인: 분야 줄 화살표(820px) 처음 왼쪽에 '앞으로' 화살표 → 누르면 끝까지 넘어가고 오른쪽에 '뒤로' 화살표, 서랍은 오른쪽에서 열림(460~820px, 390px 에서는 31~390px), 풀기 창 답한 수 "0 / 24" 바른 순서, 숫자 입력 칸 왼쪽→오른쪽.

## 4. 유사도·검색 노출
- `hl-sim-hold` 쪽: 지난번 5,301 → **6,044**(+743). 늘어난 743쪽은 **모두 새 디자인이 만든 쪽**이고 유사도 자료(`sim.json`, 남김 9,234·빼기 5,254)에 남김에도 빼기에도 없는 쪽(측정 전). 나눔: 네 나라 새 쪽 90(ar 22·arg 22·sg 23·ie 23) + 이미 올라간 22개 나라 새 쪽 653.
  - 이 653쪽은 이미 커밋·올라간 배포 설정(`0d1d2e6`, 새 디자인 뒤 유사도 단계)이 하는 일 — 최종 검토 7 의 선택지 2·3 이 반영된 상태라 지금 실제 사이트도 같음. 그 가운데 지난 빌드에서 검색에 열려 있던 522쪽(최종 검토 7 의 82 + 18개 나라 440)이 측정 전 보류로 바뀜. 사이트맵 3,564 → 3,042주소(−522), 그림 사이트맵 491 → 446.
- 네 나라 기존 쪽의 검색 제외 상태 바뀐 것 0, 사이트맵 주소 ar 22·arg 11·sg 7·ie 5 그대로(빠진 것·더한 것 0).
- 첫 화면 `/`: 보류·검색 제외 표시 없음, `sitemap.xml` 에 있음.
- 사이트맵 3개(`sitemap.xml` 3,042·`sitemap-images.xml` 446·`sitemap-naver.xml` 2,320): 검색 제외 주소 0, 중복 0, 없는 파일 0. `rss.xml` 93주소 중 검색 제외 0.
- 검색 제외 표시 두 번 든 쪽: 0(고친 것 1).
- 네 나라 새 디자인 쪽: 구조화 데이터 문법 오류 0, 사이트 안 링크 44,577개 깨진 것 0.

## 5. 시험
- `check_solve.py`, 나라 하나씩: 공개 목록(`ready.json`) 10개 나라 au·br·jp·us·cl·de·se·tr·pl·in + 네 나라 ar·sg·arg·ie **14번 모두 끝 코드 0, 어긋남 0**. 공개 목록 10개 나라 결과는 지난번(`/home/claude/rv7/cs_*.txt`)과 같음(브라우저 닫기 경고 줄 제외). 마지막 빌드에서 다시 돌려 첫 빌드 결과와도 같음. 기록 `/home/claude/rv8/cs_*.txt`.
- 네 나라 시험 첫 화면 모두 '준비 중' 형태, 공개 회차 0, `ready.json` 바뀐 것 없음:
  - 사우디 `/ar/category/study-and-exams.html`: 제목 «قدرات وتحصيلي: النسبة الموزونة والدرجة المطلوبة», 본문에 قدرات 15번·تحصيلي 16번, «قيد الإعداد» 5번.
  - 싱가포르 `/sg/category/psle-and-exams.html`: 제목 "PSLE & GCE O-Level past papers, SEAB", PSLE 9번·O-Level 7번, "in preparation" 4번.
  - 아르헨티나 `/arg/categoria/examenes-y-residencias.html`: 제목 "Examen Único (EU) residencias: …", "Examen Único" 5번·"(EU)" 5번, "en preparación" 3번.
  - 아일랜드 `/ie/category/leaving-cert-and-exams.html`: 제목 "Leaving Cert (LC) & Junior Cert (JC) past papers, marking schemes", Leaving Cert 12번·Junior Cert 5번, "in preparation" 4번.
  - 넷 다 측정 전 새 쪽이라 지금은 검색 보류.

## 6. 화면 (휴대폰 390 · 컴퓨터 1280, 마지막 빌드를 사이트 주소로 띄움)
- 나라마다 9쪽 × 2크기 = 72쪽: 첫 화면(두 번 — 최근 띠 확인용), 분야 2개, 계산기 2개, 시험 첫 화면, 공지 또는 질문, 풀기 창(합성 시험지로 실제 답안지까지 띄움).
- 화면보다 넓은 요소 0, 가로 스크롤 0, 페이지 오류 0, 사이트 안 404 0, 잘린 글 0, 쪽마다 제목 하나(풀기 창은 다른 나라처럼 제목 없음).
- 사진 `/home/claude/redesign_shots/final8/`(쪽별 전체·윗부분, 모음 `sheet_<나라>_<폭>.png`, 풀기 창 `sheet_solve390.png`, 서랍 `rtl_drawer_*.png`, 최근 띠 `recent_*.png`, 비교 `ltr_*`). 직접 봄 — 사우디는 머리글·분야 줄·숫자 칸·카드·3단계·사이드바·공유 줄이 거울처럼 뒤집혀 오른쪽부터 읽히고 잘림 없음. 아르헨티나 휴대폰 첫 화면 "Argen-tina" 줄 바꿈은 다른 나라와 같은 낱말 나눔.
- 화면 아래 영어 띠 "In South Korea? …"는 이 환경이 한국에서 접속한 것으로 보여 뜨는 기존 기능.

## 7. 이미 올라간 22개 나라 (`_site_final7` 과 전체 파일 비교 뒤 지움)
- 다른 파일 7,401개(네 나라 363개 제외 7,038개)를 나눔:
  - 버전 글자만: 6,348쪽(22개 나라 + 첫 화면).
  - 보류 표시만(버전 글자 함께): 653쪽 — 위 4장의 새 쪽. 머리에 보류 두 줄이 붙고, 원래 있던 검색 제외 줄이 있었으면 그 자리에서 빠지고, 광고 줄이 빠진 것 외 글자 차이 0(공백·이 세 줄을 빼고 비교해 같음 확인). 고친 것 1 로 뉴질랜드·나이지리아·남아공 37쪽은 검색 제외 줄 두 번 → 한 번.
  - 자료 시각만: 지진 지도 15쪽·오로라 11쪽.
  - 공용 파일: `assets/app.js`(아랍어·아르헨티나 글 묶음, 저장소 `overlay` 차이와 같은 9줄), `assets/hl-rate.js`(아랍어·아르헨티나 별점), `assets/rd/rd.css`·`rd.js`·`rd-exam.css`(오른쪽→왼쪽 규칙 — 저장소 파일과 바이트까지 같음), 검색 목록 `assets/search/{ar,arg,sg,ie}.json`, `sitemap.xml`·`sitemap-images.xml`(위 4장).
  - 그 밖 0. 새로 생긴 파일 292개는 네 나라 쪽 90 + 카드 그림 128 + 분야 앱 설명서 74, 없어진 파일 0.

## 8. 올릴 파일 (저장소 /home/claude/honglifecalc)
수정:
- `build/redesign/rdlib.py`(오른쪽→왼쪽·글꼴·아랍어 물음표 + 이번 `ASSET_V`), `build/redesign/patch_redesign.py`(아랍어 복수형 + 이번 고친 것 1)
- `build/redesign/assets/rd.css`, `build/redesign/assets/rd.js`, `build/redesign/assets/rd-exam.css`
- `build/redesign/card_images.json`, `build/redesign/card_alt.json`
- `build/ux/hl-rate.js`, `overlay/assets/app.js`
- `build/exams/arg/examen-unico-residencias.json`(메모), `build/exams/ie/leaving-cert-cao-points.json`(시험 이름 글자)
새 파일:
- `build/redesign/data/{ar,sg,arg,ie}.json`, `build/redesign/data/_make_{ar,sg,arg,ie}.py`
- `build/cards/scenes_{ar,sg,arg,ie}.py`, `build/cards/src/{ar,sg,arg,ie}-*.svg`(128개: ar 44·arg 35·ie 25·sg 24)
- `overlay/assets/cards/{ar,sg,arg,ie}-*.webp`(128개) — **꼭 필요**(없으면 카드 그림이 안 나옴)
- `build/exams/ar/tahsili.json`, `build/exams/ar/scfhs.json`, `build/exams/ie/leaving-certificate-sec.json`, `build/exams/ie/junior-cycle-sec.json`
- 보고서: `build/redesign/REPORT_{ar,sg,arg,ie}.md`, `build/redesign/REVIEW_FINAL8.md`
빼야 할 것: `build/__pycache__/`(바뀐 `.pyc` 2개), `build/exams/_backup/`·`_add/`·`_add2/`, `build/new_pages.json`(되돌려 둠 — 지금 바뀐 것 없음). 비밀 정보 든 파일 없음.

## 확인이 더 필요한 것 (배포를 막지는 않음)
- 네 나라 사이드바 공식 기관 주소(사우디 16곳·싱가포르 9곳·아르헨티나 5곳·아일랜드 7곳)는 이 환경에서 열리지 않아 한 번씩 눌러 확인 필요(나라 보고서와 같음).
- 새 쪽 743개가 다음 유사도 측정 전까지 검색 보류 — 규칙대로. 고친 것 1 덕분에 측정에서 5% 미만이 나오면 첫 화면이 보류인 나라의 새 쪽도 풀림.
- 최근 쓴 계산기 띠는 사이트 전체 기록이라 여러 나라를 오가면 다른 나라 계산기 이름이 섞임(기존 동작, 모든 나라 같음).

## 남겨 둔 폴더
- `/home/claude/_site_final8` = 이번 최종 빌드, `/home/claude/_site` = 깨끗한 바탕(건드리지 않음). `_site_final7` 은 비교를 마친 뒤 지움(지우라는 지시대로, 비교 목록 `/home/claude/rv8/cmp.json`·`cls*.json`). 스크립트·기록 `/home/claude/rv8/`.
