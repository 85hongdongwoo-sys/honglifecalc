# 아르헨티나(/arg/) 새 디자인 적용 보고 (2026-12-23)

올리지 않았음(푸시·커밋 안 함). 확인용 빌드 `/home/claude/_site_arg` = 원본 `/home/claude/_site` 의 보통 복사본(링크 복사 아님) + 카드 그림 + 별점 파일 + `app.js` 의 바뀐 줄 + 대만 꼬리말 고침 흉내 + 배포 순서와 같은 세 단계(새 디자인 → 검색 제외 쪽 광고 빼기 → 사이트맵 정리). `flock /tmp/rd_build.lock` 안에서 빌드함. 빌드 스크립트 `/tmp/arg_work/build.sh`. 검사를 모두 마친 뒤 이 폴더는 지웠음.

## 1. 만든 것

### 나라 데이터 `build/redesign/data/arg.json`
- 만드는 스크립트: `build/redesign/data/_make_arg.py` (고칠 때는 이 파일을 고쳐 다시 돌림). 끝에서 검사: 한글 0, 포르투갈어 0, 스페인·멕시코 낱말(coste, ordenador, vosotros, gasolina, añadir, coche, carro 등) 0, 화면 글의 반말 명령형(tú: Escribe·Toca·Elige·Mira·puedes·tienes 등) 0 — 걸리면 멈춤. 미국 파일의 시험 키, 브라질 파일의 화면 키가 모두 있는지도 확인.
- 말투: 기존 아르헨티나 페이지와 같은 리오델라플라타 스페인어 `vos` 말투(Calculá, Cargá, Tocá, Mirá, Guardala, Elegí, querés, tenés 등). 아르헨티나 낱말: 링크 "Copiar link", 펜 "Lapicera", 지우개 "Goma", 의자 "reposera", 가방 "valija", 버스 "colectivo", 휴일 "feriados", 연휴 "fines de semana largos", 연료는 "combustible"(멕시코식 gasolina 쓰지 않음). 페이지 언어 `es-AR`.
- 숫자: 천 단위 마침표(1.500.000), 날짜 일/월(엔진 기본), 풀기 창 점수 소수점 쉼표.
- 로고 `Hong Life Calculators`(기존 아르헨티나 페이지와 같음). 분야 쪽 제목은 "Trabajo y sueldo: herramientas 2026 | Hong Life Calculators" — '계산기' 낱말 없이. 개수 표시는 단수·복수 구분(1 calculadora / 5 calculadoras).
- 주소: 분야 `/arg/categoria/<이름>.html`, 시험 `/arg/examenes/`(풀기 `resolver.html`, 글쓰기 `redaccion.html`), 공지 `/arg/novedades.html`, 질문 `/arg/preguntas-frecuentes.html`.
- 나라 전용 분야 9개(머리글 분야 줄): 일·급여(실수령·보너스 SAC·휴가·해고 수당·최저임금 5), 세금(부가세 1), 국가 지원 ANSES(안내 1), 월세·집(월세 인상 ICL/IPC·ICL 오늘·UVA 오늘·월세냐 매매냐 4), 저축·연금(4), 물가·빚·가계(물가·빚 갚기·50/30/20·대출 표 4 + 월별 물가 자료 '예시' 탭), 자동차(연료비 1), 생활 도구(공휴일 2027 1), 시험·전공의 시험. 아르헨티나 자영업·투자 계산기가 없어 그 분야는 만들지 않음.
- 공용 9개(사이드바 12칸): 아르헨티나 폴더에 계산기가 없어 모두 영어 모음 안내(검색 제외, 지어낸 계산기 없음).
- 분야 넣기: 개별 지정 21개 + 폴더 규칙 2줄. 엔진이 `/arg/` 폴더만 읽으므로 기존 첫 화면에 섞여 있던 스페인(`/es/`) 계산기(유로로 된 자영업 보험료 등)는 새 분야·첫 화면에 0개.
- 월별 물가 쪽 26개(`inflacion-<달>-<해>.html`)는 '예시'로 분류 → 원래 검색 제외인 달 쪽은 엔진 규칙대로 목록에 안 나오고, 검색에 열린 2025년 11월 쪽과 2026 누적 쪽이 '달별 자료' 탭에 나옴.
- 목록 이름(`label_names`) 46쪽 모두 짧게, '계산기' 낱말 없이(예: "Aguinaldo (SAC) 2026", "Aumento del alquiler por ICL o IPC", "Gasto de combustible del viaje", "Inflación de mayo 2026").
- 카드 글(`cards`): 스페인식 반말 문장으로 된 일반 계산기 10쪽(복리·저축 목표·비상금·연금 저축·물가·빚·50/30/20·대출 표·월세냐 매매냐·연료비)과 공휴일 쪽(스페인식 "festivos·puentes·cuenta atrás")의 카드 소개·설명·✓ 두 줄을 vos 말투로 새로 씀.
- 국가 지원 안내 쪽(`/arg/benefits/`)은 본문이 아르헨티나 스페인어인데 언어 표시가 `es` 여서 `lang_fix` 로 `es-AR` (별점·최근 띠가 아르헨티나 말투로 나오게). 제목·설명·대표 주소 등 검색 값은 그대로.
- 공유 단추 순서(지시대로): 왓츠앱 → 페이스북 → X → 텔레그램 → 링크 복사(화면에서 확인).
- 안내 문구: 세무·법률·재무 안내(일·세금·지원·주거·저축·물가·투자 분야 — "ARCA·ANSES·고용주·은행에 확인"), 의료 안내(건강·임신 분야).
- 시즌 4개(12~2월 연말 SAC·휴가 / 3~5월 월세·물가 / 6~7월 6월 SAC / 8~11월 저축·UVA 대출·월세), 주제 탭 5개, 다음 단계 묶음 5개, 이번 주 소개 띠 = 월세 인상 계산기.
- 사이드바 바로가기: 공식 기관 첫 화면만 — ARCA(옛 AFIP) arca.gob.ar, ANSES anses.gob.ar, 정부 포털 argentina.gob.ar, 중앙은행 bcra.gob.ar, 통계청 indec.gob.ar. 이 환경에서는 열어 보지 못함(검토 때 한 번 눌러 확인).
- 방문자 수·뉴스·다가오는 시험 날짜: 자료가 없어 숨김(지어낸 숫자 없음).

