# 칠레(/cl/) 새 디자인 적용 보고 (2026-12-23)

올리지 않았음(커밋·푸시 안 함). 확인용 빌드 `/home/claude/_site_cl` 은 배포 설정과 같은 101단계(최종 검토 9 의 `/home/claude/rv9/wf.sh` 복사본 `/tmp/cl_work/wf.sh`, 유사도 두 번째 단계 포함)를 보통 복사로 처음부터 돌려 만들었고, 빌드와 검사를 모두 `flock /tmp/rd_build.lock` 안에서 했음(`/tmp/cl_work/build.sh`). 두 번 빌드(아래 정답 대조 1차 실패 고친 뒤 다시), 두 번 모두 101단계 끝 코드 0. 검사를 마친 뒤 빌드 폴더는 지웠음. `_site`·`_site_final9`·`_site_g2` 는 건드리지 않음. 빌드가 다시 쓴 `build/new_pages.json` 은 원래대로 되돌림.

## 1. 만든 것

### 나라 데이터 `build/redesign/data/cl.json`
- 만드는 스크립트 `build/redesign/data/_make_cl.py` (고칠 때 이 스크립트를 고쳐 다시 돌림). 끝에서 검사: 한글 0, 포르투갈어 0, 아르헨티나 말투(보스 말투 동사 — tenés·querés·podés·elegí·cargá·mirá·tocá 등, "acá", "plata") 0, 스페인·멕시코 낱말(coste, ordenador, vosotros, gasolina, nafta, añadir, coche, alquiler, hipoteca, IBI, aportación, festivo, puente, cuenta atrás, Introduce, autónomo, TAE·CAT·ITP, aguinaldo 등) 0 — 하나라도 남으면 멈춤. 글자 바꾸기(`src_sub`)의 바꾼 뒤 글자도 같은 검사.
- 말투: 칠레 기존 페이지와 같은 tú(중립 tú) — "Ingresa tus números", "Revisa el resultado", "Guárdala". 칠레 낱말: sueldo líquido, finiquito, feriado(공휴일·연차), bencina, arriendo, pie(계약금), dividendo(주택담보 상환액), gastos comunes, contribuciones, CAE, boleta, celular, guagua, AFP·Isapre·Fonasa(기존 페이지 글), UF·UTM.
- 숫자: 마침표 천 단위(1.200.000), 페소 기호 `$`, 날짜 일/월/연(02/12/2025), 소수점 쉼표.
- 주소: 분야 `/cl/categoria/<이름>.html`, 시험 `/cl/pruebas/…`, 풀기 창 `/cl/pruebas/responder.html`, 글쓰기 창 `/cl/pruebas/redaccion.html`, 공지 `/cl/novedades.html`, 질문 `/cl/preguntas-frecuentes.html`.
- 나라 전용 분야 9개(머리글 분야 줄): 일·급여(Trabajo y sueldo — 실수령·최저임금·초과근무·법정 상여·연차 정산·근속 퇴직금 6), 세금(Impuestos — 부가세 1), 정부 지원(Beneficios del Estado — 안내 1), 주거·임대(Vivienda y arriendo 1), 저축·노후(Ahorro y jubilación 4), 대출·빚·가계(Créditos, deudas y presupuesto 4), 자동차·연료(Auto y bencina 1), 생활 도구(Herramientas del día a día — 공휴일·지진 지도 2), 대입 시험(PAES y admisión).
- 공용 9개(사이드바 12칸): 주식·투자, 건강, 임신·아이, 수학, 과학, 기술, 단위, 게임, 인공지능 — 칠레 말 계산기가 없어 영어 모음 안내(지어낸 계산기 없음, 계산기 0개 분야는 검색 제외).
- 분야 넣기: 칠레 폴더의 계산기 20쪽 모두 개별 지정. 엔진이 /cl/ 폴더만 읽으므로 다른 나라 계산기 0(기존 칠레 첫 화면에 걸려 있던 스페인 자영업 계산기 링크 5개도 새 목록에는 없음). 새 쪽의 다른 폴더 링크는 공용 스타일 `/de/de.css`·앱 설치 파일 `/app/` 과 영어 모음뿐.
- 카드·목록 이름은 짧게, '계산기' 낱말 없이: "Sueldo líquido 2026: de bruto a líquido", "IVA 19 %: agregar o quitar", "Feriado proporcional del finiquito", "¿Arrendar o comprar?", "Gasto de bencina del viaje", "Sismos hoy: mapa en vivo" 등(`label_names`). 원래 문구가 스페인식이던 계산기 10쪽은 카드 글(`cards`)을 칠레 말로 새로 씀.
- 공유 단추(지시대로): 왓츠앱 → 페이스북 → X → 링크 복사("Copiar enlace", 복사 알림 "Enlace copiado").
- 안내 문구: 세무·법률·금융 안내(일·세금·지원·주거·저축·대출·주식 분야 — "국세청·노동청·연금 운용사·고용주·은행에 확인"), 의료 안내(건강·임신 분야).
- 사이드바 바로가기: 공식 기관 첫 화면만 — 국세청 sii.cl, 노동청 dt.gob.cl, 연금 감독청 spensiones.cl, 금융시장위원회 cmfchile.cl, 중앙은행 bcentral.cl, 통계청 ine.gob.cl, 대입 평가원 demre.cl. 이 환경에서는 열어 보지 못함 → 검토 때 한 번 눌러 확인 필요.
- 시즌 4개(지금 12~2월 = 연말·대입 시험·여름휴가: 시험 모음, 연차 정산, 공휴일, 법정 상여), 주제 탭 5개, 다음 단계 묶음 5개, 이번 주 소개 띠 = 대입 시험 정답표.
- 방문자 수·뉴스·다가오는 시험 날짜: 공식 자료가 없어 숨김(지어낸 숫자 없음). 분야 설명 글의 숫자는 기존 페이지에 이미 있는 값(부가세 19 %)만.

