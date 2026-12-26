# 포르투갈(/pt/) 새 디자인 적용 보고 (2026-12-24)

올리지 않았음(커밋·푸시 안 함). 확인용 빌드 `/home/claude/_site_pt` 는 배포 설정과 같은 101단계(`/home/claude/rv10/wf.sh` 복사본 `/tmp/pt_work/wf.sh`)를 보통 복사로 처음부터 돌려 만들었고, 빌드와 정답 대조를 모두 `flock /tmp/rd_build.lock` 안에서 했음(`/tmp/pt_work/build.sh`). 두 번 빌드(제목 길이 고친 뒤 다시) — 두 번 모두 101단계 끝 코드 0. 검사를 마친 뒤 빌드 폴더는 지웠음. `_site`·`_site_final10`·`_site_g2` 는 건드리지 않음. 빌드가 다시 쓰는 `build/new_pages.json` 은 빌드 시작 때 상태로 되돌려 둠(그 파일은 내가 시작하기 전부터 다른 담당 작업으로 바뀌어 있던 상태 그대로).

## 0. 페이지 언어 표시 조사 (pt-BR 문제)
- `/pt/` 폴더 134쪽 중 119쪽은 이미 `lang="pt-PT"`(포르투갈 계산기), 15쪽이 `lang="pt-BR"`: 첫 화면 `/pt/` 와 지능 검사·성격 검사·사주·한국 이름·체질량·나이·출산 예정일·대출·퍼센트·분수·제곱근·공학 계산기·일반 계산기 14쪽.
- 이 14쪽은 **본문이 브라질 포르투갈어**(헤알 표시, "Bancos brasileiros", "você", "bebês", "ultrassom" 등)이고, 다른 언어 쪽들과 다른 언어 연결로 `pt-BR` 이라고 이어져 있음(9쪽이 각각 22쪽에서 `pt-BR` 로 가리켜짐). 그래서 **새 디자인에서 뺌**(`exclude`) — 원래 모습·언어 표시 그대로, 포르투갈 분야 목록에도 넣지 않음. 같은 이유로 헤알·브라질 세금(IOF) 기준인 환율 쪽 `conversor-moedas.html` 도 뺌.
- 첫 화면 `/pt/` 는 언어별 첫 화면 묶음(영어·스페인어·인도네시아어·중국어·힌디어·아랍어·프랑스어·포르투갈어·러시아어·한국어)에서 `hreflang="pt-BR"` 로 걸려 있음. **나라 묶음(브라질 첫 화면이 든 묶음)에는 포르투갈이 아예 없고, 사이트 전체에서 `/br/` 와 `/pt/` 를 같은 묶음에 함께 가진 쪽은 0개**(모든 쪽을 훑어 확인), `pt-PT` 다른 언어 연결도 0개.
  - 그래서 첫 화면의 `<html lang>` 만 `pt-PT` 로, 공유 미리보기 지역 표시 `og:locale` 을 `pt_PT` 로 바꿈(빌드 단계 `src_sub`). 다른 언어 연결 값은 하나도 바꾸지 않음 → 브라질과 겹치는 연결 없음, 안전.
  - **남은 결정**: 언어 묶음 11쪽의 `/pt/` 표시 `pt-BR` 은 틀린 값(내용은 포르투갈). 고치려면 다른 나라 첫 화면 11쪽 + 계산기 쪽들의 머리를 바꿔야 해서 이번에는 하지 않음. 권하는 고침: 언어 묶음에서 `/pt/` 를 `pt-PT`(또는 `pt`)로, 나라 묶음에 `/pt/` 를 `pt-PT` 로 추가.

## 1. 만든 것