### 시험 분야
- 공개한 시험 없음. 시험 첫 화면 `/arg/categoria/examenes-y-residencias.html` 은 덴마크·벨기에처럼 '준비 중'(en preparación) 형태: 분류 줄 '보건 전공의 과정'에 회색 시험 한 줄, 탭 2개(보건 전공의 과정 / 전체). 시험 관련 계산기가 없어 바로가기 줄·풀기 창 결과의 '점수 계산' 단추는 없음.
- **추가 요청(검색에 쓰는 짧은 이름) 반영**: 시험 이름을 "Examen Único (EU) de residencias · Medicina" 로 — 아르헨티나에서 실제로 쓰는 이름 'Examen Único'와 약칭 'EU'. 시험 첫 화면 제목 "Examen Único (EU) residencias: exámenes con respuestas | Hong Life Calculators", h1 "Examen Único (EU) de residencias con respuestas oficiales", 첫 문단에 정식 이름(보건부 'Examen Único de ingreso a residencias')과 2026년부터 바뀐 이름 'Examen Integrado'(시험 파일 메모의 공식 페이지 이름)를 함께 적음. 검색 칸 안내 "Buscar: Examen Único". 시험 목록·회차 쪽은 공개 회차가 없어 만들어지지 않아 해당 없음(공개되면 같은 이름이 제목·h1·첫 문단에 자동으로 들어감). CABA 시험(시 자체 Concurso)·UBA CBC 는 우리 시험 파일에 없는 시험이라 넣지 않음.
- 찾아본 것(2017~2026): 보건부 공식 페이지 `argentina.gob.ar` 의 정답 PDF는 이 환경에서 접속 차단·자동 읽기 금지라 못 엶. 공동 주관 부에노스아이레스시 사이트에 2024년 의학 Tema A 시험지(100문항·4지선다, 정답 없음)와 시 자체 2026 의학 시험 초안(BORRADOR, 정답 표시 있음, 확정 여부 불명)이 있었으나, 요약 도구로만 읽혀 정답을 글자 그대로 옮길 수 없고 공식 확정 정답과 대조할 수 없어 공개하지 않음. 이 내용을 시험 파일 `build/exams/arg/examen-unico-residencias.json` 의 `merge_notes_local` 에 메모로 남김(정답·`ready.json` 은 건드리지 않음).
- 풀기·글쓰기 창 글자 모두 vos 말투(Marcá, Corregilo, Tenés un examen a medias…), 점수 소수점 쉼표.

