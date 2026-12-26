# 최종 검토 11 — 캐나다(/ca/)·콜롬비아(/co/)·포르투갈(/pt/)·폴란드(/pl/) + 멕시코 공용 도구 3개 (2026-12-24)

올리기(커밋·푸시)는 하지 않음. 검토 대상: `REPORT_ca.md`·`REPORT_co.md`·`REPORT_pt.md`·`REPORT_pl.md`·`REPORT_mx_common1.md`.

## 결론
**다섯 묶음 모두 배포 가능.** 101단계 빌드 두 번 모두 끝 코드 0, 정답 대조 20개 나라 모두 끝 코드 0, 다른 나라 시험 쪽은 화면 파일 버전 글자만 바뀜, 사이트맵에 검색 제외·보류 쪽 0. 이번 검토에서 작은 것 5개를 고쳤음(2장).

## 1. 빌드
- 배포 설정(`.github/workflows/pages.yml`, 유사도 측정기 바뀐 뒤의 최신)의 실행 단계 101개를 다시 뽑음(`/home/claude/rv11/gen.py` → `wf.sh`, 두 번째 유사도 단계 포함). 유사도 자료는 `origin/data-sim` 갈래에서 새로 받음(`/home/claude/rv11/sim.json`, 지난 검토 것과 바이트까지 같음). 보통 복사, `flock /tmp/rd_build.lock` 안에서.
- 첫 빌드 `/home/claude/_site_final11` → 고친 것 반영해 다시 빌드 → 그것을 `_site_final11` 로 바꿔 둠. **두 번 모두 101단계 끝 코드 0**(`wf.log`·`wf2.log`). `_site_final10` 은 비교를 마친 뒤 지웠음, `_site` 는 손대지 않음.
- 나라별: "ca 167쪽 꾸밈·분야 18·시험 회차 5·새 주소 19", "co 20·17·5·15", "pl 365·18·13·30", "pt 118·17·6·18", "mx 144·18·0·15".
- 유사도 단계: 첫 단계 보류 13,550 → 13,553(멕시코 새 3쪽), 두 번째 6,146 → 6,268(+122). 늘어난 122쪽을 하나씩 대조 — 폴란드 34·캐나다 30·포르투갈 29·콜롬비아 26·멕시코 3, 모두 새 쪽(분야·시험·공지·질문·멕시코 도구). 기존 쪽에서 검색 제외가 새로 붙거나 풀린 쪽 0.
- **`ASSET_V` 한 번만 올림**: 배포본 `20261223k` → `20261224a`(담당들이 `a`·`b` 로 두 번 올린 것을 하나로). 빌드 결과에 `20261224b` 0.

## 2. 이번에 고친 것 (가장 작게)
1. `build/redesign/rdlib.py` — `ASSET_V = '20261224a'`(위).
2. `build/new_pages.json` — 빌드가 다시 쓴 134줄짜리를 **배포본(41줄) + 멕시코 3줄 = 44줄**로 맞춤(아래 3장).
3. `build/redesign/data/_make_ca.py` → `ca.json`: 캐나다 꾸민 쪽 가운데 하나(`/ca/ontario-top-6-average-calculator.html`)만 언어 표시가 `en` 이었음 → 데이터 키 `lang_fix` 로 `en-CA`. 전후 비교: 바뀐 열쇠는 `lang_fix` 하나.
4. `build/redesign/data/_make_pl.py` → `pl.json`: 시험 회차 쪽 "150 pytania"·"120 pytania"(틀린 복수형) → **"150 pytań"·"120 pytań"**(`exam.t_q`). 바뀐 열쇠 하나, 바뀐 쪽은 폴란드 시험 회차 9쪽뿐.
5. `build/pages/gen_exams.py` 한 줄: 콜롬비아 시험 첫 화면 칩이 "3–4 opciones" 였는데 영어 문제집은 보기가 A–G(7개)인 문항이 있음 → 문항별 보기 수(`options_per_item`)도 범위에 넣어 **"3–7 opciones"**. 이 줄은 `cad_nq` 가 켜진 시험에서만 돌고, 그런 시험 가운데 문항별 보기 수가 있는 것은 콜롬비아뿐(칠레·포르투갈은 없음) → 다른 나라 바이트 영향 0(빌드 비교로 확인).
- 두 번째 빌드와 첫 빌드를 모든 파일 비교: 바뀐 것은 위 3·4·5의 11쪽과 실시간 지진 지도 15쪽(빌드 시각 자료)뿐.