### 나라 데이터 `build/redesign/data/pt.json`
- 만드는 스크립트 `build/redesign/data/_make_pt.py`(칠레 파일과 같은 키를 갖는지, 한글·브라질 낱말·스페인어 낱말이 남았는지 검사하고 남으면 멈춤 — 막는 낱말: você·celular·ônibus·tela·cadastro·baixar·planilha·aposentadoria·vestibular·gabarito·compartilhar·salvar·buscar·contato·link·questões 등).
- 화면 글자 전부 유럽 포르투갈어(존칭 3인칭, "você" 0): 휴대폰 "telemóvel", 화면 "ecrã", 가입 "registo", 공유 "Partilhar", 링크 복사 "Copiar ligação", 저장 "Guardar", 검색 "Pesquisar", 앱 "Instalar app", 시험 문항 "itens", 정답 "chave", 연금 "reforma", 기관 이름 IRS·IVA·IMT·IMI·Segurança Social·subsídio de Natal·recibos verdes.
- 주소: 분야 `/pt/categoria/<이름>.html`, 시험 `/pt/exames/…`, 풀기 창 `/pt/exames/corrigir.html`, 글쓰기 창 `/pt/exames/escrever-texto.html`, 공지 `/pt/novidades.html`, 질문 `/pt/perguntas-frequentes.html`.
- 숫자: 천 단위 띄어쓰기(1 450 € 꼴, 기존 쪽과 같음), 소수점 쉼표, 날짜 일/월.
- 나라 전용 분야 9개: 일·급여(실수령·성탄 수당·최저임금), 세금(IRS·청년 IRS·부가세·부동산 취득세), 수당(실업·육아·국가 지원), 집·주택담보(대출 상환액·재산세), 저축·연금(정기예금·복리·목표·비상금·노후), 빚·가계부, 프리랜서 영수증(recibos verdes), 생활 도구(날짜·전기·연료), 시험·진학. 공용 9개(주식·건강·임신·수학·과학·기술·단위·게임·인공지능)는 포르투갈 계산기가 없어 영어 모음 안내(검색 제외, 지어낸 계산기 없음).
- 분야 넣기: 개별 지정 30쪽 + 폴더 규칙 9줄. 금액별 표(급여 36쪽·실업 수당·취득세·재산세·대출·예금·영수증 예시)는 '예시'로. 실제로 꾸민 포르투갈 쪽 118, 분야 17 + 시험 첫 화면. 다른 나라 계산기 링크 0(엔진이 `/pt/` 만 읽음, 브라질 14쪽 제외).
- 카드·목록 이름은 짧게, '계산기' 낱말 없이(예: "IRS 2026: pagar ou receber", "Prestação do crédito habitação").
- 공유 순서: 왓츠앱 → 페이스북 → X → 링크 복사(지시대로, 화면 확인).
- 안내 문구: 세무·법률·재무 안내(일·세금·수당·집·저축·빚·영수증·투자 분야 — 재무 포털·사회보장청·고용주·은행에 확인), 의료 안내(건강·임신 분야).
- 사이드바 공식 기관 바로가기: 첫 화면 주소만 — portaldasfinancas.gov.pt, seg-social.pt, bportugal.pt, ine.pt, gov.pt, dge.mec.pt, iave.pt. 이 환경에서 직접 눌러 보지는 못함.
- 시즌 4개(지금 12~2월 = 성탄 수당·최저임금·IRS), 주제 탭 6개, 다음 단계 묶음 7개, 이번 주 소개 띠 = 국가 시험 포르투갈어(639). 방문자 수·뉴스·다가오는 시험 날짜는 공식 자료가 없어 숨김.
- 기존 쪽 꼬리말의 브라질 낱말 "Contato"·"Termos de uso" → "Contacto"·"Termos de utilização"(`footer_sub`).