### 원래 계산기 쪽 낱말 고치기 (`src_sub`, 원본 파일은 빌드 때 바꿈)
칠레 폴더의 일반 계산기 10쪽은 스페인 원문 그대로였음(아르헨티나 쪽과 같은 틀). tú 명령형은 칠레에서도 맞으므로 그대로 두고 낱말만 바꿈:
- 임대·매매 쪽: Alquilar/alquiler → Arrendar/arriendo(제목·h1·설명·질문 포함), entrada → pie, tipo de interés hipoteca → tasa del crédito hipotecario, IBI·comunidad → contribuciones·gastos comunes, ITP/IVA·notaría → impuestos·gastos de notaría, "Cuota hipotecaria" → "Dividendo del crédito hipotecario", coste → costo.
- 연료비 쪽: gasolina → bencina(보이는 글만, 주소 `calculadora-gasto-gasolina.html` 은 그대로), Coste → Costo.
- 복리·목표 저축: aportación → aporte. 비상금: reunirlo → juntarlo, autónomo → independiente. 대출표: "CAT o TAE" → "CAE (carga anual equivalente)". 50/30/20: ingreso neto → ingreso líquido. 모든 쪽 "Introduce" → "Ingresa".
- 공휴일 2027 쪽: festivo → feriado, puentes → 주말 연휴 표현, cuenta atrás → cuenta regresiva, Añadir → Agregar, días laborables → días hábiles(제목·설명), 표에 붙어 있던 **영어 공휴일 이름 19개**("New Year's Day" 등) 지움(스페인어 공식 이름은 그대로).
- 다른 6쪽의 '함께 보기' 공휴일 설명 줄도 같은 칠레 말로. 지진 지도 쪽 영어 꼬리표 "USGS · live" → "USGS · en vivo".
- 칠레 전용 쪽(실수령·초과근무 등)의 "domingos y festivos" 는 노동청 법률 문구라 그대로 둠.