## 3. `build/new_pages.json`
- 배포본 41줄 그대로 + 멕시코 3줄(돈 어디에·임신 주수·체질량지수 — `build/pages/mx_common1.py` 의 `NEW` 와 같은 값, 안내 띠 붙일 쪽 7곳 포함). 배포본과 같은 저장 모양(들여쓰기 0)이라 차이는 34줄 더한 것뿐.
- 빌드 뒤 늘어났던 90줄은 모두 배포 때 빌드가 스스로 넣는 것: 환율 쪽 31(`build/fx/gen_fx_pages.py`), 공휴일 31·지진 지도 15·오로라 12·폴란드 환율 1(데이터 갈래 생성기). 44줄에서 새로 빌드해도 똑같이 134줄이 되는 것을 확인(빌드 앞 작업본과 주소 묶음이 같음). 다른 새 쪽(실시간 카메라·그래프 등)도 이 파일에 손으로 등록돼 있어 멕시코 3줄 등록 방식이 같음.
- 두 빌드 모두 끝난 뒤 이 44줄 판으로 되돌려 둠(바이트 비교 확인).

## 4. 시험 정답 다시 대조 (공식 자료를 이번에 따로 읽음)
이 환경의 명령줄에서는 평가원·주 정부·포르투갈 평가원·금융감독청 주소가 막혀 PDF 를 내려받지 못함 → 웹 읽기 도구로 공식 PDF 를 직접 열어, 담당과 다른 방식의 질문(번호순 전체 표, 표 머리·특정 문항 글자 그대로)으로 읽음.
- **콜롬비아 평가원 문제집 5묶음 224문항**(2026 수학 50·독해 49, 2025 과학 50, 2024 영어 시험1·2 각 25): 다섯 묶음 모두 시험 파일과 **하나도 빠짐없이 일치**. 수학은 표 이름("Tabla de respuestas correctas")·칸 이름(위치·정답)과 1·17·33·50번을 글자 그대로 한 번 더 확인 — 같음. 독립 대조가 되어 **`ready.json` 에 그대로 둠**.
- **캐나다 앨버타**: 수학 30-1 2017년 4월(객관식 28 + 숫자 답 12, 둘 이상 답인 NR3·NR4·NR10 = 채점 안 함), 수학 30-2 2021년 8월(24 + 8, 순서 상관없는 NR4 = 채점 안 함) — 모두 일치. 이용 조건 "모든 권리 보유" → 재게시 안 함, 연결만(`link`), 빌드에 PDF 0.
- **포르투갈 639**: 2022 1차(판 1 CCBADBD / 판 2 BDACCDB) — 원래 없던 정답을 담당이 채운 회차, 공식 채점 기준과 일치. 표본으로 2025 1차(DBCCBAD / ADBDCBC)·2018 특별 시기(CBABD)도 일치. 연결만.
- **폴란드**: 법률 수습 입학시험 2018 변호사·법률고문 150문항, 증권 중개인 2023년 10월 15일 120문항 — 모두 일치(이번에 대조 날짜가 새로 붙은 회차들). 연결만.
- 이용 조건 안내 글("검증 안 됨" 등 내부 메모)은 화면에 0.
- `check_solve.py` 를 나라 하나씩 20번(ca·co·pt·pl + au·br·jp·us·cl·de·se·tr·in·it·uk + ar·sg·arg·ie·eg) — **모두 끝 코드 0, "모두 일치"**. 앞 16개 나라는 최종 검토 10 과 결과 글이 똑같음. 고친 뒤 빌드에서 co·pl·ca 다시 → 끝 코드 0. 기록 `/home/claude/rv11/cs_*.txt`, `cs2_*.txt`.

