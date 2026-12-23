# 콜롬비아(/co/) 새 디자인 적용 보고 (2026-12-24)

올리지 않았음(커밋·푸시 안 함). 확인용 빌드 `/home/claude/_site_co` 는 최종 검토 10 의 101단계 스크립트(`/home/claude/rv10/wf.sh` 복사본 `/tmp/co_work/wf.sh`, 유사도 두 번째 단계 포함)를 보통 복사로 처음부터 돌려 만들었고, 빌드와 정답 대조를 `flock /tmp/rd_build.lock` 안에서 했음(`/tmp/co_work/build.sh`). 고친 것을 반영하려고 네 번 빌드(한 번은 잠금을 기다리다 내 쪽 시간 제한으로 중간에 멈춤 → 지우고 다시), 끝까지 돈 세 번 모두 101단계 끝 코드 0. 검사를 마친 뒤 빌드 폴더는 지웠음. 빌드가 다시 쓴 `build/new_pages.json` 은 매번 원래대로 되돌림(마지막에 바이트 비교로 확인). `_site`·`_site_final10`·`_site_g2` 는 건드리지 않음.

## 1. 만든 것

### 나라 데이터 `build/redesign/data/co.json`
- 만드는 스크립트 `build/redesign/data/_make_co.py`(칠레 것을 틀로). 끝에서 검사: 한글 0, 포르투갈어 0, 아르헨티나 보스 말투 0, 스페인·멕시코·칠레 낱말(coste, ordenador, vosotros, nafta, bencina, añadir, móvil, coche, alquiler, hipoteca, aportación, cuenta atrás, Introduce, autónomo, TAE·CAT·ITP, aguinaldo, finiquito, sueldo líquido, feriado, boleta, guagua, clavijero, PAES, planilla, Buenas/Malas/Omitidas, alternativas, días laborables 등) 0 — 하나라도 남으면 멈춤. 글자 바꾸기(`src_sub`)의 바꾼 뒤 글자도 같은 검사.
- 말투: 기존 콜롬비아 쪽과 같은 tú("Ingresa tus datos", "Mira el resultado", "Guárdala"). 콜롬비아 낱말: salario neto, liquidación, prima de servicios, cesantías, salario mínimo, arriendo, cuota inicial, crédito hipotecario, tasa E.A., EPS, UVT, DIAN, 4x1000(GMF), carro, gasolina, peajes, festivo·puente, celular, plata, desprendible de pago, marranito, esfero, tarjeta débito.
- 숫자: 마침표 천 단위(2.500.000), 페소 기호 `$`, 날짜 일/월, 소수점 쉼표.
- 주소: 분야 `/co/categoria/<이름>.html`, 시험 `/co/pruebas/…`, 풀기 창 `/co/pruebas/responder.html`, 글쓰기 창 `/co/pruebas/redaccion.html`, 공지 `/co/novedades.html`, 질문 `/co/preguntas-frecuentes.html`.
- 나라 전용 분야 9개: 일·급여(Trabajo y salario — 실수령·퇴직 정산·초과근무·해고 보상·출산 휴가 급여 5), 세금(Impuestos — 부가세·4x1000 2), 정부 지원(Ayudas del Estado 1), 주거·임대(Vivienda y arriendo 1), 저축·연금(Ahorro y pensión 4), 대출·빚·가계(Créditos, deudas y presupuesto 4), 자동차·연료(Carro y gasolina 1), 생활 도구(Herramientas del día a día — 공휴일·지진 지도 2), 시험(Pruebas Saber (ICFES)).
- 공용 9개(사이드바 12칸): 콜롬비아 말 계산기가 없어 영어 모음 안내(지어낸 계산기 없음).
- 분야 넣기: 콜롬비아 폴더 20쪽 모두 개별 지정. 다른 나라 계산기 0(새 쪽의 다른 폴더 링크는 공용 스타일 `/de/de.css`·앱 설치 `/app/`·영어 모음뿐).
- 카드·목록 이름은 짧게, '계산기' 낱말 없이(`label_names`): "Salario neto 2026: cuánto te queda", "Liquidación: cesantías, prima y vacaciones", "4x1000: cuánto pagas de GMF", "IVA 19 %: sumar o quitar", "¿Arrendar o comprar vivienda?", "Gasto de gasolina del viaje" 등. 스페인 원문이던 일반 계산기 7쪽은 카드 글(`cards`)을 콜롬비아 말로 새로 씀.
- 공유 단추(지시대로): 왓츠앱 → 페이스북 → X → 링크 복사("Copiar enlace", 알림 "Enlace copiado").
- 안내 문구: 세무·법률·금융 안내(일·세금·지원·주거·저축·대출·주식 분야 — 국세청·노동부·건강보험·연금 기금·고용주·은행에 확인), 의료 안내(건강·임신 분야).
- 사이드바 바로가기: 지시한 공식 기관 첫 화면만 — dian.gov.co, mintrabajo.gov.co, banrep.gov.co, dane.gov.co, icfes.gov.co, colpensiones.gov.co. 이 환경에서는 이 주소들이 막혀 있어 열어 보지 못함 → 검토 때 한 번 눌러 확인 필요.
- 시즌 4개(지금 12~2월 = 연말 상여·휴가·공휴일), 주제 탭 5개, 다음 단계 묶음 5개, 이번 주 소개 띠 = 시험 문제집 정답.
- 방문자 수·뉴스·다가오는 시험 날짜: 공식 자료가 없어 숨김. 분야 설명 글의 숫자는 기존 쪽에 이미 있는 값(부가세 19 %, 350 UVT)만.

