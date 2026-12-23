# 최종 검토 10 — 영국(/uk/)·이집트(/eg/)·이탈리아(/it/)·칠레(/cl/) (2026-12-24)

올리기(커밋·푸시)는 하지 않음. 검토 대상: `REPORT_uk.md`·`REPORT_eg.md`·`REPORT_it.md`·`REPORT_cl.md`.

## 결론
**네 나라 모두 배포 가능.** 101단계 빌드 세 번 모두 끝 코드 0, 정답 대조 17개 나라 모두 끝 코드 0, 다른 나라 시험 쪽은 화면 파일 버전 글자만 바뀜, 사이트맵에 검색 제외·보류 쪽 0, 첫 화면(/) 열림. 이번 검토에서 작은 것 4개를 고쳤음(아래 2장).

## 1. 빌드
- 배포 설정(`.github/workflows/pages.yml`)의 실행 단계 101개를 그대로 뽑은 스크립트(`/home/claude/rv10/gen.py` → `wf.sh`, 두 번째 유사도 단계 포함). 유사도 자료는 `origin/data-sim` 갈래에서 새로 받음(`/home/claude/rv10/sim.json`, 지난 검토 것과 바이트까지 같음). 보통 복사, `flock /tmp/rd_build.lock` 안에서 → `/home/claude/_site_final10`.
- 세 번 빌드(첫 빌드 → 고친 것 반영 두 번), **세 번 모두 101단계 끝 코드 0**. 기록 `wf1.log`·`wf2.log`·`wf.log`.
- 나라별: "redesign uk: 173쪽 꾸밈, 분야 18, 시험 회차 4, 새 주소 20", "eg: 13, 16, 0, 9", "it: 362, 18, 2, 22", "cl: 20, 17, 12, 16".
- 유사도 단계 "kept 9233 held 6146"(지난번 6044 → +102 = 네 나라 새 쪽 102개), 광고 빼기 10,185곳(+102), 사이트맵 정리 17줄(같음).
- 빌드가 다시 쓴 `build/new_pages.json` 은 매번 원래대로 되돌림(지금 바뀐 것 없음).
- **`ASSET_V` 한 번 올림**: `20261223j` → `20261223k`(`rd-exam.js` 가 이탈리아 때문에 바뀜). `hl-rate.js`·`app.js` 는 원래 버전 글자를 쓰지 않는 파일(별점 `?v=1` 고정, `app.js` 는 글자 없음)이라 다른 나라 때와 같이 그대로.
- 다 본 뒤 중간 빌드는 지웠고 `/home/claude/_site_final9`·`/home/claude/_site` 는 그대로 둠.

## 2. 이번에 고친 것 (가장 작게)
1. `build/redesign/rdlib.py` — `ASSET_V` 올림(위).
2. `build/pages/gen_exams.py` 목록 쪽 칩: 칠레 PAES 목록에 첫 묶음 값 "65 preguntas · 4 alternativas" 가 찍혀 있었음(수학2 는 55문항, 2023~2025 수학2 는 보기 5개). `exam.cad_nq` 가 켜진 시험(칠레만)에서만 묶음 전체의 범위로 → **"55–65 preguntas · 4–5 alternativas"**. 다른 나라 바이트 영향 없음(아래 4장에서 확인).
3. `build/redesign/data/_make_uk.py` → `uk.json`: 회차 첫 줄이 "… 2022 Paper 1 paper and mark scheme (AQA)" 로 '페이퍼'가 겹침 → "… 2022 Paper 1: official question paper and mark scheme (AQA)". 바뀐 열쇠는 `exam.round_lead` 하나뿐(전후 비교).
4. `build/exams/uk/a-level-physics-aqa-7408.json`: 파일 단추가 "Question paper — Question paper (Paper 1)" 로 겹침 → 시험지 이름 칸 4곳을 "Paper 1/2" 로 → "Question paper — Paper 1". 정답·날짜 등 다른 값 그대로. 바뀐 결과물은 영국 회차 4쪽과 그 자료 4개뿐임을 빌드 비교로 확인.

