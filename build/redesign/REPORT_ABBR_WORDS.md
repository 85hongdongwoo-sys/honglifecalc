# 시험 줄임말 넣기 · 나라별 낱말 섞임 고치기 (2026-12-23)

올리기(커밋·푸시)는 하지 않았음. 시험 정답 데이터(`build/exams/<cc>/*.json`, `ready.json`)는 손대지 않음.

## 결론
- **줄임말**: 새 디자인 26개 나라에서 시험 이름이 나오는 곳(시험 첫 화면 제목·h1·첫 줄, 시험별 목록, 회차 쪽, 사이드바, 카드, 검색 칸 목록)에 그 나라에서 실제로 검색하는 짧은 이름이 들어가게 함. 화면 글이 바뀐 쪽 144개(풀기·글쓰기 창 22개 포함).
- **낱말 섞임**: 아르헨티나 옛 계산기 11쪽 + 첫 화면 링크 글자를 아르헨티나 말(vos·nafta·feriados·Costo 등)로, 멕시코 2쪽 "Coste"→"Costo", 스페인 첫 화면 제목·설명을 스페인 계산기 이름으로.
- 정답 대조(`check_solve.py`) 나라마다 따로 돌려 **모두 끝 코드 0**(아래 5장).
- 검색 노출: 바뀐 144쪽 가운데 **지금 검색에 열린 쪽은 2쪽**(`/es/` 첫 화면, `/arg/dias-festivos-2027.html`), 검색 제외 2쪽, **나머지 140쪽은 이미 유사도 측정 전 보류** 상태. 보류·검색 제외 표시가 바뀐 쪽 0, 사이트맵 3개 주소 목록 이전 빌드와 완전히 같음.

## 1. 엔진에 더한 것 (가장 작게, 덧붙이기만)
`build/pages/gen_exams.py` (12줄 더함·5줄 바꿈)
- 데이터 파일 `exam.abbr` {시험: 줄임말} (또는 시험 파일 `"abbr"`): 화면 이름에 줄임말이 없으면 `abbr_fmt`(기본 `{ab} ({name})`, 일본·대만 `{name}（{ab}）`, 스페인 `{name} ({ab})`)로 붙임. 화면 이름(`e['exam']`)이 바뀌므로 제목·h1·첫 줄·사이드바·카드·검색 칸에 한꺼번에 들어감.
- 데이터 파일 `exam.full` {시험: 정식 이름} (또는 시험 파일 `"full_local"`): **제목을 길게 하지 않도록** 제목에는 넣지 않고, 시험별 목록 h1·설명(검색 설명·"이 시험은" 칸)과 회차 쪽 첫 줄에만 `full_fmt`(기본 ` ({full})`, 일본 `（{full}）`, 인도 ` — {full}`)로 붙임. `exam.full_round: false` 이면 회차 첫 줄에서는 뺌(인도 — 연도가 뒤에 붙어 어색해서).
- 이 칸이 없는 나라는 전과 바이트까지 같은 글이 나옴(바뀐 쪽이 이 칸을 넣은 나라에만 있는 것으로 확인).

`build/redesign/patch_redesign.py` (17줄 더함)
- 데이터 파일 `"src_sub"` {주소: [[전, 후], …]}: 나라 작업 맨 처음, **쪽 목록을 읽기 전에** 원본 파일에 글자 바꾸기를 적용(첫 화면은 읽어 둔 글에도). 그래서 제목·h1·첫 줄·입력 칸·결과 글·질문·구조화 데이터·카드 이름·사이드바가 모두 같은 말이 됨. `pkg/`·`tpkg/` 는 손대지 않음(빌드 때 끼워 넣음).
- 검색 목록(`assets/search/<cc>.json`)에서 `src_sub` 로 바뀐 쪽은 이름을 새 이름으로 고침.

데이터 만드는 스크립트의 검사 고침(새 칸 때문에 멈추지 않게, 검사 자체는 그대로):
- `_make_mx.py`·`_make_arg.py`(미국 파일 칸 비교), `_make_id.py`(스페인), `_make_my.py`·`_make_vn.py`(인도네시아) — 나라마다 고르는 칸(`abbr`·`full`·`abbr_fmt`·`full_fmt`·`names`·`orgs`·`notes`)은 비교에서 뺌.
- `_make_ng.py`·`_make_za.py`: 인도 파일을 틀로 쓰므로 인도의 줄임말·정식 이름 칸은 물려받지 않게 뺌 → 나이지리아·남아공·뉴질랜드·아일랜드·싱가포르 데이터 파일은 **바뀐 것 0**(다시 만들어 확인).
- 모든 26개 `_make_*.py` 를 다시 돌려 끝 코드 0, 바뀐 데이터 파일은 아래 목록뿐. 브라질·일본·미국은 만드는 스크립트가 없어 데이터 파일을 직접 고침(쓰기 바로 전에 다시 읽음, 같은 형식으로 씀).