### 원래 계산기 쪽 낱말 고치기 (`src_sub`)
기존 콜롬비아 전용 쪽은 이미 콜롬비아 말이라 그대로 두고, 스페인 원문 틀에서 온 낱말만 바꿈(gasolina·carro·festivo·puente 는 콜롬비아 말이라 그대로):
- 모든 일반 쪽 "Introduce" → "Ingresa", 꼬리말 "asesoramiento financiero" → "asesoría financiera".
- 복리: aportaciones/Aportación → aportes/Aporte(제목·설명 포함). 목표 저축: aportación → aporte. 비상금: autónomo → "trabajas como independiente". 대출표: préstamo → crédito.
- 임대·매매 쪽: 구조화 데이터 이름·결과 글에 남아 있던 Alquilar/alquilas → Arrendar/arriendas(화면 제목은 원래 "¿Arrendar…").
- 연료비: "Coste del combustible"·"el coste" → "Costo"·"el costo".
- 공휴일 2027: cuenta atrás → cuenta regresiva, Añadir → Agregar, días laborables → días hábiles(제목·설명·표·질문), planificador → planeador, 표 안의 **영어 공휴일 이름 18개** 지움(스페인어 공식 이름은 그대로). 다른 6쪽의 '함께 보기' 공휴일 설명 줄도 같게. 지진 지도 "USGS · live" → "USGS · en vivo".
- 첫 화면에 남는 '전체 계산기' 목록: "Vivienda e hipoteca" → "Vivienda y arriendo", "Alquilar o comprar vivienda?" → "¿Arrendar o comprar vivienda?", "Préstamos, inversión y jubilación" → "Créditos, inversión y pensión", "Auto" → "Carro".
- 참고: 공휴일 표의 "Día de la Virgen de Chiquinquirá"(2027-07-12)는 2026년 새로 생긴 국가 공휴일이 맞음(신문 보도로 확인) — 그대로 둠.