## 3. 시험 정답 다시 대조 (공식 자료 직접 읽음)
- **영국 AQA A-level 물리 7408 Section B**: 공식 채점 기준 4개(filestore.aqa.org.uk, 2022·2023년 6월 Paper 1·2)를 직접 읽어 **100문항 모두 시험 파일과 일치**(2022 P1·P2·2023 P1 = 7~31번, 2023 P2 = 8~32번). 이용 조건 "재게시 불가" → 시험 파일 `rehost: false`, 빌드 안에 PDF 0개, 공식 주소 연결만. 정답 대조 프로그램이 실제 회차 풀기 창을 채점해 일치.
- **칠레 PAES**: 평가원 정답표 4개를 표본으로 직접 읽음 — 새로 넣은 **2023 수학2**(55문항, 시범 문항 2·17·31·36·45 = 점수 제외), 2024 수학2(시범 2·9·11·23·37), 2026 수학2(시범 29·31·32·39·41, 54번 삭제) — 정답·시범·삭제 모두 시험 파일과 일치. 연도 표는 2023년부터(그 앞 시험 이름이 다름 — 맞음).
- **이탈리아 Maturità 1차**: 교육부 공식 문제지 두 개(2023 특별 회차·보충 회차)를 직접 읽음 — 일곱 주제 이름이 시험 파일과 모두 같고 "최대 6시간" 도 같음. 글쓰기 창 시계 **6:00:00** 확인(엔진 기본 90분이 아님). 정답·점수표 없음(글쓰기만) — 맞음.
- **이집트**: 공개 회차 0, '준비 중' 형태(공식 파일 대조 불가 — 보고서대로). 정답 칸 비어 있음 확인.
- `check_solve.py` 를 나라 하나씩 17번(au·br·jp·us·cl·de·se·tr·pl·in·it·uk + ar·sg·arg·ie·eg) — **모두 끝 코드 0, "모두 일치"**. br 5,093·jp 2,217·us 1,230·de 603·tr 3,176·in 5,443문항은 최종 검토 9와 같은 결과 글. cl 783문항(15회차), uk 143, it 43(글쓰기 2). 고친 뒤 마지막 빌드에서 cl·uk 다시 → 끝 코드 0. 기록 `/home/claude/rv10/cs_*.txt`, `cs2_*.txt`, `cs3_uk.txt`.
- 줄임말: 영국 첫 화면 제목·h1·첫 문단에 GCSE·A-level·AQA와 정식 이름, 칠레 제목·h1·첫 줄에 PAES·CL·M1·M2·DEMRE(PSU·PDT 도), 이탈리아 Maturità + 정식 이름, 이집트 "الثانوية العامة" + 정식 이름. 회차 제목(사이트 이름 앞) 영국 61자, 칠레 52자, 이탈리아 58·62자, 목록 47~63자 — 모두 65자 이하.

## 4. 다른 나라 영향
- 최종 검토 9 빌드와 모든 파일 비교: 네 나라 밖에서 내용이 바뀐 것은 `ASSET_V` 글자를 빼면 **0** — 남은 차이는 실시간 지진 지도 13쪽(빌드 시각 자료), 공용 파일(`app.js`·`hl-rate.js`·`rd-exam.js`), 네 나라 검색 목록, 그림 사이트맵뿐.
- 그러므로 이탈리아·칠레의 `gen_exams.py` 변경(`year_min`·`cad_nq`·글쓰기 전용)과 이번 칩 고침은 브라질·일본·미국·독일·튀르키예·인도 등 **다른 나라 시험 쪽을 바꾸지 않음**.
- (빌드 도중 날짜가 24일로 넘어가 두 번째·세 번째 빌드에서는 '최근 고친 날' 글자와 튀르키예 시험 남은 날 수 등 날짜 글자만 바뀜 — 날짜를 맞춰 비교하면 위 고친 쪽 말고 차이 없음.)