## 2. 나라별로 넣은 줄임말 (그 나라에서 실제로 쓰는 것만)
| 나라 | 넣은 것 | 들어간 곳 |
|---|---|---|
| 브라질 | ENEM(Exame Nacional do Ensino Médio), **Exame da OAB 1ª fase**(전 "Exame de Ordem Unificado – 1ª fase" — OAB 없음) + 정식 Exame de Ordem, CNU(이미 있음), Encceja·Enamed·Revalida 정식 이름 | 시험 첫 화면 제목·h1·첫 줄, 목록 h1·설명, 회차 첫 줄; OAB는 제목·h1·사이드바·카드 모두 |
| 일본 | 医師国家試験（医師国試）, 看護師国家試験（看護師国試）, 薬剤師国家試験（薬剤師国試）(준비 중), 基本情報技術者試験（FE）, 宅建試験 + 정식 宅地建物取引士資格試験, 大学入学共通テスト（共テ）(준비 중) | 시험 첫 화면 제목·h1·첫 줄, 목록·회차 제목·h1·첫 줄, 사이드바·카드 |
| 튀르키예 | YKS TYT/AYT·LGS(이미 있음) + 정식 Temel Yeterlilik Testi·Alan Yeterlilik Testleri·Liselere Geçiş Sistemi·Kamu Personel Seçme Sınavı | 시험 첫 화면 제목 "YKS TYT, AYT ve LGS…", h1·첫 줄, 목록 h1·설명, 회차 첫 줄. 목록 설명 틀은 괄호가 겹치지 않게 "{시험}: {기관} resmî…"로 |
| 인도 | NEET (UG)·CLAT(이미 있음) + 정식 National Eligibility cum Entrance Test·Common Law Admission Test(CUET·JEE·GATE·CTET도 준비해 둠), UPSC CSE | 시험 첫 화면 제목 "NEET (UG) & CLAT answer keys…", h1·첫 줄, 목록 h1·설명 |
| 미국 | Regents·STAAR·CBLE(이미 이름에 있음) → 시험 첫 화면 제목 "Regents, STAAR & CBLE past exams…", h1·첫 줄(STAAR 정식 이름 포함); AP Lang(준비 중 목록) | 시험 첫 화면 |
| 스페인 | AGE(Auxiliar Administrativo del Estado), IIPP(Instituciones Penitenciarias), EvAU(마드리드 PAU의 2024년까지 이름) — 모두 준비 중 목록; PAU·MIR | 시험 첫 화면 제목·h1·첫 줄, 준비 중 목록 |
| 멕시코 | EXANI-II·ENARM 정식 이름, UNAM | 시험 첫 화면 제목·h1·첫 줄 |
| 프랑스 | brevet (DNB) | 시험 첫 화면 제목·h1·첫 줄 |
| 인도네시아 | SKD CPNS·UTBK-SNBT·SNBP, SKD 정식 이름 | 시험 첫 화면 |
| 네덜란드 | CE (centraal examen) | 시험 첫 화면, 준비 중 목록 이름 "Centraal examen (CE) vwo Nederlands" |
| 베트남 | THPT (trung học phổ thông) | 시험 첫 화면 |
| 대만 | 高普考, 導遊領隊 (會考·學測은 이미 이름에 있음) | 준비 중 목록·사이드바 |
| 그대로 둔 나라 | 사우디(قدرات·تحصيلي), 아르헨티나(EU), 아일랜드(LC·JC·CAO), 나이지리아(JAMB·WAEC), 뉴질랜드(NCEA), 싱가포르(PSLE·O-Level), 남아공(Matric·NSC), 러시아(ЕГЭ·ОГЭ), 중국(高考), 말레이시아(SPM) — 이미 제목·첫 줄에 있음. 덴마크·노르웨이·독일·벨기에 — 그 시험에 흔히 쓰는 줄임말이 없음 | — |

- 공개된 시험이 없는 나라(스페인·멕시코·말레이시아 등)는 아직 내용이 없는 시험(MIR·ENARM·SPM 등)을 제목에 넣으면 찾아온 사람을 속이는 셈이라, 제목에는 실제 계산기가 있는 것(PAU·UNAM·THPT 등)만, 준비 중 시험은 첫 줄·목록에만 넣음. 말레이시아는 SPM 계산기가 없어 제목을 그대로 둠.
- 제목 길이: 시험 첫 화면 새 제목(사이트 이름 앞 부분)은 42~60자(일본은 31자), 시험별 목록·회차 제목은 줄임말이 들어가며 늘어난 것이 일본 4~6자뿐(일본 제목은 24~40자). 오히려 OAB 목록 제목은 87자 → 73자로 짧아짐. 정식 이름은 제목에 넣지 않음.