### 시험 — Saber 11 (`build/exams/co/saber-11.json`)
- 공개 목록 `build/exams/ready.json` 에 `"co": {"saber-11": "link"}` 추가(재게시 금지 저작권이라 공식 주소 연결 + 채점만). 쓰기 직전에 다시 읽어 콜롬비아 줄만 더함(같은 시간에 캐나다 담당이 넣은 줄 그대로).
- 시험 정답은 공개되지 않으므로 평가원(ICFES)이 낸 공식 **문제집(과거 출제 문항 모음) 정답표** 5묶음: 2026 수학 50문항, 2026 독해 49문항, 2025 과학 50문항, 2024 영어 시험1·시험2 각 25문항.
- **정답 대조**: 이 환경에서 평가원 주소를 직접 내려받을 수 없어, 공식 PDF 를 웹 읽기 도구로 두 번 따로 읽음 — 한 번은 문항 순서대로, 한 번은 보기 글자별 문항 번호로. 두 결과 모두 시험 파일 정답 224개와 **하나도 빠짐없이 일치**, 빠진 문항·삭제 문항 없음. 대조 날짜 `key_checked: 2026-12-24` 로 바꾸고 근거 칸(`key_checked_src`)을 넣음.
- 영어 보기 수: 시험1 1~5번 A~G, 6~23번 A~C, 24~25번 A~D / 시험2 1~3번 A~G, 4~19번 A~C, 20~25번 A~D → 회차 `options`·`options_per_item` 으로(풀기 창에서 확인). 정답 대조 프로그램이 모르는 칸이던 `options_note_local` 은 빼고 같은 내용을 `notes_local` 에.
- 파일 줄 이름 "Cuadernillo — Matemáticas, con la tabla de respuestas correctas al final" 꼴로(원래 이름이면 "Cuadernillo — Cuadernillo de preguntas…" 로 겹침).
- 쪽: 목록 `/co/pruebas/saber-11/`, 연도 쪽 `2026.html`(수학·독해), `2025.html`(과학), `2024.html`(영어 둘). 연도 = 문제집 판의 해(시험지 자체 연도 아님 — 첫 줄·설명에 "cuadernillo oficial de preguntas" 로 밝힘).
- 줄임말: 시험 첫 화면 제목 "Pruebas Saber 11 del ICFES: cuadernillos con respuestas", h1 "Pruebas Saber 11 del ICFES con las respuestas oficiales", 첫 줄에 ICFES·Saber 11·정식 이름(Examen de Estado de la educación media)·"Saber Pro y Saber TyT, en preparación". 목록 제목 "Saber 11 ICFES: cuadernillos oficiales 2024–2026 con respuestas", 목록 h1 에 정식 이름. 회차 제목 "Saber 11 2026: respuestas ICFES de Matemáticas y Lectura Crítica"(63자), 2025 52자, 2024 41자 — 모두 65자 이하.
- 결과 화면 이름 "Correctas / Incorrectas / Sin responder", 답 지도 칸 "clave B"(처음 "respuesta B" 는 휴대폰 칸에서 잘려 바꿈). 점수 설명: 실제 점수(0~500)는 통계 모형으로 계산된다는 것만, 지어낸 점수 없음. 시험 시간·날짜는 공식 자료가 없어 넣지 않음(시계는 제한 없이 흐름).

### 카드 그림
- `build/cards/scenes_co.py` 새로 만듦(글자·숫자·얼굴 없음, 남보라·보라, 갈색·초록 없음). 콜롬비아 소품(이 파일 안에만): 줄무늬 솜브레로 부엘티아오, 김 나는 커피 잔(틴토)과 원두, 왁스야자(연보라, 초록 없음), 색칠한 시골 버스(치바), 카틀레야 난초, 카르타헤나 발코니 집들, 와유 가방; 안데스 산줄기·지진계·표 문서는 칠레 함수를 가져다 씀.
- 24장: 계산기 20쪽 전부 + 시험 첫 그림 1 + 연도 쪽 3. 모두 7~15KB 웹피. 콜롬비아 폴더 쪽이 20개뿐이라 30장에 못 미침(칠레와 같은 사정 — 없는 쪽에 그림을 붙이지 않음).
- 모음 사진을 직접 보고 고친 것: 왁스야자 잎이 위로 솟아 빗자루처럼 보이고 위가 잘리던 것(아래로 처지게, 키 줄임), 난초 가운데 흰 점과 노란 곡선이 **얼굴처럼** 보이던 것(점·곡선 빼고 세로 줄 하나로), 솜브레로 꼭대기가 안 보이던 것(높은 꼭대기로 다시), 목표 저축의 뾰족한 산줄기가 어색하던 것(깃발 산으로). 모음 사진 `/home/claude/redesign_shots/cards_sheet_co.png`.
- `card_images.json`·`card_alt.json`: 쓰기 직전에 다시 읽어 콜롬비아 열쇠 24개씩만 더함(다른 열쇠 바뀐 것 0 확인). 그림 설명은 콜롬비아 말로 그림과 하나씩 대조.