## 5. 다른 나라 영향 (`_site_final10` 과 모든 파일 비교, 지우기 전)
- 다섯 나라 밖에서 내용이 바뀐 것은 `ASSET_V` 글자를 빼면: 환율·지진·오로라·공휴일 등 실시간 자료 쪽(유럽 중앙은행 날짜 22일 → 23일 등), 공용 파일(`app.js`·`hl-rate.js`·`rd-exam.js`), 다섯 나라 검색 목록, 그림 사이트맵뿐. 버전 글자만 바뀐 쪽 7,906.
- 그러므로 `gen_exams.py`(콜롬비아 `cad_uniq`·`list_all_cads`·`t_ncad_1`, 이번 칩 한 줄)·`rd-exam.js`(숫자 입력 칸·공식 배점)·`patch_redesign.py`(폴란드 복수형·`rel_unclosed`)·`rdlib.py`(달 이름) 변경은 **다른 나라 시험·화면을 바꾸지 않음**.

## 6. 나라별 말
새 디자인 쪽 전체에서 원본에 없던 낱말을 모두 뽑아(`tok_*.json`) 나라별 금지 낱말로 거름.
- **캐나다**(`en-CA` 197쪽 + 고친 1쪽): 영국 낱말·미국식 철자 0(나온 "holidays" 는 캐나다 말 "stat holidays", "pounds·Fahrenheit" 는 단위 바꾸기 설명). 별점 "Was this tool helpful?", 최근 띠 "Recently used", 공유 "Copy link", 꼬리말 정상.
- **콜롬비아**(`es-CO` 47쪽): 스페인·칠레·아르헨티나 낱말 0(남은 "alquilar" 는 주소, "vale" 는 콜롬비아에서도 쓰는 말). 별점 "¿Te sirvió esta calculadora?", 별 "1 estrella / 2 estrellas", 최근 띠 "Usadas hace poco", 공유 "Copiar enlace", 꼬리말 "Términos de uso".
- **포르투갈**(`pt-PT` 149쪽, 브라질어 14쪽은 원래대로 `pt-BR` 로 빠짐): 꾸민 쪽 전체 보이는 글에서 브라질 낱말 0(나온 "parcela a abater"·"part-time"·"imóveis"·"financiamento" 는 포르투갈 말). 별점 "Esta ferramenta foi útil?", 최근 띠 "Usadas recentemente", 공유 "Partilhar · Copiar ligação", 꼬리말 "Termos de utilização · Contacto".
- **폴란드**(`pl-PL` 92쪽 + 원래 `pl` 311쪽): 영어 화면 낱말 0("link" 는 폴란드 말 "Kopiuj link"). 숫자 뒤 복수형을 쪽 전체에서 셈 → 틀린 것은 위에서 고친 "pytania" 뿐. 별 "1 gwiazdka / 2 gwiazdki / 5 gwiazdek", 첫 화면 "13 egzaminów", 최근 띠 "Ostatnio używane".
- **멕시코 새 3쪽**(`es-MX`): 영어·한글 0, 별점·공유·꼬리말 멕시코 스페인어.
- 한글: 다섯 나라 꾸민 쪽에서 화면 글 0(남은 것은 원래 있던 언어 바꾸기 목록의 "한국어"와 사주 설명의 원어 표기).
- 그림 설명: `card_images.json`·`card_alt.json` 에 196열쇠씩 더해졌을 뿐 기존 값 바뀐 것 0. 설명 글 모두 그 나라 말, 한글 0.