## 3. 낱말 섞임 고치기 (데이터 `src_sub`, 원본 파일은 빌드 때 바꿈)
- **아르헨티나** (`_make_arg.py` → `arg.json`, 11쪽 + 첫 화면 링크 글자): Introduce→Ingresá, Ajusta/Compara/Calcula/Estima/Paga/Reparte/recorta/Pide/consulta → Ajustá/Compará/Calculá/Estimá/Pagá/Repartí/recortá/Pedí/consultá, tienes/quieres/puedes/eres/terminas/llegas/compras/alquilas → tenés/querés/podés/trabajás/terminás/llegás/comprás/alquilás, Coste→Costo, gasolina→nafta(보이는 글만 — 주소 `calculadora-gasto-gasolina.html` 은 그대로), aportación→aporte, Entrada→Entrega, tipo de interés hipoteca→Tasa del crédito hipotecario, IBI·comunidad→ABL·expensas, pensión→jubilación, ITP/IVA·notaría→impuestos·gastos de escritura, CAT/TAE→CFT, festivos→feriados, puentes·cuenta atrás→fines de semana largos·cuenta regresiva, "Añadir"→"Agregar". 바꾼 뒤 글자도 원래 아르헨티나 검사 목록(스페인·멕시코 낱말, tú 명령형)을 통과해야 데이터가 만들어지게 함.
  - 빌드한 11쪽 보이는 글·속성에서 스페인식 낱말 다시 찾기 → **0**.
- **멕시코** (`_make_mx.py` → `mx.json`): 연료비 쪽 제목·설명·결과 글, 전기 사용량 쪽 결과 글 3개 "Coste"→"Costo" (멕시코에서 gasolina 는 맞는 말이라 그대로).
- **스페인 첫 화면** (`_make_es.py` → `es.json`): 제목 "Calculadoras de aguinaldo, finiquito y préstamos" 는 스페인 분야에서 이미 뺀 **멕시코 법 계산기**(aguinaldo LFT·finiquito "México"·vacaciones LFT·préstamos CAT)를 가리키던 말. finiquito 는 스페인에서도 쓰는 말이지만 `/es/calculadora-finiquito.html` 은 멕시코 쪽이라 제목에 넣지 않음. 스페인 계산기(jubilación·indemnización por despido·hipoteca·IVA·baja laboral·cuota de autónomos·nota PAU)로 제목·설명(og 포함)을 바꿈. paga extra 계산기는 스페인 폴더에 없어 넣지 않음.

## 4. 바뀐 제목·h1 전/후 (마지막 빌드 기준, 모두)

### 시험 첫 화면 (11쪽)
| 주소 | 칸 | 전 | 후 | 검색 상태 |
|---|---|---|---|---|
| `/br/categoria/provas-e-vestibular.html` | 제목 | Provas e vestibular: provas anteriores com gabarito para corrigir \| Hong Life Calculators | ENEM, OAB, CNU e Revalida: provas com gabarito para corrigir \| Hong Life Calculators | 보류 |
| `/br/categoria/provas-e-vestibular.html` | h1 | Provas e vestibular com correção | Provas e vestibular: ENEM, OAB, CNU, Encceja, Revalida e Enamed | 보류 |
| `/es/categoria/estudios-y-oposiciones.html` | 제목 | Estudios y oposiciones: exámenes para corregir y calculadoras de nota \| Hong Life Calculators | Nota de la PAU y oposiciones: calculadoras y exámenes \| Hong Life Calculators | 보류 |
| `/es/categoria/estudios-y-oposiciones.html` | h1 | Estudios y oposiciones para corregir | Estudios y oposiciones: PAU, MIR y oposiciones | 보류 |
| `/fr/categorie/examens-et-bac.html` | 제목 | Examens et bac : moyenne, mention et sujets officiels \| Hong Life Calculators | Bac et brevet (DNB) : moyenne, mention et sujets officiels \| Hong Life Calculators | 보류 |
| `/fr/categorie/examens-et-bac.html` | h1 | Examens et bac sujets et calculs | Bac et brevet (DNB) sujets et calculs | 보류 |
| `/id/kategori/ujian-dan-seleksi.html` | 제목 | Ujian & seleksi: kunci jawaban resmi dan kalkulator nilai \| Hong Life Calculators | SKD CPNS & UTBK-SNBT: kunci jawaban dan kalkulator nilai \| Hong Life Calculators | 보류 |
| `/id/kategori/ujian-dan-seleksi.html` | h1 | Ujian & seleksi dengan kunci jawaban resmi | Ujian & seleksi: SKD CPNS, UTBK-SNBT dan SNBP | 보류 |
| `/in/category/exams-and-results.html` | 제목 | Exams & results: official answer keys to check online \| Hong Life Calculators | NEET (UG) & CLAT answer keys: check online \| Hong Life Calculators | 보류 |
| `/in/category/exams-and-results.html` | h1 | Exams & results with official answer keys | NEET (UG) & CLAT official answer keys | 보류 |
| `/jp/category/shiken-juken.html` | 제목 | 試験・受験：過去問を正答つきで自動採点 \| Hong Life Calculators | 医師国試・看護師国試・宅建・基本情報（FE）の過去問を自動採点 \| Hong Life Calculators | 보류 |
| `/jp/category/shiken-juken.html` | h1 | 試験・受験 過去問を自動採点 | 試験・受験 医師国試・看護師国試・宅建・基本情報（FE） | 보류 |
| `/mx/categoria/examenes-y-admision.html` | 제목 | Exámenes y admisión: calculadoras de admisión y exámenes con clave \| Hong Life Calculators | Pase UNAM, EXANI-II y ENARM: calculadoras y exámenes \| Hong Life Calculators | 보류 |
| `/mx/categoria/examenes-y-admision.html` | h1 | Exámenes y admisión con resultado al instante | Exámenes y admisión: UNAM, EXANI-II y ENARM | 보류 |
| `/nl/categorie/school-en-examens.html` | 제목 | School & examens: examens en eindcijfer \| Hong Life Calculators | CE-cijfer, eindcijfer en centrale examens (CE) \| Hong Life Calculators | 보류 |
| `/nl/categorie/school-en-examens.html` | h1 | School & examens met de officiële antwoorden | School & examens: CE-cijfer en centrale examens (CE) | 보류 |
| `/tr/kategori/sinavlar-ve-okul.html` | 제목 | Sınavlar ve okul: YKS ve LGS cevap anahtarı, net hesaplama \| Hong Life | YKS TYT, AYT ve LGS cevap anahtarı, net hesaplama \| Hong Life | 보류 |
| `/tr/kategori/sinavlar-ve-okul.html` | h1 | Sınavlar: cevap anahtarı ve net hesaplama | YKS (TYT, AYT) ve LGS: cevap anahtarı ve net hesaplama | 보류 |
| `/us/category/tests-and-exams.html` | 제목 | Tests & exams: official past exams with answer keys \| Hong Life Calculators | Regents, STAAR & CBLE past exams with answer keys \| Hong Life Calculators | 보류 |
| `/us/category/tests-and-exams.html` | h1 | Tests & exams with instant scoring | Tests & exams: Regents, STAAR & CBLE | 보류 |
| `/vn/danh-muc/thi-cu-va-tuyen-sinh.html` | 제목 | Thi cử & tuyển sinh: đáp án chính thức và công cụ tính điểm \| Hong Life Calculators | Thi tốt nghiệp THPT: tính điểm và đáp án chính thức \| Hong Life Calculators | 보류 |
| `/vn/danh-muc/thi-cu-va-tuyen-sinh.html` | h1 | Thi cử & tuyển sinh có đáp án chính thức | Thi cử & tuyển sinh: thi tốt nghiệp THPT | 보류 |