### 별점 칸·최근 쓴 계산기 띠 (공용 파일, 덧붙이기만)
- `build/ux/hl-rate.js`: 콜롬비아 쪽(주소 `/co/` + 언어 `es…`)에서 영어로 나오던 별점 글자를 콜롬비아 말로("¿Te sirvió esta calculadora?", "1 estrella / 2 estrellas", 예시 "descargar el resultado en Excel"). 줄 하나 + 고르는 줄 두 곳에 콜롬비아 항목만.
- `overlay/assets/app.js`: 언어 `es-CO` 일 때 "Agregar a inicio", 최근 띠 "Usadas hace poco", 입력값 복원 "Cargamos tus últimos datos / Borrar"(스페인식 "Añadir"·"Hemos cargado" 대신). 실제 화면에서 셋 다 확인.
- 지원 안내 쪽 언어 표시 `es` → `es-CO`(`lang_fix`).
- 두 파일 모두 문법 검사 통과, 다른 나라 줄 그대로.

## 2. 공용 엔진에서 고친 것 (`build/pages/gen_exams.py`, 덧붙이기만, 콜롬비아 칸이 있을 때만 동작)
- `exam.cad_uniq`: 같은 이름 묶음("Inglés · Examen 1/2" → "Inglés")을 회차 제목·설명에 한 번만. 없으면 "Inglés y Inglés" 가 됨.
- `exam.list_all_cads`: 한 연도 쪽에 과목이 다른 묶음이 여럿일 때(2026 = 수학·독해) 시험 첫 화면 목록 줄·최근 문제집 칸·**과목 거르기**에 모든 묶음을. 원래는 첫 묶음만 들어가 '독해' 단추로 2026 이 걸러지지 않았음.
- `exam.t_ncad_1`: 묶음이 하나일 때 단수형("1 prueba", 전에는 "1 pruebas").
- 고치기 바로 전에 다시 읽고 정확히 그 줄만 바꿈. 칸이 없는 나라는 그대로 — 최종 검토 10 빌드와 비교해 칠레·브라질·미국·일본·튀르키예·인도·독일·이탈리아·영국·사우디·스페인·멕시코·아르헨티나 폴더 전체(html·자료 json)가 화면 파일 버전 글자와 지진 자료 시각을 빼면 **바이트까지 같음**.
- `rdlib.py`·`patch_redesign.py`·화면 파일·`check_solve.py`·`card_images` 엔진은 고치지 않음.