### 옛 쪽의 브라질 낱말 고치기 (`src_sub`, 빌드 때 원본에 적용)
- 첫 화면 `/pt/`: 제목·설명·공유 미리보기가 지능 검사·사주·임신·대출(위 브라질 쪽)을 내세우고 있어 포르투갈 도구로 바꿈 — 제목 "Salário líquido, IRS 2026, IMT e crédito habitação em Portugal | Hong Life"(스페인 첫 화면과 같은 처리). '모든 계산기' 목록에서 브라질 쪽만 든 묶음 4개(대출·건강·임신·수학)를 빼고, 묶음 이름의 브라질 말("Benefícios do governo", "Imóveis e financiamento", "Poupança e previdência", "Negócios e renda extra", "Provas e vestibular")을 포르투갈 분야 이름으로. 첫 화면 h1("Calculadoras online grátis")은 그대로.
- 복리 쪽: "aportes mensais" → "entregas mensais", "Simule quanto seu dinheiro rende" → "Simule quanto rende o seu dinheiro"(제목·설명 포함).
- 청년 IRS 설명(다른 6쪽 링크 글에도 복사됨) "Digite o seu salário" → "Introduza o seu salário"; 실업 수당 7쪽 "Confira o exemplo" → "Veja o exemplo"; "Informe seus gastos / sua renda / a potência / a distância / um valor" → "Indique …"; 저축 목표 "o que você já tem" → "o que já tem"; 물가 "quanto seu dinheiro vai valer de verdade" → "quanto vai valer realmente o seu dinheiro".
- 급여 37쪽·주택담보 쪽에서 브라질 대출 계산기(헤알)로 가던 링크 → 포르투갈 주택담보·빚 갚기 쪽으로.
- 옛 '함께 보기' 묶음(제목 "Você também pode gostar", 브라질 쪽 링크)은 이 나라 쪽들에서 닫는 표시가 없어 엔진이 지우지 못하던 것 → 데이터 키 `rel_unclosed` 로 지움(다른 나라는 닫는 표시가 있어 원래 지워짐).
- 결과: 꾸민 포르투갈 쪽 전체의 보이는 글·속성 글에서 브라질 낱말 0(남은 "part-time" 은 포르투갈에서도 쓰는 말, "Os seus dados" 는 포르투갈 문법).

### 시험 분야
- `build/exams/pt/exames-nacionais.json` — **국가 시험 포르투갈어(639) 6회차를 IAVE 공식 채점 기준 문서와 하나씩 직접 대조**(이 환경 셸에서는 iave.pt 가 막혀 웹 읽기 도구로 읽음):
  - 2026 1차(판 1 CDCBADA / 판 2 BCADBCD) — 6월 IAVE 문서와 7월 EduQA(IAVE 를 이은 기관) 문서 둘 다 같음.
  - 2025 1차(DBCCBAD / ADBDCBC), 2024 1차(ABCBDCD / CADCBDC — 작업판·확정판 둘 다 같음), 2022 1차(CCBADBD / BDACCDB — 원래 파일에 정답이 없어 새로 채움, 두 번 읽어 같음), 2019 1차(DBCCD / CABDB, 2부 1~5번), 2018 특별 시기(CBABD, 판 구분 없음).
  - 기존 파일에 있던 정답 5회차는 공식 값과 모두 같음(스크립트가 같은지 확인하고 씀). 모든 회차 `key_checked: 2026-12-24`.
  - 판 1·판 2 를 풀기 창에서 고르게(`key_variants` 에 두 판 모두, 기본 판 1).
  - 글쓰기(3부): 공식 채점 항목 — 갈래·주제·짜임 각 10점 + 언어 14점(2019·2018 은 8·8·8·16), 80낱말 미만 0점, 범위 밖 낱말 하나에 1점 감점(최대 5점)을 모든 해에 대조해 넣음. 2026 은 비평문, 나머지는 의견문(공식 문서대로). 1부는 선택형·서술형이 섞여 문항마다 채점 기준이 달라 글쓰기 창에서 뺌.
  - 시험지 주소는 2026 판 1 하나만 검색으로 확인됨 → 그 해만 시험지 연결, 나머지 해는 답안 카드 + 공식 채점 기준 연결. 확인 안 된 2025 판 2 주소(한글 이름 칸)는 지움.
  - 원래 백업: `/tmp/pt_work/bak/`. 정리 스크립트 `/tmp/pt_work/fix_exam.py`.
- `build/exams/ready.json` 에 `"pt": {"exames-nacionais": "link"}` 추가(공식 주소 연결 + 채점만, 재게시 안 함).
- 검토용 폴더 `build/exams/_add/pt/exames-nacionais.json`(확인 날짜 없는 옛 회차 5개, 그중 2022 는 정답 없이 글쓰기만 공개되는 쪽을 하나 더 만들었음)은 본 파일에 모두 대조해 들어갔으므로 `/tmp/pt_work/bak/_add_pt_exames-nacionais.json` 으로 옮김(올리지 않는 폴더).
- 의사 국가시험 진입 시험(PNA): 공식 문제·정답 자료를 찾지 못해 '준비 중'(회색) 그대로.
- 줄임말: 시험 첫 화면 제목 "Exames nacionais (IAVE): Português 639 com chave oficial", h1 "Exames nacionais com a chave oficial do IAVE", 첫 줄에 정식 이름(Exames finais nacionais do ensino secundário)·IAVE·Português (639)·PNA. 시험 목록 h1 에 정식 이름. 회차 제목 "Exame nacional de Português (639) 2026, 1.ª fase: chave oficial"(사이트 이름 앞 65자 이하 — 모든 회차·목록 확인).
- 정답 대조 `python3 build/exams/check_solve.py /home/claude/_site_pt pt` → **끝 코드 0**, "자료 7개, 회차 9개, 문항 81개, 풀기 시험 81번(시간 끝 2·판 바꾸기 7), 글쓰기 6번 — 모두 일치"(두 빌드 모두). 기록 `/tmp/pt_work/cs_pt.txt`.