### 시험 — PAES (`build/exams/cl/paes.json`)
- 이미 공개 목록(`ready.json`, 공식 주소 연결 + 채점만)에 있던 시험. 이번에 **공식 정답표를 내가 다시 모두 대조**: 대학입시평가부(DEMRE) 정답표 PDF 11개(2023~2026 독해·수학1·수학2)를 직접 읽어 시험 파일의 정답·시범 문항(점수에 안 들어가는 문항)·삭제 문항과 하나씩 비교 → 10개 회차 모두 완전히 일치.
- **2023 수학2(M2) 회차를 새로 채움**: 원래 정답이 없어 '준비 중'이던 회차. 평가원 공식 주소(portaldemre.demre.cl)의 정답표(양식 193, 55문항, 보기 A~E)를 두 번 따로 읽어 일치 확인 → 정답 55개(시범 문항 5개 = 채점 제외), 원점수→PAES 점수표 0~50(51칸 = 55 − 시범 5), 대조 날짜 넣음. 이제 4개 연도 × 3과목 = 12회차 모두 공개.
- 회차 안의 보기 설명 칸(`options_note_local`) 3곳을 뺐음 — 같은 뜻의 `options: "ABCDE"` 가 이미 있고, 정답 대조 프로그램이 모르는 칸으로 멈췄기 때문(채점 영향 없음).
- 줄임말: 시험 첫 화면 제목 "PAES (ex PSU y PDT): clavijero DEMRE de CL, M1 y M2", h1 "PAES (ex PDT y PSU) con el clavijero oficial del DEMRE", 첫 줄에 CL·M1·M2·PDT·PSU. 목록 h1·설명과 회차 첫 줄에 정식 이름(Prueba de Acceso a la Educación Superior). 과목 줄 "Competencia Lectora (CL) / Matemática 1 (M1) / Matemática 2 (M2)".
- 쪽: 시험별 목록 `/cl/pruebas/paes/`, 연도마다 한 쪽(`2023.html`~`2026.html`, 각각 독해·수학1·수학2 세 묶음). 회차 제목 "PAES 2026: clavijero de Competencia Lectora, M1 y M2"(사이트 이름 앞 50자).
- 연도 표는 2023년부터만(PAES 는 2023학년도부터 — 그 앞 PSU·PDT 는 다른 시험이라 '준비 중'으로 보이면 거짓이 됨).
- 시범 문항·삭제 문항은 정답표에 "clave (no cuenta)", 결과 화면 이름 "Buenas / Malas / Omitidas". 점수 설명: PAES 점수(100~1.000)는 평가원이 표로 정한다는 것만, 지어낸 점수 없음.
- 시험지는 재게시 허락이 없어(비영리만 허용) 평가원 주소를 창 안에 띄우고 새 탭·옆에 띄우기 단추. 시험 날짜는 정답표 파일에 적힌 시행일만(사이드바 '날짜'). 다가오는 시험 날짜는 없음.

### 카드 그림
- `build/cards/scenes_cl.py` 새로 만듦(같은 생성기·규칙: 글자·숫자·얼굴 없음, 남보라·보라, 갈색·초록 없음, 장면마다 다름). 칠레 소품(이 파일 안에만): 눈 덮인 화산, 안데스 산줄기, 발파라이소 언덕의 색색 집, 연(볼란틴)과 꼬리, 코피우에 꽃(잎 없이 산호·분홍), 아라우카리아 나무(연보라), 지진계 기록 줄, 밀짚모자(추파야).
- 25장: 계산기 20쪽 전부 + 시험 목록 1 + 연도 쪽 4. 모두 8~14KB 웹피. 칠레 폴더 쪽이 20개뿐이라 30장에 못 미침(지어낸 쪽에 그림을 붙이지 않음).
- 모음 사진을 직접 보고 고친 것: 실수령 그림에서 언덕 집이 지갑과 겹치고 등산 열차 선이 어색하던 것(집을 줄여 오른쪽으로, 열차 뺌), 코피우에 꽃이 꼬리표처럼 보이던 것(종 모양 꽃으로 다시 그림). 모음 사진 `/home/claude/redesign_shots/cards_sheet_cl.png`.
- `card_images.json`·`card_alt.json`: 쓰기 직전에 다시 읽어 칠레 열쇠 25개씩만 더함(다른 열쇠 바뀐 것 0 확인). 그림 설명 글은 칠레 말(liquidación de sueldo, billetera, quitasol, chanchito, carro de supermercado, boleta, bomba de bencina, volantín, chupalla, lápiz pasta 등)로 그림과 하나씩 대조.