## 5. 나라별 말 (새 디자인 쪽 전체, 원본에 없던 낱말 모두 뽑아 봄)
- **영국**(`en-GB`): 미국식 철자·낱말 찾기 → 0(나온 것은 구조화 데이터 형식 이름 "Organization", 투자 안내의 영국식 문구 "can fall as well as rise" 뿐). 아일랜드 낱말 0, 유로는 환율 도구 설명뿐. 별점 "Was this tool helpful?", 최근 띠 "Recently used", 공유 "WhatsApp / Facebook / X / Copy link", 단수·복수 정상.
- **이집트**(`ar-EG`, `dir="rtl"`): 사우디 낱말(리얄·자카트·왕국·جوال 등) 0. "التأمينات الاجتماعية" 는 이집트에서도 쓰는 말(사회보험)이라 맞음. 복수형 "13 أداة" 맞음. 별점 "هل أفادتك هذه الأداة؟", 최근 띠 "آخر الأدوات المستخدمة", 공유 왓츠앱·페이스북·텔레그램·링크 복사. 사우디(/ar/) 화면 그대로(오른쪽→왼쪽, 공유 순서 등).
- **이탈리아**(`it-IT`): 다른 언어 낱말 0(나온 것은 상표 "Hong Life Calculators", 이탈리아에서 쓰는 "Home"·"online", 원래 설명 글의 "half to even", "pour-over"). 별점 "Questo strumento ti è stato utile?", 최근 띠 "Usati di recente", 공유 "Copia link".
- **칠레**(`es-CL`): 보스 말투·스페인·멕시코·아르헨티나 낱말 찾기 → 화면 글 0(남은 "gasolina"·"alquilar"·"festivos" 는 주소·검색용 숨은 값뿐, "carro de supermercado"·"celular" 는 칠레 말). 별점 "¿Te sirvió esta calculadora?", 최근 띠 "Usadas hace poco", 공유 "Copiar enlace".
- 한글: 네 나라에서 늘어난 곳 0(이탈리아 몇 쪽은 원래 있던 언어 바꾸기 목록의 "한국어" 가 오히려 빠짐).
- 그림 설명: 네 나라 184개 모두 그 나라 말, 한글 0. `card_images.json`·`card_alt.json` 은 네 나라 열쇠 184개씩 더해졌을 뿐 기존 값 바뀐 것 0.

## 6. 칠레 옛 쪽 낱말 바꾸기(`src_sub`)
- 바뀐 칠레 21쪽: 구조화 데이터 문법 오류 0, 스크립트 글(새 디자인 네 나라 2,505개) 문법 검사 모두 통과(설정 자료 8개는 자료 형식으로 확인), 사라진 주소는 새 디자인이 원래 바꾸는 것(앱 설치 파일, 첫 화면의 스페인 자영업 링크 등)뿐 — 주소 `calculadora-gasto-gasolina.html` 그대로.
- 바뀐 제목 4개 모두 칠레 스페인어로 맞음: "¿Arrendar o comprar vivienda? – Calculadora comparativa", "Calculadora de gasto de bencina – Costo del viaje por persona", "… Ahorro con aportes mensuales", "Feriados 2027 en Chile – fines de semana largos". 공휴일 표는 영어 이름을 뺀 뒤에도 빈 칸·깨진 줄 없음(화면 확인).

## 7. 사이트맵·검색
- `sitemap.xml` 3,042(같음) · `sitemap-naver.xml` 2,320(같음) · `sitemap-images.xml` 446 → 518(검색에 열린 칠레·이집트·이탈리아·영국 기존 쪽에 새 카드 그림이 붙음).
- 세 사이트맵 모든 주소: 없는 쪽 0, 검색 제외 0, 보류 표시 0. 첫 화면(/) 검색 제외·보류 없음.
- 네 나라 새 쪽 102개(영국 28·칠레 27·이탈리아 26·이집트 21) 모두 검색 제외 + 보류 표시 — 유사도 측정 전 보류(규칙대로). 네 나라 기존 쪽 572개 중 검색 제외·보류 표시가 바뀐 쪽 0.