## 7. 멕시코 도구 3개
- 숫자 원문 다시 확인: Nu 터보 13.00%·25,000 페소·월 1회 결제·일반 6.25%·계산일 5/11/2026·적용 1~30/12/2026·예금보험 40만 UDI(회사 쪽 3/12 갱신), Revolut 15%·13%(30일 4번 결제)·7.00~7.80%·100만 초과 5.30%·계산일 31/10/2026, 공식 기준 NOM-008 부록 A(20~59세 25.0–29.9·≥30, 키 작음 23–24.9·≥25(남 1.60 m·여 1.50 m 미만), 60세 이상 28–31.9·≥32, 2단계 35–39.9, 고도 40 초과, 근육 많은 사람 제외) — 모두 쪽 글·계산과 같음. 사회보험법 제101조(산전·산후 42일), 연방노동법 제170조(6주 중 4주까지 뒤로)도 쪽 글과 같음. 쪽에 "이율 확인 24/12/2026" 표시.
- 계산(브라우저에서 직접 입력, 손 계산과 비교):
  - 돈: 18,000·3개월 → 이자 282.72, 원천징수 31.63(2026년 8일 0.90% + 2027년 0.68%) / 60,000·1개월·Nu 조건 → 453.13 / 2,000,000·1개월·Revolut 조건 → Revolut 10,375.00(세 구간), 1등 Nu 일반 10,416.67 / 100,000·1개월 → 원천징수 61.49 — 모두 맞음.
  - 임신: 마지막 생리 10/05/2026 → 예정일 14/02/2027·32주 4일·산전 휴가 03/01/2027·산후 끝 28/03/2027 / 4주 옮김 → 31/01/2027(38주)·25/04/2027 / 01/12/2026 → 3주 2일·07/09/2027·27/07/2027·19/10/2027 — 모두 맞음.
  - 체질량지수: 여 35세 148 cm 52 kg → 23.7 과체중(키 작음, 세계보건기구 표로는 정상), 정상 범위 40.5~50.4 kg / 남 65세 170 cm 88 kg → 30.4 과체중(60세 이상), 세계보건기구 비만 / 남 30세 175 cm 95 kg → 31.0 비만 — 맞음.
- 자주 묻는 질문 구조화 데이터 3쪽 모두 문법 정상(앱·빵부스러기·질문 7개), 질문 글이 화면에 모두 있음. 대표 주소 맞음. 세 쪽은 측정 전 보류(검색 제외) — 자기 글이 1,000묶음 넘어 바뀐 측정기 기준(150 이상)으로 다음 측정 뒤 풀릴 수 있음.
- 안내 띠: 국채·국채 1만 페소·연말 상여·복리 → 돈 쪽, 출산 휴가 → 임신 쪽, 주사 약 용량·병가 → 체질량지수 쪽 — 7곳 모두 들어감.
- 카드 그림: 분야 쪽 카드에서 그림이 카드 폭 가득(직접 봄), 잘림 0.
- 참고(막지 않음): 결과 숫자가 바뀔 때 새 디자인의 숫자 굴리기 효과가 0.3초쯤 이전 칸 값에서 출발해 순간적으로 엉뚱한 숫자가 보임(예: 세금 칸을 끄면 "40만 UDI" 칸이 잠깐 다른 숫자). 0.4초 뒤에는 정확함. 엔진 공용 동작이라 손대지 않음.

## 8. 화면
- 47쪽 × 390·1280(캐나다 9: 첫 화면·세금 분야·온타리오 실수령·은퇴저축 비교·상위 6과목·시험 분야·시험 목록·2017 회차·풀기 창 / 콜롬비아 9: 첫 화면·일 분야·실수령·퇴직 정산·공휴일·시험 분야·목록·2026 회차·영어 풀기 창 / 포르투갈 9: 첫 화면·세금 분야·IRS·주택담보·시험 분야·목록·2022 회차·풀기 창·글쓰기 창 / 폴란드 8: 첫 화면·세금 분야·B2B·주택담보·시험 분야·증권 목록·법률 2018·풀기 창 / 멕시코 8: 첫 화면·새 3쪽·국채·출산 휴가·주사 약·건강 분야 / 영향 확인 브라질·영국·스페인 첫 화면) + 고친 3쪽: 화면보다 넓은 요소 0, 가로 스크롤 0, 잘린 글 0, 페이지 오류 0, 사이트 안 404 0, h1 하나(풀기·글쓰기 창은 원래 없음).
- 사진을 직접 봄(`/home/claude/rv11/s_ca.png`·`s_co.png`·`s_pt.png`·`s_pl.png`·`c_mx.png`·`c12.png`, 원본 `/home/claude/redesign_shots/final11/`). 콜롬비아 영어 풀기 창 "0 / 25", 포르투갈 풀기 창 판 고르기 "Versão 1 (1–7)", 폴란드 풀기 창 "0 / 120".
- 첫 화면 아래 "In South Korea? …" 띠는 방문자의 나라·브라우저 언어로 나오는 기존 안내(시험 환경이 한국으로 잡힘) — 실제 그 나라 방문자에게는 안 보임.