### 카드 그림
- `build/cards/scenes_arg.py` 새로 만듦(같은 생성기·규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음, 장면마다 다름). 아르헨티나 소재(이 파일 안에만): 마테 잔과 빨대(봄비야)·보온병, 오벨리스크, 하늘색·흰색 휘장(에스카라펠라), 5월의 태양(얼굴 없이 빛살만), 눈 덮인 안데스, 시내버스(콜렉티보), 반도네온, 포도송이(수확 축제), 알파호르.
- 35장: 계산기 21 + 지원 안내 1 + 물가 누적 1 + 2025년 11월 1 + 2026년 1~11월 11(달마다 다른 소재: 1월 바닷가, 2월 카니발, 3월 개학·포도 수확, 4월 가을, 5월 5월 혁명 태양·휘장, 6월 겨울·보너스 봉투, 7월 겨울 산·버스, 8월 어린이날 선물, 9월 봄꽃·학생의 날 책, 10월 어머니날 꽃, 11월 오벨리스크) + 시험 1(`exam:arg/examen-unico-residencias`). 모두 4~12KB 웹피.
- 모음 사진 `/home/claude/redesign_shots/cards_sheet_arg.png` 을 직접 보고 고친 것: 부가세 그림에서 알파호르가 공중에 떠 있던 것을 바닥으로 내리고 가격표 자리를 옮김.
- `card_images.json`·`card_alt.json` 은 쓰기 직전에 다시 읽어 아르헨티나 키 35개만 더함(쓰고 나서 기존 항목이 바뀌지 않았는지 검사). 그림 설명 글은 아르헨티나 스페인어(reposera, valija, colectivo, ticket, bombilla 등)로, 그림과 하나씩 대조.

### 공용 파일 (최소·덧붙이기만)
- `build/ux/hl-rate.js`: `/arg/` 이면서 페이지 언어가 스페인어일 때 별점 글을 vos 말투로("¿Te sirvió esta calculadora?", "Tocá otra estrella…", "Probá de nuevo…", 별 이름 "2 estrellas"). 같은 시간에 아랍어 담당이 `AR` 이라는 이름을 먼저 써서 내 변수는 `ESAR`. 고치기 직전에 다시 읽음, 다른 나라 줄 그대로.
- `overlay/assets/app.js`: 페이지 언어가 `es-AR` 일 때만 쓰는 글 묶음 두 개 추가 — 앱 설치·퍼가기 창("Agregar a inicio", "Tocá Compartir… y elegí…", "Pegá este código…")과 최근 띠("Usadas hace poco", 입력값 복원 알림 "Cargamos tus últimos datos"). 원래 스페인어 공용 묶음은 스페인식("Añadir", "Toca", "Hemos cargado")이라 아르헨티나 쪽에서는 바꿔 씀. 다른 스페인어 나라(es·mx·co·cl)는 그대로. 빌드에서는 `_site` 의 `app.js` 에 바뀐 줄들(RT 줄, ZT 줄+새 묶음, R 줄)을 끼워 넣음 — 배포 때는 overlay 파일 전체가 들어감.
- 엔진(`rdlib.py`, `patch_redesign.py`, `gen_exams.py`, `rd*.js|css`, `check_solve.py`)은 고치지 않음.