### 카드 그림
- `build/cards/scenes_pt.py` 새로 만듦(같은 생성기·규칙: 글자·숫자·얼굴 없음, 남보라·보라 계열, 갈색·초록 없음). 포르투갈 소품: 파란·흰 타일 판(아줄레주), 리스본 노면 전차, 범선(카라벨라), 강 위 현수교, 정어리, 제비, 물결무늬 보도(칼사다), 좁은 타일 집 줄.
- 47장(`overlay/assets/cards/pt-*.webp`, 8~14KB), 원본 `build/cards/src/pt-*.svg`, 모음 사진 `/home/claude/redesign_shots/cards_sheet_pt.png` — 직접 보고 고친 것: 빈 곳이 생기던 저울 2장(계산기·책으로), 털모자처럼 보이던 망토 그림 2장(학사모로), 물결에 가려지던 범선(크게).
- `card_images.json`·`card_alt.json` 은 쓰기 직전에 다시 읽어 포르투갈 키 47개만 더함(기존 값 바뀐 것 0 확인). 그림 설명 글은 유럽 포르투갈어("talão", "cronómetro", "elétrico", "capelo", "pasta de trabalho") — 브라질 낱말 검사 통과. 스크립트 `/tmp/pt_work/render_pt.py`, `/tmp/pt_work/alt_pt.py`.

## 2. 공용 파일에서 고친 것 (덧붙이기만)
- `build/redesign/assets/rd-exam.js` 3줄: 글쓰기 자기 채점에서 항목 이름 끝에 공식 배점 "(10)" 이 모두 있고 합이 만점이면 그 배점을 항목 최고점으로(전에는 만점을 항목 수로 똑같이 나눠 11·11·11·11 이었음). 그런 항목 이름은 포르투갈 시험에만 있음(모든 나라 시험 파일 확인) → 다른 나라 동작 같음.
- `build/redesign/rdlib.py`: `ASSET_V` `20261223k` → `20261224a`(위 화면 파일 때문, 한 번만).
- `build/redesign/patch_redesign.py` 3줄: 데이터 키 `rel_unclosed` 가 있는 나라만 닫는 표시 없는 옛 '함께 보기' 묶음을 지움(포르투갈만 씀).
- `build/ux/hl-rate.js`: `/pt/` 이면서 페이지 언어 `pt-PT` 일 때만 별점 글자 유럽 포르투갈어("Esta ferramenta foi útil?", 별 이름 "1 estrela / 2 estrelas"). 브라질 쪽·`/pt/` 안 브라질 쪽은 그대로(화면 확인).
- `overlay/assets/app.js` 2줄: 페이지 언어 `pt-pt` 일 때 최근 쓴 계산기 띠 "Usadas recentemente", 입력값 복원 알림 "Carregámos os últimos valores que introduziu". 같은 시간에 콜롬비아 담당이 같은 줄을 고치고 있어 다시 읽은 뒤 내 줄만 끼움(문법 검사 통과).
- `gen_exams.py`·`check_solve.py`·`rd.js`·`rd.css` 는 고치지 않음.

