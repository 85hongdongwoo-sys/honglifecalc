# 최종 검토 9 — 시험 줄임말 넣기 · 나라별 낱말 섞임 고치기 (2026-12-23)

검토 대상: `REPORT_ABBR_WORDS.md` 의 변경. 올리기(커밋·푸시)는 하지 않음.

## 결론
**배포 가능.** 보고서에 적힌 제목·h1 전/후가 빌드 결과와 같고, 나라별 말이 맞으며, 글자 바꾸기로 깨진 곳 없음. 정답 대조 14개 나라 모두 끝 코드 0, 사이트맵 주소 목록·검색 제외·보류 표시 변화 0, 첫 화면(/) 열림. 이번 검토에서 **긴 회차 제목 줄이기**(아래 2장)를 더했음.

## 1. 빌드
- 배포 설정(`.github/workflows/pages.yml`)에서 실행 단계 101개를 그대로 뽑아 만든 스크립트(`/home/claude/rv9/gen.py` → `wf.sh`; 두 번째 유사도 단계 포함, 유사도 자료는 `data-sim` 갈래에서 받음), 보통 복사, `flock /tmp/rd_build.lock` 안에서 → `/home/claude/_site_final9`.
- 이전 검토 스크립트(`rv8`)와 명령 비교: 자료 갈래를 받는 방식만 다르고 같음.
- 두 번 빌드(회차 제목 고침 반영 때문). **두 번 모두 101단계 끝 코드 0**. 유사도 단계 "kept 9233 held 6044", 광고 빼기 10,083곳, 사이트맵 정리 17줄 — 이전과 같음.
- 빌드가 다시 쓴 `build/new_pages.json` 은 원래대로 되돌림.
- 공용 화면 파일(rd.css·rd.js 등)은 바뀌지 않아 `ASSET_V` 는 올리지 않음(검색 목록 `assets/search/<cc>.json` 은 버전 글자를 쓰지 않는 자료 파일).

## 2. 이번에 고친 것 — 긴 회차 제목 (가장 작게)
`build/pages/gen_exams.py`
- `short_part()`·`short_title()` 함수 더함, `round_page()` 에 1줄(`title = short_title(...)`), 시험 읽을 때 원래 이름 `_name0` 1줄.
- 회차 제목이 70자를 넘을 때만 동작(그 밑은 바이트까지 그대로): ① 책·과목 목록을 뺀 기본 틀(`t_title_0`) ② 부 이름에서 연도와 시험 이름에 이미 있는 낱말을 뺀 짧은 부 이름(같은 시험의 다른 회차와 겹치면 안 씀) ③ 나라별 짧은 꼬리말(`exam.t_title_s`) 순으로, 65자 이하인 첫 것. 브라질 밖 나라는 꼬리말이 데이터에 없으면 포르투갈어 기본값을 쓰지 않음(말 섞임 막기).
- 데이터: `_make_de.py` 1줄 → `de.json`(바뀐 키 `t_title_s` 하나뿐), `us.json` 에 `t_title_s` 하나(만드는 스크립트 없음, 같은 형식으로 씀).
- 결과(사이트 이름 없는 제목 글자 수):

| 시험 | 전 | 후 |
|---|---|---|
| Encceja (4쪽) | 137~272 | 43 "Encceja 2024: corrigir com gabarito oficial" |
| OAB 1ª fase (12쪽) | 138~142 | 59~63 "Exame da OAB 1ª fase 2021 XXXIII: corrigir com gabarito oficial" |
| CNU | 153 | 56 "Concurso Nacional Unificado (CNU) 2024: gabarito oficial" |
| Revalida (2쪽) | 92 | 58 "Revalida 2024 Edição 2024/2: corrigir com gabarito oficial" |
| 독일 Heilpraktiker (8쪽) | 76~91 | 51~66 "…2024 Oktober: Lösungsschlüssel" |
| 인도 NEET (2쪽) | 77~109 | 52~60 "NEET (UG) 2024 answer key: check your answers online" |
| 튀르키예 YKS AYT (8쪽) | 116 | 44 "YKS AYT 2019 cevap anahtarı ve net hesaplama" |
| 미국 Regents·STAAR·CBLE (36쪽) | 80~101 | 51~68 "Regents Examination in Algebra I January 2026 answer key" |

- 남은 65자 넘는 회차 제목: 미국 Regents 영어(정식 시험 이름만 56자) 68자, 독일 Psychotherapie 66자, ENEM 69~70자(70자 이하라 그대로 — 책 색깔이 검색어라 둠), 인도 NEET 2025 69자. 목록 쪽(회차 아님) CNU 81자·OAB 73자는 그대로.
- 설명(검색 설명)은 바꾸지 않아 연도·과목·책 이름·기관이 모두 그대로 들어 있음. 같은 시험 안에서 제목이 겹치는 쪽 0(원래 있던 검색 제외 "Answer sheet" 쪽만).