### 시험별 목록 (14쪽)
| 주소 | 칸 | 전 | 후 | 검색 상태 |
|---|---|---|---|---|
| `/br/provas/enamed/index.html` | h1 | Enamed provas anteriores 2026 | Enamed (Exame Nacional de Avaliação da Formação Médica) provas anteriores 2026 | 보류 |
| `/br/provas/encceja/index.html` | h1 | Encceja provas anteriores 2022–2026 | Encceja (Exame Nacional para Certificação de Competências de Jovens e Adultos) provas anteriores 2022–2026 | 보류 |
| `/br/provas/enem/index.html` | h1 | ENEM provas anteriores 2017–2026 | ENEM (Exame Nacional do Ensino Médio) provas anteriores 2017–2026 | 보류 |
| `/br/provas/oab-1-fase/index.html` | 제목 | Exame de Ordem Unificado – 1ª fase: provas anteriores 2020–2026 com gabarito e correção | Exame da OAB 1ª fase: provas anteriores 2020–2026 com gabarito e correção | 보류 |
| `/br/provas/oab-1-fase/index.html` | h1 | Exame de Ordem Unificado – 1ª fase provas anteriores 2020–2026 | Exame da OAB 1ª fase (Exame de Ordem) provas anteriores 2020–2026 | 보류 |
| `/br/provas/revalida/index.html` | h1 | Revalida provas anteriores 2024–2025 | Revalida (Exame Nacional de Revalidação de Diplomas Médicos) provas anteriores 2024–2025 | 보류 |
| `/in/exams/clat/index.html` | h1 | CLAT (UG) answer keys 2024–2025 | CLAT (UG) — Common Law Admission Test answer keys 2024–2025 | 보류 |
| `/in/exams/neet-ug/index.html` | h1 | NEET (UG) answer keys 2023–2026 | NEET (UG) — National Eligibility cum Entrance Test answer keys 2023–2026 | 보류 |
| `/jp/kakomon/ishi-kokushi/index.html` | 제목 | 医師国家試験 過去問 2025–2026｜正答つき・自動採点 | 医師国家試験（医師国試） 過去問 2025–2026｜正答つき・自動採点 | 보류 |
| `/jp/kakomon/ishi-kokushi/index.html` | h1 | 医師国家試験 過去問 2025–2026 | 医師国家試験（医師国試） 過去問 2025–2026 | 보류 |
| `/jp/kakomon/kangoshi-kokushi/index.html` | 제목 | 看護師国家試験 過去問 2022–2025｜正答つき・自動採点 | 看護師国家試験（看護師国試） 過去問 2022–2025｜正答つき・自動採点 | 보류 |
| `/jp/kakomon/kangoshi-kokushi/index.html` | h1 | 看護師国家試験 過去問 2022–2025 | 看護師国家試験（看護師国試） 過去問 2022–2025 | 보류 |
| `/jp/kakomon/kihon-joho/index.html` | 제목 | 基本情報技術者試験 過去問 2017–2026｜正答つき・自動採点 | 基本情報技術者試験（FE） 過去問 2017–2026｜正答つき・自動採点 | 보류 |
| `/jp/kakomon/kihon-joho/index.html` | h1 | 基本情報技術者試験 過去問 2017–2026 | 基本情報技術者試験（FE） 過去問 2017–2026 | 보류 |
| `/jp/kakomon/takken/index.html` | h1 | 宅建試験 過去問 2017–2026 | 宅建試験（宅地建物取引士資格試験） 過去問 2017–2026 | 보류 |
| `/tr/sinavlar/lgs/index.html` | h1 | LGS cevap anahtarları 2018–2026 | LGS (Liselere Geçiş Sistemi) cevap anahtarları 2018–2026 | 보류 |
| `/tr/sinavlar/yks-ayt/index.html` | h1 | YKS AYT cevap anahtarları 2019–2026 | YKS AYT (Alan Yeterlilik Testleri) cevap anahtarları 2019–2026 | 보류 |
| `/tr/sinavlar/yks-tyt/index.html` | h1 | YKS TYT cevap anahtarları 2018–2026 | YKS TYT (Temel Yeterlilik Testi) cevap anahtarları 2018–2026 | 보류 |