### 별점 칸·최근 쓴 계산기 띠 (공용 파일, 덧붙이기만)
- `build/ux/hl-rate.js`: 칠레 쪽(주소 `/cl/` + 페이지 언어 `es…`)에서 영어로 나오던 별점 글자를 칠레 말로("¿Te sirvió esta calculadora?", 별 단추 "1 estrella / 2 estrellas"). 줄 하나 더하고 고르는 줄 두 곳에 칠레 항목만 끼움. 문법 검사 통과. 실제 화면에서 확인.
- `overlay/assets/app.js`: 페이지 언어 `es-CL` 일 때 칠레 글자 묶음 — 스페인식 "Añadir a inicio"·"Hemos cargado…" 대신 "Agregar a inicio", "Cargamos tus últimos datos", 최근 띠 "Usadas hace poco"(첫 화면에서 확인).
- 지원 안내 쪽 언어 표시 `es` → `es-CL`(`lang_fix`) — 별점·최근 띠가 칠레 말로 나오게.

## 2. 공용 엔진에서 고친 것 (덧붙이기만, 칠레 데이터 칸이 있을 때만 동작)
`build/pages/gen_exams.py`
- `exam.year_min`: 이 해보다 앞 연도는 연도 줄·목록 표에서 뺌(칠레 2023). 칸이 없는 나라는 그대로.
- `exam.cad_nq`: 한 연도 쪽에 문항 수·보기 수·시행일이 다른 묶음이 여러 개일 때(독해 65·수학1 65·수학2 55문항, 수학2 일부 A~E) 묶음 머리의 문항 수와 '이 시험은' 칸의 문항·보기·날짜를 묶음마다 씀. 원래는 첫 묶음 값(65문항·4지선다)이 모든 묶음에 찍혔음. 칸이 없는 나라는 바이트까지 그대로.
- 같은 시간에 이탈리아 담당이 이 파일 근처를 고치고 있어, 고치기 바로 전에 다시 읽고 두 곳만 정확히 바꿈.
- `rdlib.py`·`patch_redesign.py`·화면 파일(`rd*.js|css`)·`check_solve.py` 는 고치지 않음.