## 2. 확인 (`/home/claude/_site_arg`, 지우기 전)
- 빌드: `redesign arg: pages decorated 45, categories 17, exam rounds 0, new urls 10` — 오류 없음. 분야 18쪽(시험 첫 화면 포함), 풀기·글쓰기 창, 공지·질문.
- 휴대폰 390 · 컴퓨터 1280, 14쪽(첫 화면, 분야 3개(일·급여, 물가·빚, 빈 분야 건강), 계산기 3개(실수령·부가세·연료비), 지원 안내, 2026년 11월 물가, 시험 첫 화면, 풀기 창, 글쓰기 창, 공지, 질문): 화면보다 넓은 요소 0, 가로 스크롤 0, 페이지 오류 0, h1 하나(풀기·글쓰기 창은 다른 나라처럼 h1 없음). 사진 직접 봄: `/home/claude/redesign_shots/arg/`(이름-m.png, 이름-pc.png). 잘림 없음(휴대폰 첫 화면 제목 "Argen-tina" 줄 바꿈은 엔진 CSS 낱말 나눔, 다른 나라와 같음).
- 언어: 아르헨티나 새 디자인 쪽 전체에서 원본에 없던 낱말 379개를 모두 뽑아 봄 → 모두 리오델라플라타 스페인어, 영어는 상표·기기 이름(WhatsApp, Telegram, Chrome, Safari, iPhone, Dock 등)과 "JavaScript"뿐, 한국어 0, 스페인·멕시코 낱말 0.
- 실제 사이트 주소로 띄워(별점 칸은 로컬 주소에서는 한국어가 나오므로 사이트 주소로 흉내) 확인: 아르헨티나 쪽 별점 "¿Te sirvió esta calculadora?"·"2 estrellas", 최근 띠 "Usadas hace poco", 멕시코·스페인 쪽은 원래 글 그대로.
- 검색 노출: 기존 아르헨티나 46쪽 — 제목·설명·대표 주소·다른 언어 연결·검색 제외 표시·공유 미리보기·구조화 데이터·h1 바뀐 것 0.
- 사이트맵: 아르헨티나 주소 11개 그대로, 빠진 것 0. **새 쪽 22개는 모두 검색 제외** — 아르헨티나 첫 화면이 원래 유사도 보류(`noindex` + `hl-sim-hold`)라 새 쪽이 그 머리를 물려받음. 공통 지시(유사도 5% 규칙, 재기 전까지 보류 정상)대로 손대지 않음.
- 다른 나라: 최종 빌드 `_site_final7` 과 비교해 다른 곳은 아랍어(ar·ae, 동시 작업)와 원본 `_site` 가 최종 7 이전 상태라 생기는 미국·뉴질랜드·나이지리아·남아공 보류 표시 차이, 지진 자료 시각, sg·ie(다른 담당 작업으로 보임)뿐 — 아르헨티나 작업 때문에 바뀐 다른 나라 쪽 없음.
- **시험 정답 대조**: `python3 build/exams/check_solve.py /home/claude/_site_arg arg` → **끝 코드 0**, "자료 1개, 회차 3개, 문항 43개, 풀기 시험 48번(시간 끝 2·외국어 바꾸기 2), 글쓰기 0번 — 모두 일치"(공개 회차가 없어 합성 문항 자체 시험). 끝날 때 브라우저 닫기 경고가 찍히지만 결과·끝 코드와 무관(다른 나라와 같음).

## 3. 남은 것
- 배포 때 같이 올릴 것: `build/redesign/data/arg.json`, `build/redesign/data/_make_arg.py`, `build/cards/scenes_arg.py`, `build/cards/src/arg-*.svg`(35), `overlay/assets/cards/arg-*.webp`(35, **꼭 필요**), 바뀐 `build/redesign/card_images.json`·`card_alt.json`, `build/ux/hl-rate.js`, `overlay/assets/app.js`, `build/exams/arg/examen-unico-residencias.json`(메모 한 줄), 이 보고서.
- 원래 페이지 본문 문제(이번에 고치지 않음 — 검색 노출·유사도 값을 건드리지 않으려고): 일반 계산기 10쪽(복리·저축 목표·비상금·연금 저축·물가·빚·50/30/20·대출 표·월세냐 매매냐·연료비)의 본문·제목이 스페인식 반말("Introduce", "puedes", "tienes", "Coste", "gasolina", "aportación", "entrada", "tipo de interés")이고, 공휴일 쪽은 "festivos·puentes·cuenta atrás". 새 디자인에서 카드 글은 vos 로 바꿨지만, 그 쪽 머리 카드의 제목(h1)·첫 줄·3단계의 입력 칸 이름은 본문에서 그대로 가져와 같은 말투가 남음. 페이지 생성 쪽에서 본문을 아르헨티나 말로 고치는 것을 권함.
- 아르헨티나 첫 화면 h1 은 원래 "Calculadoras para Argentina 2026" 그대로(엔진이 기존 h1 사용, 다른 나라와 같음).
- 시험: Examen Único 정답을 보건부 공식 PDF에서 글자 그대로 옮기고 대조 날짜를 넣은 뒤 `ready.json` 에 올리면 자동으로 공개됨(그때 `check_solve.py` 다시). 보건부 사이트를 브라우저로 열 수 있는 환경이 필요함.
- 사이드바 공식 기관 주소는 열어 보지 못함 → 검토 때 확인.
- 새 쪽 22개는 유사도 보류를 물려받아 검색 제외 — 다음 유사도 측정 뒤 결정.
- 확인용 스크립트: `/tmp/arg_work/`(빌드, 사진, 검색 값 비교, 카드 그림·설명, 실제 주소 흉내).