## 3. 확인 (마지막 빌드, 지우기 전)
- 빌드: 101단계 끝 코드 0. "redesign pt: pages decorated 118, categories 17, exam rounds 6, new urls 18".
- 다른 나라: `_site_final10` 과 모든 파일 비교 — 바뀐 것은 화면 파일 버전 글자뿐인 쪽, 지진 지도 13쪽(빌드 시각 자료), 공용 파일(`app.js`·`hl-rate.js`·`rd-exam.js`), 그림 사이트맵, 그리고 같은 시간에 작업 중인 캐나다·콜롬비아·폴란드·멕시코 폴더뿐. 루트 첫 화면 같음. 브라질(`/br/`) 화면 그대로(사진 확인).
- 검색 노출: 기존 포르투갈 134쪽 — 대표 주소·다른 언어 연결·검색 제외·보류 표시·h1 바뀐 것 0. 바뀐 것은 위에서 일부러 고친 것뿐: 첫 화면(제목·설명·공유 미리보기·`lang`), 복리 쪽(제목·설명), 청년 IRS·실업 수당 1 800 € 쪽(설명의 낱말 하나).
- 사이트맵: 주소 3,042 그대로(포르투갈 25 그대로) — 새 쪽 29개(분야·시험·공지·질문)는 모두 검색 제외 + 유사도 측정 전 보류(규칙대로, 다음 측정 뒤 열림). 그림 사이트맵 포르투갈 11 → 23. 세 사이트맵에 없는 쪽·검색 제외 쪽 0.
- 내부 링크: 꾸민 포르투갈 쪽 링크 15,096개 — 깨진 링크 0.
- 휴대폰 390 · 컴퓨터 1280, 22쪽(첫 화면, 분야 5개(빈 건강 분야 포함), 계산기 7개, 지원 안내, 시험 첫 화면, 목록, 회차 2026·2018, 풀기 창, 글쓰기 창, 공지, 질문, 비교용 브라질 첫 화면·제외한 지능 검사 쪽): 화면보다 넓은 요소 0, 가로 스크롤 0, 페이지 오류 0, 사이트 안 404 0, 잘린 글 0(제외한 브라질 쪽의 원래 검색 칸 하나뿐), h1 하나(풀기·글쓰기 창은 원래 없음). 사진 `/home/claude/redesign_shots/pt/`, `/home/claude/redesign_shots/pt/final/` — 직접 봄.
- 계산: 실수령·IRS·성탄 수당·주택담보·취득세·재산세·부가세·정기예금·영수증·복리·육아 수당·진학 점수 12개 — 첫 값을 바꾼 뒤 원본(최종 검토 10 빌드)에 새로 나온 숫자가 새 빌드에 모두 그대로 있음(빠진 것 0). 첫 화면에서 빠진 숫자는 지운 '함께 보기' 묶음 설명 글의 숫자뿐.
- 화면에 숨겨진 공유 단추(`share.js`, 새 디자인에서는 감춰짐)와 즐겨찾기 창 글자는 언어 앞 두 글자로 고르는 기존 공용 파일이라 브라질 낱말이 남아 있으나 새 디자인 쪽에서는 보이지 않음(화면 글 검사로 확인).

## 4. 남은 것
- 배포 때 같이 올릴 것: `build/redesign/data/pt.json`, `build/redesign/data/_make_pt.py`, `build/exams/pt/exames-nacionais.json`, `build/exams/ready.json`, `build/cards/scenes_pt.py`, `build/cards/src/pt-*.svg`(47), `overlay/assets/cards/pt-*.webp`(47, 꼭 필요), 바뀐 `build/redesign/card_images.json`·`card_alt.json`·`assets/rd-exam.js`·`rdlib.py`·`patch_redesign.py`, `build/ux/hl-rate.js`, `overlay/assets/app.js`, 이 보고서.
- 언어 묶음의 `/pt/` = `pt-BR` 표시 — 결정 필요(0장 참고).
- `/pt/` 안 브라질 포르투갈어 14쪽은 그대로(원래 디자인). 포르투갈어로 다시 쓰거나 `/br/` 로 옮길지 결정 필요. 첫 화면 목록에서는 빠짐.
- 수학 A(635) 등 다른 과목, 1차 외 2차 시험, 2017·2020·2021·2023 년은 '준비 중'(공식 문서 미대조). PNA 도 준비 중.
- 2026 외 해의 시험지 주소는 확인하지 못해 답안 카드로만 채점(공식 채점 기준 연결은 있음).
- 사이드바 공식 기관 주소는 이 환경에서 눌러 보지 못함.
- 확인용 스크립트·기록: `/tmp/pt_work/`(build.sh, wf.sh, wf.log, cs_pt.txt, after.py, after.txt, lang.py, brscan.py, calc.py, shots.py, fix_exam.py, render_pt.py, alt_pt.py, bak/).