### 회차 쪽 (96쪽) — 시험마다 한 쪽 예시
| 시험 | 바뀐 쪽 수 | 예시 주소 | 칸 | 전 | 후 |
|---|---|---|---|---|---|
| `/br/provas/enamed/` | 2 | `2026.html` | 첫 줄 | Provas oficiais do Enamed 2026 com o gabarito do Inep. Escolha a parte e o caderno; ▶ Resolver abre uma nova j | Provas oficiais do Enamed (Exame Nacional de Avaliação da Formação Médica) 2026 com o gabarito do Inep. Escolh |
| `/br/provas/encceja/` | 5 | `2022-encceja-nacional-2022.html` | 첫 줄 | Provas oficiais do Encceja 2022 Encceja Nacional 2022 com o gabarito do Inep. Escolha a parte e o caderno; ▶ R | Provas oficiais do Encceja (Exame Nacional para Certificação de Competências de Jovens e Adultos) 2022 Encceja |
| `/br/provas/enem/` | 21 | `2017-1-dia.html` | 첫 줄 | Provas oficiais do ENEM 2017 1º dia com o gabarito do Inep. Escolha a parte e o caderno; ▶ Resolver abre uma n | Provas oficiais do ENEM (Exame Nacional do Ensino Médio) 2017 1º dia com o gabarito do Inep. Escolha a parte e |
| `/br/provas/oab-1-fase/` | 12 | `2020-xxxi-exame-de-ordem-unificado.html` | 제목 | Exame de Ordem Unificado – 1ª fase 2020 XXXI Exame de Ordem Unificado caderno 1ª fase · prova tipo 1 (branca): | Exame da OAB 1ª fase 2020 XXXI Exame de Ordem Unificado caderno 1ª fase · prova tipo 1 (branca): corrigir com  |
| `/br/provas/oab-1-fase/` | 12 | `2020-xxxi-exame-de-ordem-unificado.html` | h1 | Exame de Ordem Unificado – 1ª fase 2020 XXXI Exame de Ordem Unificado gabarito por caderno | Exame da OAB 1ª fase 2020 XXXI Exame de Ordem Unificado gabarito por caderno |
| `/br/provas/oab-1-fase/` | 12 | `2020-xxxi-exame-de-ordem-unificado.html` | 첫 줄 | Provas oficiais do Exame de Ordem Unificado – 1ª fase 2020 XXXI Exame de Ordem Unificado com o gabarito do OAB | Provas oficiais do Exame da OAB 1ª fase (Exame de Ordem) 2020 XXXI Exame de Ordem Unificado com o gabarito do  |
| `/br/provas/revalida/` | 3 | `2024-edicao-2024-2.html` | 첫 줄 | Provas oficiais do Revalida 2024 Edição 2024/2 com o gabarito do Inep. Escolha a parte e o caderno; ▶ Resolver | Provas oficiais do Revalida (Exame Nacional de Revalidação de Diplomas Médicos) 2024 Edição 2024/2 com o gabar |
| `/jp/kakomon/ishi-kokushi/` | 3 | `2025.html` | 제목 | 医師国家試験 2025：第119回の正答と自動採点 | 医師国家試験（医師国試） 2025：第119回の正答と自動採点 |
| `/jp/kakomon/ishi-kokushi/` | 3 | `2025.html` | h1 | 医師国家試験 2025 正答と自動採点 | 医師国家試験（医師国試） 2025 正答と自動採点 |
| `/jp/kakomon/ishi-kokushi/` | 3 | `2025.html` | 첫 줄 | 医師国家試験 2025の過去問を厚生労働省公表の正答で採点します。科目を選んで「▶」を押すと、問題とマークシートが新しい画面で開き、答え終わるとすぐに採点されます。 | 医師国家試験（医師国試） 2025の過去問を厚生労働省公表の正答で採点します。科目を選んで「▶」を押すと、問題とマークシートが新しい画面で開き、答え終わるとすぐに採点されます。 |
| `/jp/kakomon/kangoshi-kokushi/` | 3 | `2022.html` | 제목 | 看護師国家試験 2022：第111回の正答と自動採点 | 看護師国家試験（看護師国試） 2022：第111回の正答と自動採点 |
| `/jp/kakomon/kangoshi-kokushi/` | 3 | `2022.html` | h1 | 看護師国家試験 2022 正答と自動採点 | 看護師国家試験（看護師国試） 2022 正答と自動採点 |
| `/jp/kakomon/kangoshi-kokushi/` | 3 | `2022.html` | 첫 줄 | 看護師国家試験 2022の過去問を厚生労働省公表の正答で採点します。科目を選んで「▶」を押すと、問題とマークシートが新しい画面で開き、答え終わるとすぐに採点されます。 | 看護師国家試験（看護師国試） 2022の過去問を厚生労働省公表の正答で採点します。科目を選んで「▶」を押すと、問題とマークシートが新しい画面で開き、答え終わるとすぐに採点されます。 |
| `/jp/kakomon/kihon-joho/` | 8 | `2017-aki.html` | 제목 | 基本情報技術者試験 2017 平成29年度秋期：午前の正答と自動採点 | 基本情報技術者試験（FE） 2017 平成29年度秋期：午前の正答と自動採点 |
| `/jp/kakomon/kihon-joho/` | 8 | `2017-aki.html` | h1 | 基本情報技術者試験 2017 平成29年度秋期 正答と自動採点 | 基本情報技術者試験（FE） 2017 平成29年度秋期 正答と自動採点 |
| `/jp/kakomon/kihon-joho/` | 8 | `2017-aki.html` | 첫 줄 | 基本情報技術者試験 2017 平成29年度秋期の過去問を独立行政法人情報処理推進機構（IPA）公表の正答で採点します。科目を選んで「▶」を押すと、問題とマークシートが新しい画面で開き、答え終わるとすぐに採点されます。 | 基本情報技術者試験（FE） 2017 平成29年度秋期の過去問を独立行政法人情報処理推進機構（IPA）公表の正答で採点します。科目を選んで「▶」を押すと、問題とマークシートが新しい画面で開き、答え終わるとすぐに採点されま |
| `/jp/kakomon/takken/` | 11 | `2017.html` | 첫 줄 | 宅建試験 2017の過去問を一般財団法人 不動産適正取引推進機構公表の正答で採点します。科目を選んで「▶」を押すと、問題とマークシートが新しい画面で開き、答え終わるとすぐに採点されます。 | 宅建試験（宅地建物取引士資格試験） 2017の過去問を一般財団法人 不動産適正取引推進機構公表の正答で採点します。科目を選んで「▶」を押すと、問題とマークシートが新しい画面で開き、答え終わるとすぐに採点されます。 |
| `/tr/sinavlar/lgs/` | 9 | `2018.html` | 첫 줄 | LGS 2018 resmî cevap anahtarı (MEB). Testinizi seçin; ▶ Kontrol et düğmesi optik formu yeni pencerede açar, so | LGS (Liselere Geçiş Sistemi) 2018 resmî cevap anahtarı (MEB). Testinizi seçin; ▶ Kontrol et düğmesi optik form |
| `/tr/sinavlar/yks-ayt/` | 9 | `2019.html` | 첫 줄 | YKS AYT 2019 resmî cevap anahtarı (ÖSYM). Testinizi seçin; ▶ Kontrol et düğmesi optik formu yeni pencerede aça | YKS AYT (Alan Yeterlilik Testleri) 2019 resmî cevap anahtarı (ÖSYM). Testinizi seçin; ▶ Kontrol et düğmesi opt |
| `/tr/sinavlar/yks-tyt/` | 10 | `2018.html` | 첫 줄 | YKS TYT 2018 resmî cevap anahtarı (ÖSYM). Testinizi seçin; ▶ Kontrol et düğmesi optik formu yeni pencerede aça | YKS TYT (Temel Yeterlilik Testi) 2018 resmî cevap anahtarı (ÖSYM). Testinizi seçin; ▶ Kontrol et düğmesi optik |