## 3. 확인 (마지막 빌드, 지우기 전)
- 빌드: 101단계 끝 코드 0. "redesign co: pages decorated 20, categories 17, exam rounds 5, new urls 15".
- **정답 대조** `python3 build/exams/check_solve.py /home/claude/_site_co co` → **끝 코드 0**, "자료 4개, 회차 8개, 문항 242개, 풀기 시험 63번(시간 끝 2·외국어 바꾸기 2) — 모두 일치". 기록 `/tmp/co_work/cs_co_final.txt`.
- 휴대폰 390 · 컴퓨터 1280, 22쪽(첫 화면, 분야 4개(일·급여, 세금, 빈 분야 건강, 생활 도구), 계산기 10개(실수령·부가세·임대 매매·연료비·공휴일·지진 지도·지원 안내·대출표·퇴직 정산·복리), 시험 첫 화면, 목록, 2026·2024 회차, 풀기 창(2024 영어 시험1 — 보기 A~G/A~C 확인), 공지, 질문): 화면보다 넓은 요소 0, 가로 스크롤 0, 잘린 제목·단추·검색 안내 0(처음 지원 안내 쪽 검색 안내가 잘려 예시 낱말을 줄임), 페이지 오류 0, 사이트 안 404 0, h1 하나(풀기 창은 원래 없음). 사진 `/home/claude/redesign_shots/co/`. 첫 화면·시험 첫 화면·회차·풀기 창·실수령 쪽을 직접 봄.
- 언어: 새 디자인 콜롬비아 쪽 전체(보이는 글 + 그림 설명·검색 안내·단추 이름)에서 한글 0, 새로 생긴 영어 화면 낱말 0, 다른 나라 낱말 0(남은 "planilla PILA" 는 콜롬비아 사회보험 신고서 이름이라 맞음).
- 계산: 12개 계산기(실수령·부가세·초과근무·퇴직 정산·해고 보상·출산 휴가·4x1000·임대 매매·복리·대출표·연료비·빚 갚기) — 최종 검토 10 빌드와 새 빌드에서 첫 화면 숫자, 값을 바꾼 뒤 숫자가 모두 같음. 하나 빠진 것은 퇴직 정산 쪽 옛 머리글 띠의 "SMMLV 2026 $1.750.905"(새 머리글로 바뀌며 빠짐 — 계산 결과가 아님, 다른 나라와 같은 엔진 동작).
- 검색 노출: 기존 콜롬비아 21쪽 중 머리 값이 바뀐 것은 일부러 바꾼 3쪽(복리 제목·설명 aportaciones→aportes, 공휴일 설명 cuenta regresiva·días hábiles, 지원 안내 언어 표시 es→es-CO)과 첫 화면 본문의 다른 언어 연결 속성 수(53→35, 머리의 연결 목록은 같음 — 옛 본문 나라 목록이 빠진 것, 다른 나라와 같음). 대표 주소·검색 제외 표시 바뀐 것 0. 사이트맵 콜롬비아 주소 12 → 12, 빠진 것 0, 다른 나라 변화 0. 구조화 데이터 문법 오류 0, 내부 링크 깨진 것 0.
- 새 쪽 26개(분야 18, 시험 목록·연도 쪽 4, 풀기·글쓰기 창, 공지, 질문): 모두 유사도 측정 전 보류(검색 제외) — 정해진 동작.

## 4. 남은 것
- 배포 때 같이 올릴 것: `build/redesign/data/co.json`, `build/redesign/data/_make_co.py`, `build/exams/co/saber-11.json`, `build/exams/ready.json`(co 줄), `build/pages/gen_exams.py`(세 곳), `build/cards/scenes_co.py`, `build/cards/src/co-*.svg`(24), `overlay/assets/cards/co-*.webp`(24, **꼭 필요**), `build/redesign/card_images.json`·`card_alt.json`(콜롬비아 열쇠), `build/ux/hl-rate.js`, `overlay/assets/app.js`, 이 보고서.
- 영어 시험1 문제집은 인쇄 번호가 어긋나 있음(3부 안내는 "7·8번"인데 인쇄된 번호는 6·7, 6번이 두 번, 8번 없음). 정답표는 1~25 순서라 답안지도 정답표 번호를 따름 — 시험 파일 `notes_local` 에 적어 둠. 화면에 안내 줄을 띄우는 칸은 엔진에 없음.
- 사회·시민(Sociales y Ciudadanas) 문제집, 2017~2023 판, Saber Pro·Saber TyT 는 없음('준비 중'·안내 글만).
- 정답은 웹 읽기 도구로 두 번 대조 — 사람이 공식 PDF 를 한 번 더 열어 보면 더 확실함.
- 사이드바 공식 기관 주소 6개는 이 환경에서 열리지 않아 눌러 보지 못함.
- 첫 화면 h1 이 휴대폰에서 "Co-lombia" 로 줄바꿈 하이픈이 들어감(원래 h1 글자를 검색 노출 때문에 그대로 둔 엔진 동작, 화면 글꼴 하이픈 설정).
- 소개 띠의 답안지 그림은 보기 A~E(엔진 공용 장식, Saber 11 은 A~D) — 손대지 않음.
- 확인용 스크립트·기록: `/tmp/co_work/`(build.sh, wf.sh, after_co.py, lang_co.py, render_co.py, alt_co.py, rb.py, cs_co_final.txt, after.txt, saber-11.json.before).