## 3. 확인 (마지막 빌드 `/home/claude/_site_cl`, 지우기 전)
- 빌드: 101단계 끝 코드 0. 새 디자인 단계 "redesign cl: pages decorated 20, categories 17, exam rounds 12, new urls 16".
- **정답 대조** `python3 build/exams/check_solve.py /home/claude/_site_cl cl` → **끝 코드 0**, "자료 5개, 회차 15개, 문항 783개, 풀기 시험 84번(시간 끝 2·외국어 바꾸기 2) — 모두 일치"(연도 쪽 4개 × 3묶음 + 합성 문항 자체 시험). 1차 빌드에서는 위의 모르는 칸 때문에 3자료가 '어긋남'으로 나와 칸을 빼고 다시 빌드함. 끝의 브라우저 닫기 경고는 결과와 무관(다른 나라와 같음). 기록 `/tmp/cl_work/cs_cl.txt`.
- 휴대폰 390 · 컴퓨터 1280, 20쪽(첫 화면, 분야 4개(일·급여, 저축, 빈 분야 건강, 생활 도구), 계산기 8개(실수령·부가세·임대 매매·연료비·공휴일·지진 지도·지원 안내·대출표), 시험 첫 화면, 시험 목록, 2026·2025 회차, 풀기 창(2025 수학2 — 보기 A~E 확인), 공지, 질문): 화면보다 넓은 요소 0, 가로 스크롤 0, 잘린 제목·단추·검색 안내 0, 페이지 오류 0, 사이트 안 404 0, h1 하나(풀기 창은 다른 나라처럼 없음). 사진 `/home/claude/redesign_shots/cl/`(이름-m.png, 이름-pc.png). 모음·긴 사진을 직접 봄(전체 사진은 끝까지 내렸다 올려 찍음).
- 언어: 칠레 새 디자인 쪽 전체(보이는 글 + 그림 설명·검색 안내·단추 이름)에서 한글 0, 영어 화면 낱말 0(상표·기기 이름만), 스페인·아르헨티나 낱말 0(위 노동청 법률 문구 "festivos" 2곳은 원래 칠레 글).
- 별점 칸 "¿Te sirvió esta calculadora?"(계산기 6쪽 확인), 최근 띠 "Usadas hace poco".
- 계산: 12개 계산기(실수령·부가세·초과근무·법정 상여·연차 정산·근속 퇴직금·최저임금·임대 매매·복리·대출표·연료비·빚 갚기) — 원본(최종 검토 9 빌드)과 새 빌드에서 첫 화면 숫자, 값을 바꾼 뒤 새로 나온 숫자가 하나도 빠짐없이 같음.
- 검색 노출: 기존 칠레 21쪽 중 머리 값이 바뀐 것은 일부러 바꾼 6쪽뿐 — 임대 매매(제목·설명·h1 의 alquilar→arrendar), 연료비(제목·h1 의 gasolina→bencina, coste→costo), 복리(aportaciones→aportes), 비상금(설명 한 낱말), 공휴일(제목·설명·h1), 지원 안내(언어 표시 es→es-CL). 대표 주소·다른 언어 연결·검색 제외 표시 바뀐 것 0. 이 6쪽은 원래 검색 제외 또는 보류였던 쪽이 대부분(공휴일·지원 안내는 검색에 열린 쪽 — 낱말만 칠레 말로).
- 새 쪽 27개(분야 18, 시험 목록·연도 쪽 5, 풀기·글쓰기 창, 공지, 질문): 모두 유사도 단계가 '측정 전 보류'로 검색 제외(정해진 동작) → 사이트맵 칠레 주소 10 → 10, 빠진 주소 0, 다른 나라 사이트맵 변화 0. 구조화 데이터 문법 오류 0. 칠레 새 디자인 쪽 내부 링크 깨진 것 0.
- 다른 나라: 최종 검토 9 빌드와 비교해 다른 html 은 지진 지도 13쪽(빌드 시각 자료)과 같은 시간에 작업 중인 이탈리아·영국·이집트 폴더뿐. 루트 첫 화면 `/` 같음.

## 4. 남은 것
- 배포 때 같이 올릴 것: `build/redesign/data/cl.json`, `build/redesign/data/_make_cl.py`, `build/exams/cl/paes.json`, `build/pages/gen_exams.py`(두 곳), `build/cards/scenes_cl.py`, `build/cards/src/cl-*.svg`(25), `overlay/assets/cards/cl-*.webp`(25, **꼭 필요**), `build/redesign/card_images.json`·`card_alt.json`(칠레 열쇠), `build/ux/hl-rate.js`, `overlay/assets/app.js`, 이 보고서.
- 새 쪽 27개는 다음 유사도 측정 전까지 보류(검색 제외) — 정해진 규칙대로.
- PAES 겨울 시험(PAES de Invierno, 2023~2026년 7월)도 공식 정답표가 있다고 시험 파일 메모에 적혀 있음 — 이번에는 넣지 않음(대조 후 같은 파일에 회차로 더하면 '부' 이름으로 따로 쪽이 생김). PSU(~2020)·PDT(2021~2022)는 다른 시험 파일로 만들어야 함. 역사·과학 과목 정답표도 아직 없음.
- 시험 시간(분)은 공식 자료로 확인하지 못해 넣지 않음 → 풀기 창 시계는 시간 제한 없이 흐름.
- 사이드바 공식 기관 주소 7개는 이 환경에서 열어 보지 못함 → 한 번 눌러 확인 필요.
- 칠레 계산기 절반이 원래 검색 제외·보류라 첫 화면 '가장 많이 쓰는' 칸에는 검색에 열린 쪽만 나옴(엔진 규칙).
- 확인용 스크립트·기록: `/tmp/cl_work/`(build.sh, wf.sh, after.py, lang.py, render_cl.py, alt_cl.py, cs_cl.txt, after.txt).