### 아르헨티나·멕시코·스페인 쪽 (13쪽, 낱말 고침)
| 주소 | 칸 | 전 | 후 | 검색 상태 |
|---|---|---|---|---|
| `/arg/calculadora-ahorro-jubilacion.html` | 설명 | Estima el capital que necesitas para complementar tu pensión (regla del 4 %) y en cuántos años lo alcanzarás. | Estimá el capital que necesitás para complementar tu jubilación (regla del 4 %) y en cuántos años lo alcanzarás. | 보류 |
| `/arg/calculadora-alquilar-o-comprar.html` | 설명 | Compara comprar una vivienda con alquilar e invertir la diferencia: patrimonio en la casa frente a inversiones. | Compará comprar una vivienda con alquilar e invertir la diferencia: patrimonio en la casa frente a inversiones. | 검색 제외 |
| `/arg/calculadora-fondo-de-emergencia.html` | 설명 | Calcula de cuánto debe ser tu fondo de emergencia (3–6 meses de gastos) y cuánto tardarás en reunirlo. | Calculá de cuánto tiene que ser tu fondo de emergencia (3–6 meses de gastos) y cuánto vas a tardar en juntarlo. | 검색 제외 |
| `/arg/calculadora-gasto-gasolina.html` | 제목 | Calculadora de gasto de gasolina – Coste del viaje por persona | Calculadora de gasto de nafta – Costo del viaje por persona | 보류 |
| `/arg/calculadora-gasto-gasolina.html` | h1 | Calculadora de gasto de gasolina | Calculadora de gasto de nafta | 보류 |
| `/arg/calculadora-gasto-gasolina.html` | 설명 | Calcula el coste de combustible de un viaje según la distancia, el consumo y el precio del litro, y repártelo entre los pasajeros. | Calculá el costo de combustible de un viaje según la distancia, el consumo y el precio del litro, y dividilo entre los pasajeros. | 보류 |
| `/arg/calculadora-inflacion.html` | 설명 | Calcula cuánto costará algo en el futuro con la inflación y cuánto valdrá realmente tu dinero. | Calculá cuánto costará algo en el futuro con la inflación y cuánto valdrá realmente tu dinero. | 보류 |
| `/arg/calculadora-interes-compuesto.html` | 제목 | Calculadora de interés compuesto – Ahorro con aportaciones mensuales | Calculadora de interés compuesto – Ahorro con aportes mensuales | 보류 |
| `/arg/calculadora-interes-compuesto.html` | 설명 | Calcula cuánto crecen tus ahorros con interés compuesto y aportaciones mensuales: saldo final, aportado e intereses, año a año. | Calculá cuánto crecen tus ahorros con interés compuesto y aportes mensuales: saldo final, aportado e intereses, año a año. | 보류 |
| `/arg/calculadora-meta-de-ahorro.html` | 설명 | Calcula cuánto debes ahorrar cada mes para llegar a tu meta en el plazo que elijas, incluyendo intereses. | Calculá cuánto tenés que ahorrar cada mes para llegar a tu meta en el plazo que elijas, incluyendo intereses. | 보류 |
| `/arg/calculadora-pago-de-deudas.html` | 설명 | Calcula en cuántos meses pagarás tu tarjeta de crédito o préstamo y cuánto pagarás de intereses. | Calculá en cuántos meses pagarás tu tarjeta de crédito o préstamo y cuánto pagarás de intereses. | 보류 |
| `/arg/calculadora-presupuesto-50-30-20.html` | 설명 | Reparte tu ingreso neto mensual con la regla 50/30/20: necesidades, deseos y ahorro. | Repartí tu ingreso neto mensual con la regla 50/30/20: necesidades, deseos y ahorro. | 보류 |
| `/arg/calculadora-tabla-amortizacion.html` | 설명 | Calcula el pago mensual de un préstamo o crédito personal y la tabla de amortización por año con intereses y saldo pendiente. | Calculá el pago mensual de un préstamo o crédito personal y la tabla de amortización por año con intereses y saldo pendiente. | 보류 |
| `/arg/dias-festivos-2027.html` | 제목 | Feriados 2027 en Argentina – puentes y fines de semana | Feriados 2027 en Argentina – fines de semana largos | **검색 열림** |
| `/arg/dias-festivos-2027.html` | h1 | Días festivos 2027 | Feriados 2027 | **검색 열림** |
| `/arg/dias-festivos-2027.html` | 설명 | Todos los feriados 2027 con fecha y día, cuenta atrás, mejores puentes, fines de semana largos, días laborables por mes y descarga para el calendario. | Todos los feriados 2027 con fecha y día, cuenta regresiva, fines de semana largos, días laborables por mes y descarga para el calendario. | **검색 열림** |
| `/es/index.html` | 제목 | Calculadoras de aguinaldo, finiquito y préstamos | Calculadoras de jubilación, despido, hipoteca y nota PAU | **검색 열림** |
| `/es/index.html` | 설명 | Calcula tu aguinaldo, finiquito, vacaciones, préstamos, interés compuesto, porcentajes, edad e IMC. Escribe tus datos y ve el resultado. | Calcula tu jubilación, la indemnización por despido, la hipoteca, el IVA, la baja laboral, la cuota de autónomos y la nota de la PAU. Escribe tus datos y ve el resultado. | **검색 열림** |
| `/mx/calculadora-gasto-gasolina.html` | 제목 | Calculadora de gasto de gasolina – Coste del viaje por persona | Calculadora de gasto de gasolina – Costo del viaje por persona | 보류 |
| `/mx/calculadora-gasto-gasolina.html` | 설명 | Calcula el coste de combustible de un viaje según la distancia, el consumo y el precio del litro, y repártelo entre los pasajeros. | Calcula el costo de combustible de un viaje según la distancia, el consumo y el precio del litro, y repártelo entre los pasajeros. | 보류 |