## 9. 남은 것 (막지 않음)
- 포르투갈: 언어별 첫 화면 묶음의 `/pt/` 표시가 `pt-BR`(내용은 포르투갈) — 다른 나라 첫 화면 머리까지 바꿔야 해서 손대지 않음. `/pt/` 안 브라질어 14쪽·환율 쪽(헤알, 언어 표시 `pt-PT`, 원래부터 검색 제외)은 새 디자인 밖이라 그대로.
- 콜롬비아 첫 화면 h1 이 휴대폰에서 "Co-lombia" 로 줄바꿈(엔진 글자 나눔 설정, 스페인어 음절 규칙상 틀린 나눔은 아님).
- 콜롬비아 영어 시험1 문제집 인쇄 번호 어긋남은 시험 파일 안내 글에만 있음.
- Nu 터보 이율은 30/12/2026 까지 → 1월 초에 `mx_common1.py` 숫자 다시 확인.
- 사이드바 공식 기관 주소들은 이 환경에서 열리지 않아 눌러 보지 못함.
- 새 쪽 122개는 다음 유사도 측정 뒤 열림. 공개 뒤 구글 서치 콘솔 사이트맵 제출·색인 요청.

## 10. 올릴 파일
바뀐 것: `build/redesign/rdlib.py`, `build/redesign/patch_redesign.py`, `build/redesign/assets/rd-exam.js`, `build/pages/gen_exams.py`, `build/ux/hl-rate.js`, `overlay/assets/app.js`, `build/redesign/card_images.json`, `build/redesign/card_alt.json`, `build/exams/ready.json`, `build/exams/ca/alberta-diploma-math-30-1.json`, `build/exams/ca/alberta-diploma-math-30-2.json`, `build/exams/co/saber-11.json`, `build/exams/pt/exames-nacionais.json`, `build/exams/pl/egzamin-wstepny-aplikacje.json`, `build/exams/pl/makler-papierow-wartosciowych.json`, `build/redesign/data/_make_mx.py`, `build/redesign/data/mx.json`, `build/new_pages.json`(44줄 판).
새 것: `build/redesign/data/{ca,co,pt,pl}.json`, `build/redesign/data/_make_{ca,co,pt,pl}.py`, `build/cards/scenes_{ca,co,pt,pl,mx_common}.py`, `build/cards/render_mx_common.py`, `build/cards/src/{ca,co,pt,pl}-*.svg`(68·24·47·54) + `build/cards/src/mx-{donde-rinde-dinero,semanas-embarazo,imc-norma}.svg`, `overlay/assets/cards/` 같은 이름 웹피 196개(꼭 필요), `build/pages/mx_common1.py`, `overlay/mx/inversion/donde-rinde-mas-mi-dinero.html`, `overlay/mx/embarazo/semanas-de-embarazo.html`, `overlay/mx/salud/imc.html`, `build/redesign/REPORT_{ca,co,pt,pl,mx_common1}.md`, 이 파일.
빼는 것: `__pycache__`(바뀐 `.pyc` 2개 포함), `build/exams/_backup/`, `build/exams/_add/`, `build/exams/_add2/`.
`build/sim/similarity.py` 는 손대지 않음.

검토 스크립트·기록: `/home/claude/rv11/`(gen.py, wf.sh, run.sh, run2.sh, wf.log, wf2.log, cmp.py, cmp2.py, held.py, sm.py, lang.py, shots.py, rate.py, mxcalc.py, cs.sh, cs_*.txt, cs2_*.txt, np_head.json, np_intended.json, np_after_build*.json, commit_list.txt).