## 8. 화면
- 34쪽 × 390·1280(영국 8: 첫 화면·세금 분야·소득세·시험 분야·목록·2023 Paper 1·풀기 창·글쓰기 창 / 이집트 7: 첫 화면·급여 분야·부가세·급여세·시험 분야·빈 건강 분야·질문 / 이탈리아 7: 첫 화면·세금 분야·IRPEF·학교 분야·목록·보충 회차·글쓰기 창 / 칠레 10: 첫 화면·급여 분야·실수령·공휴일 2027·임대 매매·연료비·PAES 분야·목록·2025 회차·수학2 풀기 창 / 영향 확인 사우디·아르헨티나·독일 첫 화면). 화면보다 넓은 요소 0, 가로 스크롤 0, 잘린 글 0, 페이지 오류 0, 사이트 안 404 0, h1 하나(풀기·글쓰기 창은 원래 없음).
- 사진을 직접 봄(`/home/claude/rv10/s_uk390.png`·`s_eg390.png`·`s_it390.png`·`s_cl390.png`·`full1.png`·`fix2.png`, 원본 `/home/claude/redesign_shots/final10/`). 이집트는 머리글·분야 줄·카드·3단계·표·공유 줄 모두 오른쪽부터, 숫자 "1,140.00 ج.م" 정상. 칠레 수학2 풀기 창 "0 / 55", 영국 풀기 창 "0 / 25"·시계 1:59:58, 이탈리아 글쓰기 창 6:00:00.

## 9. 남은 것 (막지 않음)
- 영국 글쓰기 창 시계 1:30:00(엔진 기본값, 서술 부분 시간이 공식 자료에 따로 없음 — 보고서와 같음).
- '최근 쓴 계산기' 띠는 같은 기기에서 다른 나라 쪽을 본 적이 있으면 그 나라 쪽 이름도 보임(원래 있던 동작, 사용자 자신의 방문 기록). 나라별로 거르려면 `app.js` 한 줄 — 이번엔 손대지 않음.
- 네 나라 사이드바 공식 기관 주소는 이 환경에서 열리지 않아 직접 눌러 보지 못함(보고서들과 같음).
- 새 쪽 102개는 다음 유사도 측정 뒤 열림.
- 이집트 졸업 시험 정답, 이탈리아 정규 회차·공무원 시험, 영국 2024년 이후 채점 기준, 칠레 겨울 시험은 다음 일.

## 10. 올릴 파일
바뀐 것: `build/redesign/rdlib.py`, `build/pages/gen_exams.py`, `build/redesign/assets/rd-exam.js`, `build/ux/hl-rate.js`, `overlay/assets/app.js`, `build/redesign/card_images.json`, `build/redesign/card_alt.json`, `build/exams/ready.json`, `build/exams/cl/paes.json`, `build/exams/eg/thanaweya-amma.json`, `build/exams/it/maturita-prima-prova.json`.
새 것: `build/exams/uk/a-level-physics-aqa-7408.json`, `build/redesign/data/{uk,eg,it,cl}.json`, `build/redesign/data/_make_{uk,eg,it,cl}.py`, `build/cards/scenes_{uk,eg,it,cl}.py`, `build/cards/src/{uk,eg,it,cl}-*.svg`, `overlay/assets/cards/{uk,eg,it,cl}-*.webp`(184, 꼭 필요), `build/redesign/REPORT_{uk,eg,it,cl}.md`, 이 파일.
빼는 것: `__pycache__`(바뀐 `.pyc` 2개 포함), `build/exams/_backup/`, `_add/`, `_add2/`, `build/new_pages.json`.

검토 스크립트·기록: `/home/claude/rv10/`(gen.py, wf.sh, run.sh, cmp.py, cmp2.py, sm.py, lang.py, hang.py, srcsub.py, shots10.py, sheet.py, cs_*.txt).