풀기·글쓰기 창 22쪽은 설명(첫 화면 첫 줄과 같은 글)만 바뀜, 모두 검색 제외.

(위 표의 "첫 줄만"은 정식 이름이 첫 줄·설명에만 들어간 쪽. 멕시코 전기 사용량 쪽은 결과 글 안의 낱말만 바뀌어 표에 없음. 대만은 준비 중 목록 이름만 바뀌어 표에 없음.)

## 5. 검색 노출·유사도
- 바뀐 144쪽: **검색 열림 2쪽**(`/es/` — 제목·설명, `/arg/dias-festivos-2027.html` — 제목·h1·설명·본문 낱말), **검색 제외 2쪽**(`/arg/calculadora-alquilar-o-comprar.html`·`/arg/calculadora-fondo-de-emergencia.html`, 원래 검색 제외), **보류 140쪽**(새 디자인이 만든 측정 전 쪽 또는 유사도 보류 쪽 — 시험 첫 화면 11개 모두 포함).
- 열린 2쪽은 다음 유사도 측정 때 글이 바뀐 만큼 값이 달라질 수 있음(스페인 첫 화면은 머리 부분만, 아르헨티나 공휴일 쪽은 스페인 공휴일 쪽과 겹치던 낱말이 줄어 오히려 낮아질 쪽).
- 새 디자인 뒤 유사도 단계 "kept 9233 held 6044"(이전 빌드와 같음), 광고 빼기 10,083곳(같음), 사이트맵 정리 17줄(같음).
- 전체 HTML 비교: 보류 표시·검색 제외 표시·`robots` 줄 수가 바뀐 쪽 **0**. `sitemap.xml`(3,042)·`sitemap-images.xml`(446)·`sitemap-naver.xml`(2,320) 주소 목록이 이전 빌드 `_site_final8` 과 **완전히 같음**.
- 이전 빌드와 다른 파일 1,228개(HTML, 지진·오로라 실시간 자료 쪽 제외)는 모두 위 이름 바꿈이 사이드바·카드·구조화 데이터에 퍼진 것(일본 705·브라질 456 — 사이드바 시험 목록), 그 밖 차이 없음(조각 단위 비교 697종 모두 확인). 그 밖에 바뀐 것: 검색 목록 4개(jp·br·arg·mx), 일본 시험 분야 앱 설명서 1개.