## 3. 보고서의 제목·h1 확인
- 이전 빌드(`_site_final8` = 지금 올라간 커밋과 같은 내용)와 제목·h1·설명을 모든 HTML에서 비교: 바뀐 쪽 141개. 시험 첫 화면 11쪽, 시험별 목록 14쪽, 회차 쪽, 아르헨티나 11쪽, 멕시코 1쪽(제목), 스페인 첫 화면 — **보고서 4장의 전/후와 모두 같음**(회차 제목은 위 2장대로 더 짧아짐).
- 조각 단위 비교(1,299쪽, 바뀐 조각 644종 모두 봄): 줄임말·정식 이름 덧붙임(일본 사이드바 705쪽·브라질 456쪽), 낱말 고침, 회차 제목 줄임, 설명 글 늘어남뿐. 그 밖 차이는 실시간 지진·오로라 자료 쪽과 그에 딸린 캐나다 관련 링크(빌드 시점 자료 차이, 이번 변경과 무관). 영향받지 않은 나라(덴마크·러시아·사우디·싱가포르·아일랜드 등)의 바뀐 쪽은 실시간 자료 쪽뿐.
- 구조화 데이터: 바뀐 쪽 안의 4,507개 모두 문법 정상. 속성 값·주소 깨짐 없음(아르헨티나 연료비 쪽 주소 `calculadora-gasto-gasolina.html` 그대로, 보이는 글만 nafta).

## 4. 나라별 말
- **아르헨티나 11쪽**: 원본 HTML(입력 칸·결과 글·질문·구조화 데이터·스크립트 글자 포함)과 화면에 그려진 글 모두에서 스페인식 낱말·tú 명령형 다시 찾기 → 0(남은 것은 "Salario mínimo vital y móvil"(아르헨티나 법 이름), "canasta de compras"(명사), 주소 안의 gasolina·festivos 뿐). 결과 글 "Con esta cuota nunca terminás de pagar" 등 vos 확인. `lang="es-AR"`.
- **멕시코**: 두 쪽에 "Coste" 0, "Costo del combustible / del periodo / al año / al día" 확인. tú 형태는 멕시코에 맞음.
- **스페인 첫 화면**: 제목 "Calculadoras de jubilación, despido, hipoteca y nota PAU", 설명·og 모두 스페인 말(멕시코 aguinaldo·finiquito 없음).
- 줄임말: ENEM·OAB·CNU(브라질), 医師国試·看護師国試·宅建·FE·共テ(일본), YKS TYT/AYT·LGS(튀르키예), NEET (UG)·CLAT(인도), Regents·STAAR·CBLE(미국), PAU·AGE·IIPP·EvAU(스페인), EXANI-II·ENARM·UNAM(멕시코), DNB(프랑스), SKD CPNS·UTBK-SNBT(인도네시아), CE(네덜란드), THPT(베트남), 高普考·導遊領隊(대만) — 모두 그 나라에서 실제 쓰는 이름이고 다른 나라 말 섞임 없음. 화면 속 한글은 원래 꼬리말 "홍라이프 (Korean)" 링크뿐(미국·인도, 이전과 같음).

## 5. 정답 대조
`check_solve.py` 를 나라 하나씩(au·br·jp·us·cl·de·se·tr·pl·in·ar·sg·arg·ie) — **14번 모두 끝 코드 0**, 결과 글이 최종 검토 8과 같음(br 5,093문항·jp 2,217·us 1,230·de 603·tr 3,176·in 5,443 모두 일치). 기록 `/home/claude/rv9/cs_*.txt`.

## 6. 사이트맵·검색
- `sitemap.xml` 3,042 · `sitemap-images.xml` 446 · `sitemap-naver.xml` 2,320 — 주소 목록 이전 빌드와 완전히 같음.
- 사이트맵 안 검색 제외 쪽·없는 쪽 0. 첫 화면(/) 검색 제외·보류 표시 없음.
- 모든 HTML에서 `robots` 줄 수·검색 제외·보류 표시가 바뀐 쪽 0.

## 7. 화면
- 39쪽 × 390·1280(시험 첫 화면 11, 목록 5, 회차 7, 아르헨티나 12, 멕시코 2, 스페인 첫 화면, 대만 분야). 화면보다 넓은 요소 0, 가로 스크롤 0, 잘린 글 0, 페이지 오류 0, 사이트 안 404 0, h1 하나.
- 모음 사진을 직접 봄(`/home/claude/rv9/sheet390a.png`·`sheet390b.png`·`sheet1280a.png`, 원본 `/home/claude/redesign_shots/final9/`). 긴 h1(Encceja 정식 이름 등)은 휴대폰에서 줄바꿈되고 잘리지 않음.

## 8. 남은 것
- `/home/claude/_site_final9`(새 빌드)와 `/home/claude/_site_final8` 은 남아 있음(`_site_final8` 은 작업 폴더라 지우기가 막힘). 여유 공간 약 3.5 GB.
- 위 2장의 65자 조금 넘는 회차 제목 몇 개(66~70자).