## 6. 시험 정답 대조
- `check_solve.py` 를 나라 하나씩: br·jp·us·de·tr·in·au·cl·se·pl·ar·sg·arg·ie **14번 모두 끝 코드 0, 어긋남 0**. 결과 글이 최종 검토 8(`/home/claude/rv8/cs_*.txt`)과 브라우저 닫기 경고 줄을 빼고 **같음**. 기록 `/tmp/abbr_work/cs_*.txt`.

## 7. 빌드·화면
- 배포 설정과 같은 순서(`/home/claude/rv8/base.sh` 97단계 + `rest.sh` 4단계), 보통 복사, `flock /tmp/rd_build.lock` 안에서. 고친 것 반영 때문에 세 번 빌드, **세 번 모두 101단계 끝 코드 0**. 빌드가 다시 쓴 `build/new_pages.json` 은 되돌렸고 저장소 안 임시 유사도 파일은 지움.
- 화면: 마지막 빌드를 사이트 주소로 띄워 29쪽 × 390·1280(시험 첫 화면 11개 나라, 시험별 목록 8개, 회차 2개, 아르헨티나 5쪽, 멕시코·스페인). 화면보다 넓은 요소 0, 가로 스크롤 0, 잘린 글 0, 페이지 오류 0, 사이트 안 404 0, h1 하나. 사진 `/home/claude/redesign_shots/abbr/`(모음 `sheet_390_top.png`) 직접 봄 — 길어진 h1(예: "Encceja (Exame Nacional para Certificação…) provas anteriores 2022–2026")은 휴대폰에서 4줄로 줄바꿈되고 잘리지 않음.
- 미국·인도 쪽에서 잡힌 한글은 원래 꼬리말 링크 "홍라이프 (Korean)" 뿐(이전 빌드와 같음).
- 확인용 빌드 `/home/claude/_site_abbr` 는 검사 뒤 지웠음. `_site_final8`·`_site` 는 그대로.

## 8. 남은 것 (이번에 손대지 않음)
- 원래 있던 긴 회차 제목: Encceja 회차 제목 137~272자, OAB 회차 125~128자(이번에 13자 줄었지만 caderno 이름이 길어서). 회차 이름 정리는 따로 필요.
- 아르헨티나 공휴일 쪽 설정의 `"lang":"es"`(달력 스크립트 언어) — 날짜 글이 스페인어로 나오는 것은 같은 말이라 그대로.
- 말레이시아 시험 첫 화면 제목에 SPM 없음(SPM 계산기·공개 시험이 없어서).

## 9. 바뀐 파일 (저장소 /home/claude/honglifecalc, 커밋 안 함)
- 엔진: `build/pages/gen_exams.py`, `build/redesign/patch_redesign.py`
- 데이터 스크립트: `build/redesign/data/_make_{arg,es,fr,id,in,mx,my,ng,nl,tr,tw,vn,za}.py`
- 데이터: `build/redesign/data/{arg,br,es,fr,id,in,jp,mx,nl,tr,tw,us,vn}.json`
- 보고서: `build/redesign/REPORT_ABBR_WORDS.md`
- 빼야 할 것: `build/__pycache__/`(원래부터 바뀐 `.pyc`), `build/exams/_add/`·`_add2/`·`_backup/`(원래부터 있던 것).
