# 시험 정답 자료 검토 보고서 (2026-12-23)

검토 대상: `build/exams/<나라>/<시험>.json` 123개 파일, 회차 339개, 정답이 들어 있는 회차 146개.
점검 도구: `/tmp/review/check.py` (형식 자동 점검), `/tmp/review/cmp.py` (공식 정답과 문항별 대조), `/tmp/review/years.py` (연도 표), `/tmp/review/report.py`·`ready.py` (이 보고서 표 생성). 도구는 사이트 폴더 밖에 있고, 사이트 코드는 건드리지 않았으며 커밋·푸시도 하지 않았다.

## 1. 한눈에 보기

- 공식 출처와 직접 대조한 시험 16개, 대조한 문항 약 2,400개.
- **글자를 잘못 옮긴 곳은 1곳 발견**: 宅建 令和7年度 問32·問34 (서로 밀려 들어간 오류). 공식 PDF를 두 번 읽어 같은 값이 나와 고쳤다.
- **표기 방식 때문에 고친 곳 2곳**: 宅建 令和8年度 問27 ("23" → "2|3", 둘 중 어느 쪽이든 정답), 薬剤師 問92·問199 ("?" → "-", 공식 문서상 채점에서 제외).
- **새로 채운 곳 1곳**: YKS AYT 2024 국어·사회-1 40문항 (공식 PDF 두 번 읽어 같음).
- 나머지 대조 결과는 모두 일치: ENEM 360문항, NEET 240문항, 医師 125문항, 看護師 150문항, 薬剤師 100문항, TYT 125문항, AYT 80문항, 治安警察(Guardia Civil) 300문항, Heilpraktiker 120문항, 세관중개사 80문항, PAES 120문항, ENAMED 130문항, QCE 생물 20문항, 스웨덴 대학시험 160문항, 基本情報 20문항.
- 대조 못 한 것: 대만 學測 최종 답안(공식 목록에 최종 파일이 있지만 이 작업 환경에서 열리지 않음), 看護師 4문항 처리 방식(글자 추출로는 판단 불가), 薬剤師 287번(공식 문서에 정답 번호 없음).
- 웹 읽기 사용 약 45회 (한도 60회 안).

## 2. 형식 자동 점검 결과 (`check.py`)

점검 항목: 읽을 수 있는 파일인지, 필수 항목이 있는지, 정답 길이와 문항 수가 같은지, 보기 글자 밖의 글자가 있는지(`*`·`-`·`?`·`0`은 허용), 무효 문항 번호가 문항 범위 안인지, 라이선스 등급이 재게시를 허락하지 않는데 재게시 표시가 켜져 있는지, 정답이 있는데 출처 주소가 비어 있는지.

- 파일 읽기 오류: 없음. 필수 항목 빠짐: 없음.
- 정답 길이 ≠ 문항 수: **없음** (ENEM 2일차처럼 91번부터 시작하는 경우는 구간으로 계산해 맞음).
- 재게시 표시가 라이선스와 어긋남: **없음**.
- 라이선스 등급이 규칙 밖 값("?", "○?")인 파일 11개: 아르헨티나 의사 수련 시험, 브라질 회계사·통합공무원·검정고시·변호사·외국의대 시험, 이집트 고교 졸업 시험, 인도 우타르프라데시 공무원 시험, 일본 공인회계사 단답식, 대만 會考, 베트남 고교 졸업 시험 → 모두 정답이 없어 당장 문제는 없지만, 정답을 채우기 전에 등급을 정해야 함.
- 정답은 있는데 공식 주소(official_url)가 빈 파일: ENAMED, 콜롬비아 Saber 11, 뉴욕 Regents 영어.
- 회차에 문항 구간이 없어 문항 수를 확인할 수 없는 파일: 基本情報, 宅建, 대만 學測 (정답 길이로만 판단됨 → 구간 추가 권장).
- 보기 글자 밖의 글자: 医師(숫자 입력 문항, 정상), 대만 數學(숫자 채우기 칸, 정상), Saber 11 영어(문항마다 보기 수가 달라 E·F·G 사용, 정상), Heilpraktiker 심리치료 2025 A조 "B+1of:ACDE" 특수 표기.

## 3. 스키마 밖 필드와 통일 형식 권고

### 3-1. 지금 쓰이는 스키마 밖 필드

| 필드 | 쓰는 파일 | 뜻 |
|---|---|---|
| key_items | 독일 Heilpraktiker 2개 | 문항별 정답 목록. "BE"=둘 다 골라야 정답, "A\|C"=둘 중 하나, "2of:ADE"=셋 중 둘, "*"=아무거나 정답 |
| key_multi | 덴마크 변호사 시험 | 문항별 정답 조합(소문자, 여러 개 골라야 정답) |
| multi_correct | 인도 NEET | {문항: "정답들"} — 둘 중 어느 것이든 정답. 정답 칸에는 첫 번째 답만 있음 |
| withdrawn | 인도 CLAT | 철회 문항(만점에서 뺌) |
| pilot_items | 칠레 PAES | 점수에 안 들어가는 시험 문항 |
| key_slots | 대만 學測 수학 | 칸 이름 목록(13-1, 13-2 … 숫자 채우기 칸) |
| key_status_local | 대만 學測 | 참고 답안인지 최종 답안인지 |
| n_items, n_questions, n_term | 독일·인도·네덜란드 | 문항 수 |
| scale_table | 칠레·싱가포르·남아공 | 원점수→환산점수 표 |
| options_note_local | 콜롬비아 | 문항별 보기 수 메모 |
| paper_total_marks, correct_marks, pass_rule, calc_spec, aps_spec, points_table, rank_rule, state_links, exam_code, format_src | 여러 곳 | 배점·합격선·계산 규칙 메모 |

같은 기호가 시험마다 다른 뜻으로 쓰이는 것이 가장 큰 위험이다.
- "23" 같은 두 글자: 일본 국가시험·독일에서는 **둘 다 골라야** 정답인데, 宅建·NEET에서는 **둘 중 하나**만 맞아도 정답.
- 무효 목록(annulled)·"*": ENEM·NEET에서는 **전원 정답**인데, PAES 54번·CLAT·薬剤師 92/199는 **채점에서 빼고 만점을 줄이는** 처리.

### 3-2. 권고하는 하나의 형식 (생성기용)

정답은 **문항마다 문자열 하나씩 넣은 배열** 하나로 통일한다. 정답 칸 이름은 그대로 `key`.

| 표기 | 뜻 | 예 |
|---|---|---|
| "C" | 정답 하나 | |
| "CE" | 적힌 글자를 **모두** 골라야 정답 | 일본 医師 A013, Heilpraktiker |
| "2\|3" (세로줄 기호로 구분) | 적힌 것 중 **어느 것이든** 하나 고르면 정답 | 宅建 問27, NEET 복수정답 |
| "2of:ADE" | 적힌 것 중 **정해진 개수**를 고르면 정답 | Heilpraktiker 52번 |
| "*" | 무효 — **전원 정답** 처리 | ENEM 무효 문항, NEET 드롭 |
| "-" | **채점 제외** — 누구도 점수 없음, 만점에서 뺌 | PAES 삭제 문항, CLAT 철회, 薬剤師 92·199, 學測 서술 칸 |
| "?" | 공식 출처에서 아직 확인 못 함 → 이 회차는 공개하지 않음 | |
| "040" 같은 숫자 | 숫자 입력 문항 | 医師 A074 |

함께 정리할 것:
1. 지금의 `key_items`, `key_multi`는 `key`로 옮기고 지운다. NEET `multi_correct`는 해당 문항을 "2|3" 형태로 `key`에 합치고 지운다. CLAT `withdrawn`과 PAES 삭제 문항은 `key` 안의 "-"로 바꾼다. 무효 목록(annulled)은 "*" 문항 번호 목록으로만 남기거나 생성기가 `key`에서 만들어 쓰게 한다.
2. 점수에 안 들어가는 시험 문항(PAES pilot_items)은 따로 목록으로 유지해도 되지만, 채점에 영향을 주므로 `key`에서는 "-"로 표시하는 편이 단순하다.
3. 보기 수가 문항마다 다르면 `options` 대신 문항별 보기 목록(예: `options_per_item`)을 두고, 숫자 채우기 칸은 `key_slots`(칸 이름 배열, `key`와 길이 같게)를 공식 필드로 인정한다.
4. 문항 수는 `sections`의 처음·끝 번호로만 계산한다(`n_items`·`n_questions`·`n_term`은 없애거나 `sections`로 옮김). 모든 회차에 `sections`를 넣는다.
5. 외국어 선택 문항(ENEM 1~5번), 선택 과목(TYT 사회 61~65번)은 `key_variants`에 "구간:이름" 형태로 두고 생성기가 선택 창을 만든다.
6. 참고 답안/최종 답안 구분(`key_status_local`)은 모든 시험에 쓸 수 있게 공식 필드로 올리고, 참고 답안이면 공개하지 않는다.

## 4. 나라별 검토 표

"정답 채움"은 정답(또는 문항별 정답 목록)이 들어 있는 회차 수. "이번에 대조 안 함"은 수집 작업의 기록만 있고 이번 검토에서 공식 출처와 다시 맞춰 보지 않은 것.

### ae

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| EmSAT – اختبار الإمارات القياسي (`ae/emsat.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### ar

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| اختبار القدرات العامة (`ar/qudurat.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### arg

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Examen Único de ingreso a residencias (Medicina) (`arg/examen-unico-residencias.json`) | 4 | 0 | 정답 없음(대조할 것 없음) | 없음 | 라이선스 등급 값이 규칙 밖: '?' |

### at

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| MedAT (Aufnahmetest Medizin) (`at/medat.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Standardisierte Reife- und Diplomprüfung (Zentralmatura) – Deutsch (`at/zentralmatura-deutsch.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Standardisierte Reife- und Diplomprüfung (Zentralmatura) – Englisch (lebende Fremdsprache) (`at/zentralmatura-englisch.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Standardisierte Reife- und Diplomprüfung (Zentralmatura) – Mathematik AHS (`at/zentralmatura-mathematik-ahs.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### au

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Biology (`au/qce-biology.json`) | 6 | 5 | 2025 1부 20문항 대조, 일치 | 없음 | 2023 정답 없음 |
| Chemistry (`au/qce-chemistry.json`) | 6 | 5 | 이번에 대조 안 함 | 없음 | - |
| General Mathematics (`au/qce-general-mathematics.json`) | 6 | 2 | 이번에 대조 안 함 | 없음 | - |
| Mathematical Methods (`au/qce-mathematical-methods.json`) | 12 | 10 | 이번에 대조 안 함 | 없음 | - |
| Physics (`au/qce-physics.json`) | 6 | 5 | 이번에 대조 안 함 | 없음 | - |
| Specialist Mathematics (`au/qce-specialist-mathematics.json`) | 12 | 8 | 이번에 대조 안 함 | 없음 | - |

### be

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Toelatingsexamen arts en tandarts (`be/toelatingsexamen-arts-tandarts.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### br

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Exame de Suficiência CFC (`br/cfc-exame-suficiencia.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 라이선스 등급 값이 규칙 밖: '?' |
| Concurso Nacional Unificado (CNU) (`br/cnu.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 라이선스 등급 값이 규칙 밖: '?' |
| Enamed (`br/enamed.json`) | 2 | 2 | 1권 100문항, 2권 1~30 대조, 일치. 통계 부적합 제외 문항 1권 4개·2권 3개는 공식 표기 그대로 맞음 | 없음 | 공식 주소 칸 비어 있음; 정답 있는데 공식 주소 칸 비어 있음 |
| Encceja (`br/encceja.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 라이선스 등급 값이 규칙 밖: '?' |
| ENEM (`br/enem.json`) | 24 | 24 | 2025 1일 1권(90)·2일 7권(90), 2026 1일 1권(90)·2일 5권(90) = 360문항 대조, 전부 일치(무효 문항 포함) | 없음 | 2024 회차는 대조 안 함. 외국어 1~5번은 외국어 선택 정답 칸으로 따로 있음 — 생성기 처리 필요 |
| Exame de Ordem Unificado – 1ª fase (`br/oab-1-fase.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 라이선스 등급 값이 규칙 밖: '?' |
| Revalida (`br/revalida.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 라이선스 등급 값이 규칙 밖: '?' |

### ca

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| English Language Arts 30–2 Diploma Examination (`ca/alberta-diploma-english-30-2.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Medical Council of Canada Qualifying Examination (MCCQE) Part I (`ca/mccqe-part-1.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Ontario Secondary School Literacy Test (OSSLT) (`ca/osslt.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### ch

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Eignungstest für das Medizinstudium (EMS) (`ch/ems.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### cl

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| PAES (Prueba de Acceso a la Educación Superior) (`cl/paes.json`) | 3 | 3 | 독해 65문항, 수학2 55문항 대조, 일치(점수 제외 문항·삭제 문항 54 포함) | 없음 | 무효 목록이 여기서는 "삭제(채점 제외)" 뜻 → 다른 시험의 "전원 정답"과 의미가 다름 |

### co

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Examen Saber 11.° (`co/saber-11.json`) | 5 | 5 | 이번에 대조 안 함 | 없음 | 정답 있는데 공식 주소 칸 비어 있음; 정답에 보기 밖 글자: {'E': 1, 'G': 1}; 정답에 보기 밖 글자: {'F': 1} |

### de

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Abitur (Allgemeine Hochschulreife) (`de/abitur.json`) | 2 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Heilpraktikerüberprüfung (allgemein) – schriftliche Kenntnisüberprüfung (`de/heilpraktiker-allgemein.json`) | 4 | 4 | 2026-03 A조 60문항, 2025-10 A조 60문항 대조, 일치 | 없음 | 정답 칸이 비어 있고 문항별 정답 목록에만 정답이 있음. "A|C"(둘 중 하나), "2of:ADE"(셋 중 둘) 같은 특수 표기 → 통일 형식으로 옮겨야 함 |
| Heilpraktikerüberprüfung (beschränkt auf das Gebiet der Psychotherapie) – schriftliche Kenntnisüberprüfung (`de/heilpraktiker-psychotherapie.json`) | 4 | 4 | 이번에 대조 안 함 | 없음 | 문항별 정답 목록에 보기 밖 글자: {'1': 1} |

### dk

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Advokateksamen (skriftlig prøve) (`dk/advokateksamen.json`) | 7 | 3 | 이번에 대조 안 함 | 없음 | - |

### eg

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| امتحانات شهادة إتمام الدراسة الثانوية العامة (`eg/thanaweya-amma.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 라이선스 등급 값이 규칙 밖: '?' |

### es

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Cuerpo General Auxiliar de la Administración del Estado (`es/age-auxiliar-administrativo.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Cuerpo de Ayudantes de Instituciones Penitenciarias (`es/ayudantes-instituciones-penitenciarias.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Ingreso en la Escala de Cabos y Guardias de la Guardia Civil (`es/guardia-civil-cabos-guardias.json`) | 6 | 6 | 지식 A·B 각 100, 영어 A 20, 적성 A 80 = 300문항 대조, 전부 일치 | 대조일 기록 | 예비 문항 101~105(B C D B D)가 정답에 없음. 영어 B·적성 B 대조 안 함 |
| MIR (Formación Sanitaria Especializada · Medicina) (`es/mir.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Prueba de Acceso a la Universidad (PAU) · Comunidad de Madrid (`es/pau-madrid.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Policía Nacional · Escala Básica (`es/policia-nacional-escala-basica.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Vigilantes de Seguridad y Escoltas Privados (pruebas de habilitación) (`es/vigilantes-de-seguridad.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### fr

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Baccalauréat général · Épreuve anticipée de français (écrit) (`fr/bac-francais.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Baccalauréat général · Philosophie (`fr/bac-philosophie.json`) | 2 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Diplôme national du brevet (DNB) (`fr/dnb.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Concours de gardien de la paix (`fr/gardien-de-la-paix.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### hk

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| 香港中學文憑考試（HKDSE） (`hk/hkdse.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### id

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Seleksi Kompetensi Dasar (SKD) CPNS (`id/skd-cpns.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| SKD Seleksi Sekolah Kedinasan (`id/skd-sekolah-kedinasan.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### ie

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Leaving Certificate — CAO points (`ie/leaving-cert-cao-points.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### in

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| CBSE Secondary School Examination (Class X) (`in/cbse-class-10.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| CBSE Senior School Certificate Examination (Class XII) (`in/cbse-class-12.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Common Law Admission Test (CLAT) — UG (`in/clat.json`) | 4 | 4 | 최종 정답 공지 확인: 학부는 가답안=최종, 119점 만점 | 남은 메모에 최종 공지 주소 추가 | 문항 대조는 안 함(이전 작업이 A조 두 번 읽음) |
| Central Teacher Eligibility Test (CTET) (`in/ctet.json`) | 8 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| CUET (UG) (`in/cuet-ug.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Graduate Aptitude Test in Engineering (GATE) (`in/gate.json`) | 6 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| JEE (Main) (`in/jee-main.json`) | 2 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| NEET (UG) (`in/neet-ug.json`) | 12 | 11 | 2026 재시험 50번 세트 1~60, 60번 세트 1~180 = 240문항 대조, 전부 일치(복수정답 38번·36번은 복수정답 칸과 일치) | 60번 세트 대조일 기록 | 70·80번 세트 대조 날짜 있음(이전 작업), 2024·2023 대조 날짜 없음, 2022 정답 없음 |
| उत्तर प्रदेश पुलिस आरक्षी (नागरिक पुलिस) सीधी भर्ती (`in/up-police-constable.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| सम्मिलित राज्य/प्रवर अधीनस्थ सेवा (प्रारम्भिक) परीक्षा (`in/uppsc-pcs-prelims.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 라이선스 등급 값이 규칙 밖: '○?' |
| Civil Services (Main) Examination (`in/upsc-cse-mains.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Civil Services (Preliminary) Examination (`in/upsc-cse-prelims.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### it

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Concorso Allievi Carabinieri (`it/carabinieri-allievi.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Esame di Stato (Maturità) · Prima prova scritta (`it/maturita-prima-prova.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Concorso Allievi Agenti della Polizia di Stato (`it/polizia-allievi-agenti.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Concorso Vigili del Fuoco (`it/vigili-del-fuoco.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### jp

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| 医師国家試験 (`jp/ishi-kokushi.json`) | 1 | 1 | A001~A075, B001~B050 = 125문항 대조, 전부 일치(숫자 입력 문항 A074 "040"·A075 "315" 포함) | 없음 | C~F 블록은 대조 안 함. 숫자 입력 문항 때문에 보기 글자 밖 값이 있음(정상); 정답에 보기 밖 글자: {'4': 1, '3': 1, '1': 1, '5': 1, '2': 1, '8': 1} |
| 公認会計士試験 短答式試験 (`jp/kaikeishi-tantou.json`) | 4 | 0 | 정답 없음(대조할 것 없음) | 없음 | 라이선스 등급 값이 규칙 밖: '○?' |
| 看護師国家試験 (`jp/kangoshi-kokushi.json`) | 1 | 1 | A001~A120, B001~B030 = 150문항 대조, 기록과 일치 | 없음 | 午前 32(정답칸 빈칸)·80(4 옆에 5가 함께 보임)의 처리 방식, 90번 "42", 午後 9번 옆 "5"를 글자 추출로는 확정 못 함 → 원본 PDF를 눈으로 확인 필요. 지금 80번은 무효(전원 정답)로 되어 있는데 실제로는 "4 또는 5 정답"일 수 있음 |
| 基本情報技術者試験（FE） (`jp/kihon-joho.json`) | 6 | 6 | 令和8 科目A 20문항 대조, 일치 | 없음 | 회차에 문항 구간 없음; 문항 구간 없음, 정답 길이 20; 문항 구간 없음, 정답 길이 6 |
| 大学入学共通テスト (`jp/kyotsu-test.json`) | 18 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| 宅地建物取引士資格試験 (`jp/takken.json`) | 2 | 2 | 令和8 50문항, 令和7 50문항 대조 | 令和7 問32 3→2, 問34 4→3 (공식 PDF 두 번 읽어 같음). 令和8 問27 "23"→"2|3"(둘 중 어느 것이든 정답) | 회차에 문항 구간 없음; 문항 구간 없음, 정답 길이 50 |
| 薬剤師国家試験 (`jp/yakuzaishi-kokushi.json`) | 1 | 1 | 1~60, 91~130 = 100문항 대조, 일치. 공식 처리 문서로 92·199·287 확인 | 92·199번 "?"→"-"(공식: 채점 대상에서 제외) | 287번은 공식 문서에 "여러 선택지를 정답 처리"라고만 있고 어느 번호인지 없음 → "?" 남김 |

### mx

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| ENARM (Examen Nacional para Aspirantes a Residencias Médicas) (`mx/enarm.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| EXANI-II (`mx/exani-ii.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### my

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Sijil Pelajaran Malaysia (SPM) (`my/spm.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### ng

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Unified Tertiary Matriculation Examination (UTME) (`ng/jamb-utme.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| West African Senior School Certificate Examination (WASSCE) (`ng/waec-wassce.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### nl

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Centraal examen vwo · Nederlands (`nl/centraal-examen-vwo-nederlands.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### no

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Poengberegning – Samordna opptak (skolepoeng og konkurransepoeng) (`no/samordna-opptak-poeng.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### nz

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| NCEA — university rank score (`nz/ncea-rank-score.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### ph

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Bar Examinations (`ph/bar-exam.json`) | 2 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Career Service Examination – Pen and Paper Test (CSE-PPT) (`ph/civil-service-exam.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Licensure Examination for Professional Teachers (LEPT/LET) (`ph/let.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### pl

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Egzamin ósmoklasisty (`pl/egzamin-osmoklasisty.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Egzamin wstępny na aplikacje prawnicze (adwokacka, radcowska, notarialna, komornicza) (`pl/egzamin-wstepny-aplikacje.json`) | 7 | 3 | 이번에 대조 안 함 | 없음 | - |
| Lekarski Egzamin Końcowy (LEK) (`pl/lek.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Egzamin na maklera papierów wartościowych (`pl/makler-papierow-wartosciowych.json`) | 5 | 1 | 이번에 대조 안 함 | 없음 | - |
| Egzamin maturalny (`pl/matura.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### pt

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Exames Finais Nacionais do Ensino Secundário (`pt/exames-nacionais.json`) | 1 | 1 | 이번에 대조 안 함 | 없음 | - |
| Prova Nacional de Acesso à Formação Especializada (PNA) (`pt/prova-nacional-de-acesso.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### ru

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Единый государственный экзамен (ЕГЭ) (`ru/ege.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Основной государственный экзамен (ОГЭ) (`ru/oge.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### se

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Högskoleprovet (`se/hogskoleprovet.json`) | 16 | 1 | 2020 가을 160문항 대조, 일치 | 없음 | 나머지 15회차 정답 없음 |

### sg

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Singapore-Cambridge GCE O-Level (`sg/o-level.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Primary School Leaving Examination (PSLE) (`sg/psle.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### tr

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| KPSS Lisans – Genel Yetenek / Genel Kültür (`tr/kpss-lisans.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| YKS – Alan Yeterlilik Testleri (AYT) (`tr/yks-ayt.json`) | 4 | 4 | 2024 수학 40·과학 40 대조 일치 | 국어·사회-1 40문항 정답을 공식 PDF 두 번 읽어 새로 채움 | 2025·2026 없음 |
| YKS – Temel Yeterlilik Testi (TYT) (`tr/yks-tyt.json`) | 3 | 1 | 2024 125문항 전부 대조, 일치 | 없음 | 사회 41~65는 25문항인데 61~65는 종교 대신 철학 선택 문항 → 수험자는 20문항만 품. 생성기에서 선택 구간 처리 필요. 2025·2026 정답 없음 |

### tw

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| 專門職業及技術人員普通考試導遊人員、領隊人員考試 (`tw/daoyou-lingdui.json`) | 6 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| 特種考試地方政府公務人員考試 (`tw/difang-teikao.json`) | 9 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| 公務人員高等考試三級考試暨普通考試 (`tw/gaopu-kao.json`) | 10 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| 國中教育會考 (`tw/huikao.json`) | 2 | 0 | 정답 없음(대조할 것 없음) | 없음 | 라이선스 등급 값이 규칙 밖: '?' |
| 公務人員特種考試警察人員、一般警察人員考試 (`tw/jingcha-teikao.json`) | 4 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| 公務人員特種考試司法官考試（第一試）、專門職業及技術人員高等考試律師考試（第一試） (`tw/sifaguan-lushi-1.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| 學科能力測驗 (`tw/xueche.json`) | 12 | 10 | 대조 못 함 | 없음 | 공식 목록 페이지에 115학년도 6과목 모두 최종 "答案" 파일이 따로 있음(지금 정답 출처는 "參考答案" 파일). 최종 파일 주소가 이 작업 환경에서 열리지 않아 대조 못 함 → 115 國綜·數B·社會·自然, 114 國綜·自然은 최종 답안과 대조 전까지 공개 보류; 문항 구간 없음, 정답 길이 50; 문항 구간 없음, 정답 길이 36; 정답에 보기 밖 글자: {'2': 4, '1': 6, '3': 5, '5': 2, '9': 1, '4': 1} |

### uk

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| A-level (AQA) — grade boundaries (`uk/a-level-grade-boundaries-aqa.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| GCSE English Language (AQA 8700) (`uk/gcse-english-language-aqa-8700.json`) | 2 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| GCSE (AQA) — grade boundaries (`uk/gcse-grade-boundaries-aqa.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### us

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| ACT (`us/act.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Air Force Officer Qualifying Test (AFOQT) (`us/afoqt.json`) | 1 | 1 | 이번에 대조 안 함 | 없음 | - |
| Amateur Radio License Exam (NCVEC Question Pools) (`us/amateur-radio-license-exam.json`) | 3 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| AP English Language and Composition (`us/ap-english-language.json`) | 5 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| California Bar Examination (`us/california-bar-exam.json`) | 5 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| CBP Officer Entrance Examination (`us/cbp-officer-entrance-exam.json`) | 2 | 2 | 이번에 대조 안 함 | 없음 | - |
| Customs Broker License Exam (CBLE) (`us/customs-broker-license-exam.json`) | 7 | 2 | 2024-10 80문항 대조, 일치 | 없음 | 2025-10·2023·2019·2018 회차는 정답 없음 |
| FAA Airman Knowledge Test (`us/faa-airman-knowledge-test.json`) | 4 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Special Enrollment Examination (SEE) (`us/irs-special-enrollment-examination.json`) | 3 | 3 | 이번에 대조 안 함 | 없음 | - |
| LSAT (`us/lsat.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| Regents Examination in Algebra I (`us/ny-regents-algebra-1.json`) | 14 | 3 | 이번에 대조 안 함 | 없음 | - |
| Regents Examination in English Language Arts (`us/ny-regents-english-language-arts.json`) | 3 | 1 | 이번에 대조 안 함 | 없음 | 정답 있는데 공식 주소 칸 비어 있음 |
| SAT (`us/sat.json`) | 0 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |
| STAAR Algebra I (End-of-Course) (`us/texas-staar-algebra-1.json`) | 2 | 1 | 이번에 대조 안 함 | 없음 | - |

### vn

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| Kỳ thi tốt nghiệp THPT (`vn/thpt-tot-nghiep.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 라이선스 등급 값이 규칙 밖: '?' |

### za

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| National Senior Certificate (NSC) (`za/nsc.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |

### zh

| 시험 | 회차 수 | 정답 채움 | 검증 결과 | 고친 것 | 남은 문제 |
|---|---|---|---|---|---|
| 普通高等学校招生全国统一考试（高考） (`zh/gaokao.json`) | 1 | 0 | 정답 없음(대조할 것 없음) | 없음 | 정답 미수집 |


## 5. 공개 가능 여부

기준: 정답이 들어 있는 모든 회차에 대조 날짜가 있고, "?" 문항이 없고, 라이선스가 ◎·○·△ 중 하나. ◎·○이면서 재게시 표시가 켜져 있으면 시험지까지 우리 서버에 올릴 수 있고, △이면 시험지는 공식 주소로 연결하고 채점만 한다. 이번 검토에서 직접 대조하지 않은 시험은 수집 작업의 대조 날짜가 있어도 보류로 분류했다(대조 범위는 각 줄에 적음 — 일부 회차만 대조한 시험은 나머지 회차를 한 번 더 보는 것이 안전).

#### 바로 공개 가능 — 시험지 재게시까지 가능(◎·○)
- Biology (`au/qce-biology.json`) — 라이선스 ○, 정답 회차 5개 중 대조일 있음 5개, 검토 에이전트가 공식 출처와 직접 대조 (대조 범위: 2025 1부 20문항 대조, 일치)
- Enamed (`br/enamed.json`) — 라이선스 ○, 정답 회차 2개 중 대조일 있음 2개, 검토 에이전트가 공식 출처와 직접 대조 (대조 범위: 1권 100문항, 2권 1~30 대조, 일치. 통계 부적합 제외 문항 1권 4개·2권 3개는 공식 표기 그대로 맞음)
- ENEM (`br/enem.json`) — 라이선스 ○, 정답 회차 24개 중 대조일 있음 24개, 검토 에이전트가 공식 출처와 직접 대조 (대조 범위: 2025 1일 1권(90)·2일 7권(90), 2026 1일 1권(90)·2일 5권(90) = 360문항 대조, 전부 일치(무효 문항 포함))
- 医師国家試験 (`jp/ishi-kokushi.json`) — 라이선스 ○, 정답 회차 1개 중 대조일 있음 1개, 검토 에이전트가 공식 출처와 직접 대조 (대조 범위: A001~A075, B001~B050 = 125문항 대조, 전부 일치(숫자 입력 문항 A074 "040"·A075 "315" 포함))
- 基本情報技術者試験（FE） (`jp/kihon-joho.json`) — 라이선스 ○, 정답 회차 6개 중 대조일 있음 6개, 검토 에이전트가 공식 출처와 직접 대조 (대조 범위: 令和8 科目A 20문항 대조, 일치)
- Customs Broker License Exam (CBLE) (`us/customs-broker-license-exam.json`) — 라이선스 ◎, 정답 회차 2개 중 대조일 있음 2개, 검토 에이전트가 공식 출처와 직접 대조 (대조 범위: 2024-10 80문항 대조, 일치)

#### 바로 공개 가능 — 링크+채점만(△, 시험지는 공식 주소로 연결)
- PAES (Prueba de Acceso a la Educación Superior) (`cl/paes.json`) — 라이선스 △, 정답 회차 3개 중 대조일 있음 3개, 검토 에이전트가 공식 출처와 직접 대조 (대조 범위: 독해 65문항, 수학2 55문항 대조, 일치(점수 제외 문항·삭제 문항 54 포함))
- Heilpraktikerüberprüfung (allgemein) – schriftliche Kenntnisüberprüfung (`de/heilpraktiker-allgemein.json`) — 라이선스 △, 정답 회차 4개 중 대조일 있음 4개, 검토 에이전트가 공식 출처와 직접 대조 (대조 범위: 2026-03 A조 60문항, 2025-10 A조 60문항 대조, 일치)
- 宅地建物取引士資格試験 (`jp/takken.json`) — 라이선스 △, 정답 회차 2개 중 대조일 있음 2개, 검토 에이전트가 공식 출처와 직접 대조 (대조 범위: 令和8 50문항, 令和7 50문항 대조)
- Högskoleprovet (`se/hogskoleprovet.json`) — 라이선스 △, 정답 회차 1개 중 대조일 있음 1개, 검토 에이전트가 공식 출처와 직접 대조 (대조 범위: 2020 가을 160문항 대조, 일치)
- YKS – Alan Yeterlilik Testleri (AYT) (`tr/yks-ayt.json`) — 라이선스 △, 정답 회차 4개 중 대조일 있음 4개, 검토 에이전트가 공식 출처와 직접 대조 (대조 범위: 2024 수학 40·과학 40 대조 일치)
- YKS – Temel Yeterlilik Testi (TYT) (`tr/yks-tyt.json`) — 라이선스 △, 정답 회차 1개 중 대조일 있음 1개, 검토 에이전트가 공식 출처와 직접 대조 (대조 범위: 2024 125문항 전부 대조, 일치)

#### 아직 공개 보류
- Chemistry (`au/qce-chemistry.json`) — 라이선스 ○, 정답 회차 5개 중 대조일 있음 5개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- General Mathematics (`au/qce-general-mathematics.json`) — 라이선스 ○, 정답 회차 2개 중 대조일 있음 2개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- Mathematical Methods (`au/qce-mathematical-methods.json`) — 라이선스 ○, 정답 회차 10개 중 대조일 있음 10개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- Physics (`au/qce-physics.json`) — 라이선스 ○, 정답 회차 5개 중 대조일 있음 5개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- Specialist Mathematics (`au/qce-specialist-mathematics.json`) — 라이선스 ○, 정답 회차 8개 중 대조일 있음 8개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- Examen Saber 11.° (`co/saber-11.json`) — 라이선스 △, 정답 회차 5개 중 대조일 있음 5개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- Heilpraktikerüberprüfung (beschränkt auf das Gebiet der Psychotherapie) – schriftliche Kenntnisüberprüfung (`de/heilpraktiker-psychotherapie.json`) — 라이선스 △, 정답 회차 4개 중 대조일 있음 4개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- Advokateksamen (skriftlig prøve) (`dk/advokateksamen.json`) — 라이선스 △, 정답 회차 3개 중 대조일 있음 3개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- Ingreso en la Escala de Cabos y Guardias de la Guardia Civil (`es/guardia-civil-cabos-guardias.json`) — 라이선스 ○, 정답 회차 6개 중 대조일 있음 4개, 검토 에이전트가 공식 출처와 직접 대조 (대조 범위: 지식 A·B 각 100, 영어 A 20, 적성 A 80 = 300문항 대조, 전부 일치) → 보류 사유: 대조일 없는 회차 있음
- Common Law Admission Test (CLAT) — UG (`in/clat.json`) — 라이선스 △, 정답 회차 4개 중 대조일 있음 4개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- NEET (UG) (`in/neet-ug.json`) — 라이선스 △, 정답 회차 11개 중 대조일 있음 7개, 검토 에이전트가 공식 출처와 직접 대조 (대조 범위: 2026 재시험 50번 세트 1~60, 60번 세트 1~180 = 240문항 대조, 전부 일치(복수정답 38번·36번은 multi_correct와 일치)) → 보류 사유: 대조일 없는 회차 있음
- 看護師国家試験 (`jp/kangoshi-kokushi.json`) — 라이선스 ○, 정답 회차 1개 중 대조일 있음 1개, 검토 에이전트가 공식 출처와 직접 대조 (대조 범위: A001~A120, B001~B030 = 150문항 대조, 기록과 일치) → 보류 사유: 午前 32·80·90, 午後 9 처리 확인 전
- 薬剤師国家試験 (`jp/yakuzaishi-kokushi.json`) — 라이선스 ○, 정답 회차 1개 중 대조일 있음 1개, 검토 에이전트가 공식 출처와 직접 대조 (대조 범위: 1~60, 91~130 = 100문항 대조, 일치. 공식 처리 문서로 92·199·287 확인) → 보류 사유: 287번 정답 미확정
- Egzamin wstępny na aplikacje prawnicze (adwokacka, radcowska, notarialna, komornicza) (`pl/egzamin-wstepny-aplikacje.json`) — 라이선스 ○, 정답 회차 3개 중 대조일 있음 3개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- Egzamin na maklera papierów wartościowych (`pl/makler-papierow-wartosciowych.json`) — 라이선스 △, 정답 회차 1개 중 대조일 있음 1개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- Exames Finais Nacionais do Ensino Secundário (`pt/exames-nacionais.json`) — 라이선스 △, 정답 회차 1개 중 대조일 있음 1개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- 學科能力測驗 (`tw/xueche.json`) — 라이선스 △, 정답 회차 10개 중 대조일 있음 10개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 최종 답안 대조 전
- Air Force Officer Qualifying Test (AFOQT) (`us/afoqt.json`) — 라이선스 ◎, 정답 회차 1개 중 대조일 있음 1개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- CBP Officer Entrance Examination (`us/cbp-officer-entrance-exam.json`) — 라이선스 ◎, 정답 회차 2개 중 대조일 있음 2개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- Special Enrollment Examination (SEE) (`us/irs-special-enrollment-examination.json`) — 라이선스 ◎, 정답 회차 3개 중 대조일 있음 3개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- Regents Examination in Algebra I (`us/ny-regents-algebra-1.json`) — 라이선스 △, 정답 회차 3개 중 대조일 있음 3개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- Regents Examination in English Language Arts (`us/ny-regents-english-language-arts.json`) — 라이선스 △, 정답 회차 1개 중 대조일 있음 1개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전
- STAAR Algebra I (End-of-Course) (`us/texas-staar-algebra-1.json`) — 라이선스 △, 정답 회차 1개 중 대조일 있음 1개, 수집 에이전트 기록만(이번에 대조 안 함) → 보류 사유: 검토 대조 전


참고: 治安警察(Guardia Civil)은 대조한 4개 회차(지식 A·B, 영어 A, 적성 A)만 먼저 공개해도 된다. NEET은 대조 날짜가 있는 2026·2025 회차만 먼저 공개해도 된다.

## 6. 연도 표 (최근 10년: 2017~2026)

"빠진 연도"에는 시험이 아직 없던 해도 섞여 있다. 알려진 경우: 호주 QCE 외부시험은 2020년 시작, ENAMED는 2025년 시작, 브라질 통합공무원시험(CNU)은 2024년 시작, 칠레 PAES는 2022년 시행(2023학년도)부터, 대만 學測 새 과목 체계는 111학년도(2022)부터, 일본 基本情報 공개문제는 2023년 이후 형식. 이런 해는 채울 대상이 아니다. 아래 "공식 목록 페이지"는 각 파일에 적힌 공식 주소이며, 일부는 목록 페이지가 아니라 특정 파일 주소다(그 경우 같은 기관 목록 페이지를 다음 작업에서 찾아야 함). 연도 채우기는 이번 작업에서 하지 않았다.

| 파일 | 시험 | 있는 연도 | 빠진 연도(2017~2026) | 정답 있는 연도 | 공식 목록 페이지 |
|---|---|---|---|---|---|
| ae/emsat.json | EmSAT – اختبار الإمارات القياسي | 없음 | 2017~2026 | 없음 | https://emsat.moe.gov.ae/emsat/EmSAT_About.aspx |
| ar/qudurat.json | اختبار القدرات العامة | 2026 | 2017~2025 | 없음 | (없음) |
| arg/examen-unico-residencias.json | Examen Único de ingreso a residencias (Medicina) | 2025 | 2017~2024, 2026 | 없음 | https://www.argentina.gob.ar/salud/residencias/ingreso/examen-unico/preguntas-y-respuestas-correctas-de-examenes |
| at/medat.json | MedAT (Aufnahmetest Medizin) | 2026 | 2017~2025 | 없음 | https://www.jku.at/news-events/presse/detail/news/medat-aufnahmeverfahren-zum-medizinstudium-16880-anmeldungen/ |
| at/zentralmatura-deutsch.json | Standardisierte Reife- und Diplomprüfung (Zentralmatura) – Deutsch | 2025 | 2017~2024, 2026 | 없음 | (없음) |
| at/zentralmatura-englisch.json | Standardisierte Reife- und Diplomprüfung (Zentralmatura) – Englisch (lebende Fremdsprache) | 2025 | 2017~2024, 2026 | 없음 | (없음) |
| at/zentralmatura-mathematik-ahs.json | Standardisierte Reife- und Diplomprüfung (Zentralmatura) – Mathematik AHS | 2025 | 2017~2024, 2026 | 없음 | (없음) |
| au/qce-biology.json | Biology | 2020~2025 | 2017~2019, 2026 | 2020~2022, 2024~2025 | https://www.qcaa.qld.edu.au/downloads/senior-qce/sciences/snr_biology_24_ea_mark_guide_pub.pdf |
| au/qce-chemistry.json | Chemistry | 2020~2025 | 2017~2019, 2026 | 2020~2022, 2024~2025 | https://www.qcaa.qld.edu.au/downloads/senior-qce/sciences/snr_chemistry_24_ea_mark_guide_pub.pdf |
| au/qce-general-mathematics.json | General Mathematics | 2020~2025 | 2017~2019, 2026 | 2024~2025 | https://www.qcaa.qld.edu.au/downloads/senior-qce/mathematics/snr_maths_general_24_ea_mark_guide_pub.pdf |
| au/qce-mathematical-methods.json | Mathematical Methods | 2020~2025 | 2017~2019, 2026 | 2020~2022, 2024~2025 | https://www.qcaa.qld.edu.au/downloads/senior-qce/mathematics/snr_maths_methods_24_ea_mark_guide_pub.pdf |
| au/qce-physics.json | Physics | 2020~2025 | 2017~2019, 2026 | 2020~2022, 2024~2025 | https://www.qcaa.qld.edu.au/downloads/senior-qce/sciences/snr_physics_24_ea_mark_guide_pub.pdf |
| au/qce-specialist-mathematics.json | Specialist Mathematics | 2020~2025 | 2017~2019, 2026 | 2020, 2022, 2024~2025 | https://www.qcaa.qld.edu.au/downloads/senior-qce/mathematics/snr_specialist_maths_24_ea_mark_guide_pub.pdf |
| be/toelatingsexamen-arts-tandarts.json | Toelatingsexamen arts en tandarts | 없음 | 2017~2026 | 없음 | (없음) |
| br/cfc-exame-suficiencia.json | Exame de Suficiência CFC | 없음 | 2017~2026 | 없음 | (없음) |
| br/cnu.json | Concurso Nacional Unificado (CNU) | 없음 | 2017~2026 | 없음 | (없음) |
| br/enamed.json | Enamed | 2026 | 2017~2025 | 2026 | (없음) |
| br/encceja.json | Encceja | 없음 | 2017~2026 | 없음 | (없음) |
| br/enem.json | ENEM | 2024~2026 | 2017~2023 | 2024~2026 | https://gov.br/inep/pt-br/areas-de-atuacao/avaliacao-e-exames-educacionais/enem/provas-e-gabaritos |
| br/oab-1-fase.json | Exame de Ordem Unificado – 1ª fase | 없음 | 2017~2026 | 없음 | (없음) |
| br/revalida.json | Revalida | 없음 | 2017~2026 | 없음 | (없음) |
| ca/alberta-diploma-english-30-2.json | English Language Arts 30–2 Diploma Examination | 2026 | 2017~2025 | 없음 | https://www.alberta.ca/system/files/ecc-ela-30-1-info-bulletin.pdf |
| ca/mccqe-part-1.json | Medical Council of Canada Qualifying Examination (MCCQE) Part I | 2025 | 2017~2024, 2026 | 없음 | https://mcc.ca/examinations-assessments/mccqe-part-i/exam-day/multiple-choice-questions/ |
| ca/osslt.json | Ontario Secondary School Literacy Test (OSSLT) | 없음 | 2017~2026 | 없음 | (없음) |
| ch/ems.json | Eignungstest für das Medizinstudium (EMS) | 없음 | 2017~2026 | 없음 | https://www.unifr.ch/ztd/de/ems/was-ist-der-ems.html |
| cl/paes.json | PAES (Prueba de Acceso a la Educación Superior) | 2026 | 2017~2025 | 2026 | https://demre.cl/publicaciones/2026/pruebas-oficiales-paes-regular-p2026 |
| co/saber-11.json | Examen Saber 11.° | 2024~2026 | 2017~2023 | 2024~2026 | (없음) |
| de/abitur.json | Abitur (Allgemeine Hochschulreife) | 2023, 2025 | 2017~2022, 2024, 2026 | 없음 | https://www.bildungsserver.de/schule/pruefungsvorbeitung-fuer-das-abitur-638-de.html |
| de/heilpraktiker-allgemein.json | Heilpraktikerüberprüfung (allgemein) – schriftliche Kenntnisüberprüfung | 2025~2026 | 2017~2024 | 2025~2026 | https://www.landkreis-muenchen.de/artikel/loesungsschluessel-der-heilpraktikerkenntnisueberpruefung/ |
| de/heilpraktiker-psychotherapie.json | Heilpraktikerüberprüfung (beschränkt auf das Gebiet der Psychotherapie) – schriftliche Kenntnisüberprüfung | 2025~2026 | 2017~2024 | 2025~2026 | https://stadt.muenchen.de/infos/heilpraktikerwesen.html |
| dk/advokateksamen.json | Advokateksamen (skriftlig prøve) | 2024~2026 | 2017~2023 | 2025~2026 | https://advokatsamfundet.dk/media/mpnkma0c/eksamensopgave-samt-rettevejledning-advokateksamen-26-marts-2026.pdf |
| eg/thanaweya-amma.json | امتحانات شهادة إتمام الدراسة الثانوية العامة | 2025 | 2017~2024, 2026 | 없음 | (없음) |
| es/age-auxiliar-administrativo.json | Cuerpo General Auxiliar de la Administración del Estado | 2026 | 2017~2025 | 없음 | https://laadministracionaldia.inap.es/noticia.asp?id=1520845 |
| es/ayudantes-instituciones-penitenciarias.json | Cuerpo de Ayudantes de Instituciones Penitenciarias | 2026 | 2017~2025 | 없음 | https://www.interior.gob.es/opencms/es/servicios-al-ciudadano/empleo-publico/procesos-selectivos/cuerpos-de-instituciones-penitenciarias/cuerpo-de-ayudantes-de-instituciones-penitenciarias/acceso-libre/index.html |
| es/guardia-civil-cabos-guardias.json | Ingreso en la Escala de Cabos y Guardias de la Guardia Civil | 2026 | 2017~2025 | 2026 | https://www.interior.gob.es/opencms/ca/servicios-al-ciudadano/empleo-publico/procesos-selectivos/escala-de-cabos-y-guardias-de-la-guardia-civil/ |
| es/mir.json | MIR (Formación Sanitaria Especializada · Medicina) | 없음 | 2017~2026 | 없음 | https://www.sanidad.gob.es/gabinete/notasPrensa.do?id=6831 |
| es/pau-madrid.json | Prueba de Acceso a la Universidad (PAU) · Comunidad de Madrid | 없음 | 2017~2026 | 없음 | https://www.ucm.es/modelos-de-examen-y-criterios-generales-de-evaluacion- |
| es/policia-nacional-escala-basica.json | Policía Nacional · Escala Básica | 없음 | 2017~2026 | 없음 | https://www.interior.gob.es/opencms/en/servicios-al-ciudadano/empleo-publico/procesos-selectivos/policia-nacional/escala-basica/index.html |
| es/vigilantes-de-seguridad.json | Vigilantes de Seguridad y Escoltas Privados (pruebas de habilitación) | 없음 | 2017~2026 | 없음 | https://www.interior.gob.es/opencms/en/servicios-al-ciudadano/empleo-publico/procesos-selectivos/vigilantes-de-seguridad-y-escoltas-privados/convocatoria-3-2025-de-vigilantes-de-seguridad-y-escoltas-privados/ |
| fr/bac-francais.json | Baccalauréat général · Épreuve anticipée de français (écrit) | 2026 | 2017~2025 | 없음 | https://www.education.gouv.fr/sites/default/files/document/baccalaureat-general-2026-francais-epreuve-anticipee-517283.pdf |
| fr/bac-philosophie.json | Baccalauréat général · Philosophie | 2026 | 2017~2025 | 없음 | https://www.education.gouv.fr/sites/default/files/document/baccalaureat-general-2026-philosophie-517487.pdf |
| fr/dnb.json | Diplôme national du brevet (DNB) | 없음 | 2017~2026 | 없음 | https://eduscol.education.gouv.fr/5607/les-epreuves-du-dnb |
| fr/gardien-de-la-paix.json | Concours de gardien de la paix | 없음 | 2017~2026 | 없음 | (없음) |
| hk/hkdse.json | 香港中學文憑考試（HKDSE） | 2025 | 2017~2024, 2026 | 없음 | https://www.hkeaa.edu.hk/en/resources/publications/list_of_publications/hkdse_erqp_pub/ |
| id/skd-cpns.json | Seleksi Kompetensi Dasar (SKD) CPNS | 2024 | 2017~2023, 2025~2026 | 없음 | https://sippn.menpan.go.id/images/article/temp/Mekanisme_Pengadaan_CPNS_TA_2024_-20240809085011.pdf |
| id/skd-sekolah-kedinasan.json | SKD Seleksi Sekolah Kedinasan | 2026 | 2017~2025 | 없음 | https://data-jdih.menpan.go.id/dokumen/2026kepmenpanrb406.pdf |
| ie/leaving-cert-cao-points.json | Leaving Certificate — CAO points | 없음 | 2017~2026 | 없음 | https://www2.cao.ie/downloads/documents/CommonPointsScale2017.pdf |
| in/cbse-class-10.json | CBSE Secondary School Examination (Class X) | 2026 | 2017~2025 | 없음 | https://www.cbse.gov.in/cbsenew/marking-scheme.html |
| in/cbse-class-12.json | CBSE Senior School Certificate Examination (Class XII) | 2026 | 2017~2025 | 없음 | https://www.cbse.gov.in/cbsenew/marking-scheme.html |
| in/clat.json | Common Law Admission Test (CLAT) — UG | 2026 | 2017~2025 | 2026 | https://clat2026.consortiumofnlus.ac.in/clat-2026/ |
| in/ctet.json | Central Teacher Eligibility Test (CTET) | 2024, 2026 | 2017~2023, 2025 | 없음 | https://ctet.nic.in/previous-year-final-answer-key/ |
| in/cuet-ug.json | CUET (UG) | 2026 | 2017~2025 | 없음 | https://cuet.nta.nic.in/document/final-answer-keys-for-cuetug-2026/ |
| in/gate.json | Graduate Aptitude Test in Engineering (GATE) | 2026 | 2017~2025 | 없음 | https://gate2026.iitg.ac.in/QPs-answer-keys.html |
| in/jee-main.json | JEE (Main) | 2026 | 2017~2025 | 없음 | https://jeemain.nta.nic.in/document-category/2026-public-notices/ |
| in/neet-ug.json | NEET (UG) | 2022~2026 | 2017~2021 | 2023~2026 | https://neet.nta.nic.in/document/final-answer-keys-for-neetug-2025/ |
| in/up-police-constable.json | उत्तर प्रदेश पुलिस आरक्षी (नागरिक पुलिस) सीधी भर्ती | 없음 | 2017~2026 | 없음 | https://uppbpb.gov.in/Home/Notice |
| in/uppsc-pcs-prelims.json | सम्मिलित राज्य/प्रवर अधीनस्थ सेवा (प्रारम्भिक) परीक्षा | 없음 | 2017~2026 | 없음 | https://uppsc.up.nic.in/ |
| in/upsc-cse-mains.json | Civil Services (Main) Examination | 2025 | 2017~2024, 2026 | 없음 | https://www.upsc.gov.in/examinations/previous-question-papers/archives?field_exam_name_value=Civil+services+%28Main%29 |
| in/upsc-cse-prelims.json | Civil Services (Preliminary) Examination | 2023 | 2017~2022, 2024~2026 | 없음 | https://upsc.gov.in/examinations/answer-key/answer-key/archives |
| it/carabinieri-allievi.json | Concorso Allievi Carabinieri | 없음 | 2017~2026 | 없음 | (없음) |
| it/maturita-prima-prova.json | Esame di Stato (Maturità) · Prima prova scritta | 2026 | 2017~2025 | 없음 | https://mim.gov.it/documents/20182/0/QDR+prima+PROVA+26+novembre.pdf/caceeda3-0cce-434f-a1d6-c8aa4e30f71d |
| it/polizia-allievi-agenti.json | Concorso Allievi Agenti della Polizia di Stato | 없음 | 2017~2026 | 없음 | (없음) |
| it/vigili-del-fuoco.json | Concorso Vigili del Fuoco | 없음 | 2017~2026 | 없음 | (없음) |
| jp/ishi-kokushi.json | 医師国家試験 | 2026 | 2017~2025 | 2026 | https://www.mhlw.go.jp/seisakunitsuite/bunya/kenkou_iryou/iryou/topics/tp260424-01.html |
| jp/kaikeishi-tantou.json | 公認会計士試験 短答式試験 | 2026 | 2017~2025 | 없음 | https://www.fsa.go.jp/cpaaob/kouninkaikeishi-shiken/r8shiken/tantou_mondai_r08a.html |
| jp/kangoshi-kokushi.json | 看護師国家試験 | 2026 | 2017~2025 | 2026 | https://www.mhlw.go.jp/seisakunitsuite/bunya/kenkou_iryou/iryou/topics/tp260424-03_04_05.html |
| jp/kihon-joho.json | 基本情報技術者試験（FE） | 2024~2026 | 2017~2023 | 2024~2026 | https://www.ipa.go.jp/shiken/mondai-kaiotu/sg_fe/koukai/ |
| jp/kyotsu-test.json | 大学入学共通テスト | 2026 | 2017~2025 | 없음 | https://www.dnc.ac.jp/kyotsu/kakomondai/r8/r8_honsiken_seikai.html |
| jp/takken.json | 宅地建物取引士資格試験 | 2025~2026 | 2017~2024 | 2025~2026 | https://goukaku.retio.or.jp/exam/pass_2026_1_L2mkgU6Vw4/2026answer.pdf |
| jp/yakuzaishi-kokushi.json | 薬剤師国家試験 | 2026 | 2017~2025 | 2026 | https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000198929.html |
| mx/enarm.json | ENARM (Examen Nacional para Aspirantes a Residencias Médicas) | 없음 | 2017~2026 | 없음 | (없음) |
| mx/exani-ii.json | EXANI-II | 없음 | 2017~2026 | 없음 | (없음) |
| my/spm.json | Sijil Pelajaran Malaysia (SPM) | 없음 | 2017~2026 | 없음 | https://lp.moe.gov.my/ |
| ng/jamb-utme.json | Unified Tertiary Matriculation Examination (UTME) | 없음 | 2017~2026 | 없음 | https://www.jamb.gov.ng/ |
| ng/waec-wassce.json | West African Senior School Certificate Examination (WASSCE) | 없음 | 2017~2026 | 없음 | https://www.waecnigeria.org/ |
| nl/centraal-examen-vwo-nederlands.json | Centraal examen vwo · Nederlands | 2026 | 2017~2025 | 없음 | https://www.examenblad.nl/ |
| no/samordna-opptak-poeng.json | Poengberegning – Samordna opptak (skolepoeng og konkurransepoeng) | 없음 | 2017~2026 | 없음 | https://utdanning.no/tema/soknad_og_opptak/slik_beregner_du_poeng |
| nz/ncea-rank-score.json | NCEA — university rank score | 없음 | 2017~2026 | 없음 | https://www.auckland.ac.nz/en/study/applications-and-admissions/entry-requirements/rank-scores.html |
| ph/bar-exam.json | Bar Examinations | 2025~2026 | 2017~2024 | 없음 | https://sc.judiciary.gov.ph/wp-content/uploads/2025/10/2026-BAR-Bar-Bulletin-No.-1-October-16-2025.pdf |
| ph/civil-service-exam.json | Career Service Examination – Pen and Paper Test (CSE-PPT) | 없음 | 2017~2026 | 없음 | https://csc.gov.ph/csc-welcomes-new-eligibles-as-46k-pass-the-civil-service-exams |
| ph/let.json | Licensure Examination for Professional Teachers (LEPT/LET) | 없음 | 2017~2026 | 없음 | https://www.prc.gov.ph/ |
| pl/egzamin-osmoklasisty.json | Egzamin ósmoklasisty | 없음 | 2017~2026 | 없음 | (없음) |
| pl/egzamin-wstepny-aplikacje.json | Egzamin wstępny na aplikacje prawnicze (adwokacka, radcowska, notarialna, komornicza) | 2020, 2024~2026 | 2017~2019, 2021~2023 | 2024~2025 | https://www.gov.pl/web/sprawiedliwosc/egzaminy-wstepne-na-aplikacje-prawnicze10 |
| pl/lek.json | Lekarski Egzamin Końcowy (LEK) | 없음 | 2017~2026 | 없음 | https://www.cem.edu.pl/pytcem/baza_lek_a.php |
| pl/makler-papierow-wartosciowych.json | Egzamin na maklera papierów wartościowych | 2022~2024, 2026 | 2017~2021, 2025 | 2026 | https://nuk.knf.gov.pl/knf/pl/komponenty/img/Test_z_egzaminu-przeprowadzonego_22_03_2026_98104.pdf |
| pl/matura.json | Egzamin maturalny | 2025 | 2017~2024, 2026 | 없음 | (없음) |
| pt/exames-nacionais.json | Exames Finais Nacionais do Ensino Secundário | 2026 | 2017~2025 | 2026 | https://iave.pt/wp-content/uploads/2026/06/EX-Port639-F1-2026-CC-VT_net.pdf |
| pt/prova-nacional-de-acesso.json | Prova Nacional de Acesso à Formação Especializada (PNA) | 없음 | 2017~2026 | 없음 | (없음) |
| ru/ege.json | Единый государственный экзамен (ЕГЭ) | 2026 | 2017~2025 | 없음 | https://doc.fipi.ru/navigator-podgotovki/navigator-ege/MR_rus_yaz_ege_2026.pdf |
| ru/oge.json | Основной государственный экзамен (ОГЭ) | 없음 | 2017~2026 | 없음 | https://doc.fipi.ru/oge/normativno-pravovye-dokumenty/04-44_18.02.2026.pdf |
| se/hogskoleprovet.json | Högskoleprovet | 2018~2026 | 2017 | 2020 | https://www.studera.nu/eng/eng/higher-education-in-sweden/SweSAT/ |
| sg/o-level.json | Singapore-Cambridge GCE O-Level | 없음 | 2017~2026 | 없음 | https://www.seab.gov.sg/newsroom/national-examinations--grading-system/ |
| sg/psle.json | Primary School Leaving Examination (PSLE) | 없음 | 2017~2026 | 없음 | https://www.moe.gov.sg/psle-fsbb/psle/psle-scoring-system |
| tr/kpss-lisans.json | KPSS Lisans – Genel Yetenek / Genel Kültür | 2024 | 2017~2023, 2025~2026 | 없음 | https://dokuman.osym.gov.tr/pdfdokuman/2024/KPSS/LISANS/GYGK14072024.pdf |
| tr/yks-ayt.json | YKS – Alan Yeterlilik Testleri (AYT) | 2024 | 2017~2023, 2025~2026 | 2024 | https://osym.gov.tr/SinavGrubu/Menu/323 |
| tr/yks-tyt.json | YKS – Temel Yeterlilik Testi (TYT) | 2024~2026 | 2017~2023 | 2024 | https://osym.gov.tr/SinavGrubu/Menu/323 |
| tw/daoyou-lingdui.json | 專門職業及技術人員普通考試導遊人員、領隊人員考試 | 2018~2023 | 2017, 2024~2026 | 없음 | (없음) |
| tw/difang-teikao.json | 特種考試地方政府公務人員考試 | 2017~2025 | 2026 | 없음 | (없음) |
| tw/gaopu-kao.json | 公務人員高等考試三級考試暨普通考試 | 2018~2026 | 2017 | 없음 | https://wwwq.moex.gov.tw/exam/wFrmExamQandASearch.aspx?y=2026&e=115080 |
| tw/huikao.json | 國中教育會考 | 2023 | 2017~2022, 2024~2026 | 없음 | (없음) |
| tw/jingcha-teikao.json | 公務人員特種考試警察人員、一般警察人員考試 | 2019, 2021~2022, 2024 | 2017~2018, 2020, 2023, 2025~2026 | 없음 | (없음) |
| tw/sifaguan-lushi-1.json | 公務人員特種考試司法官考試（第一試）、專門職業及技術人員高等考試律師考試（第一試） | 2025 | 2017~2024, 2026 | 없음 | (없음) |
| tw/xueche.json | 學科能力測驗 | 2025~2026 | 2017~2024 | 2025~2026 | https://www.ceec.edu.tw/xmfile?xsmsid=0J052424829869345634 |
| uk/a-level-grade-boundaries-aqa.json | A-level (AQA) — grade boundaries | 2026 | 2017~2025 | 없음 | https://www.aqa.org.uk/exams-administration/results-days/grade-boundaries |
| uk/gcse-english-language-aqa-8700.json | GCSE English Language (AQA 8700) | 2023~2024 | 2017~2022, 2025~2026 | 없음 | https://www.aqa.org.uk/subjects/english/gcse/english-language-8700/assessment-resources |
| uk/gcse-grade-boundaries-aqa.json | GCSE (AQA) — grade boundaries | 2026 | 2017~2025 | 없음 | https://www.aqa.org.uk/exams-administration/results-days/grade-boundaries |
| us/act.json | ACT | 없음 | 2017~2026 | 없음 | (없음) |
| us/afoqt.json | Air Force Officer Qualifying Test (AFOQT) | 없음 | 2017~2026 | 없음 | https://www.airforce.com/content/dam/airforce/en/pdf/AFOQT_PracticePamphlet.pdf |
| us/amateur-radio-license-exam.json | Amateur Radio License Exam (NCVEC Question Pools) | 2023~2024, 2026 | 2017~2022, 2025 | 없음 | https://ncvec.org/ |
| us/ap-english-language.json | AP English Language and Composition | 2024~2026 | 2017~2023 | 없음 | https://apcentral.collegeboard.org/courses/ap-english-language-and-composition/exam/past-exam-questions |
| us/california-bar-exam.json | California Bar Examination | 2022~2024, 2026 | 2017~2021, 2025 | 없음 | https://www.calbar.ca.gov/sites/default/files/2026-06/February-2026-CBX-Questions-and-Selected-Answers.pdf |
| us/cbp-officer-entrance-exam.json | CBP Officer Entrance Examination | 2024 | 2017~2023, 2025~2026 | 2024 | https://cbp.gov/sites/default/files/2024-08/CBP%20Officer%20Entrance%20Examination%20Preparation%20Guide_08.2024.pdf |
| us/customs-broker-license-exam.json | Customs Broker License Exam (CBLE) | 2018~2019, 2023~2025 | 2017, 2020~2022, 2026 | 2024 | https://www.cbp.gov/document/publications/past-customs-broker-license-examinations-answer-keys |
| us/faa-airman-knowledge-test.json | FAA Airman Knowledge Test | 2021 | 2017~2020, 2022~2026 | 없음 | https://www.faa.gov/sites/faa.gov/files/training_testing/testing/test_questions/par_questions.pdf |
| us/irs-special-enrollment-examination.json | Special Enrollment Examination (SEE) | 2024 | 2017~2023, 2025~2026 | 2024 | https://www.irs.gov/tax-professionals/enrolled-agents/see-sample-test-questions-part-1 |
| us/lsat.json | LSAT | 없음 | 2017~2026 | 없음 | (없음) |
| us/ny-regents-algebra-1.json | Regents Examination in Algebra I | 2022~2026 | 2017~2021 | 2025~2026 | https://nysedregents.org/algebraone/ |
| us/ny-regents-english-language-arts.json | Regents Examination in English Language Arts | 2024~2025 | 2017~2023, 2026 | 2025 | (없음) |
| us/sat.json | SAT | 없음 | 2017~2026 | 없음 | (없음) |
| us/texas-staar-algebra-1.json | STAAR Algebra I (End-of-Course) | 2025~2026 | 2017~2024 | 2026 | https://tea.texas.gov/data-reports/staar/staar-released-test-questions |
| vn/thpt-tot-nghiep.json | Kỳ thi tốt nghiệp THPT | 2026 | 2017~2025 | 없음 | (없음) |
| za/nsc.json | National Senior Certificate (NSC) | 2024 | 2017~2023, 2025~2026 | 없음 | https://www.education.gov.za/2024NSCNovemberpastpapers.aspx |
| zh/gaokao.json | 普通高等学校招生全国统一考试（高考） | 2026 | 2017~2025 | 없음 | (없음) |


### 빠진 연도 채울 때 쓸 공식 목록 페이지 (이번에 확인한 것)

- 브라질 ENEM: https://gov.br/inep/pt-br/areas-de-atuacao/avaliacao-e-exames-educacionais/enem/provas-e-gabaritos (연도별 시험지·정답 목록)
- 인도 NEET: https://neet.nta.nic.in/document/final-answer-keys-for-neetug-2025/ (연도별 최종 정답 공지는 NTA 공지 목록)
- 인도 CLAT: https://consortiumofnlus.ac.in/clat-2026/notifications/CLAT2026-Final-Answer-Key.pdf (2026 최종 공지. 이전 연도는 같은 기관 사이트의 연도별 공지)
- 일본 医師·看護師·薬剤師: 후생노동성 시험 문제·정답 공개 페이지(각 파일의 공식 주소). 薬剤師 채점 제외 문항 공식 문서 예: https://www.mhlw.go.jp/content/11121000/001677816.pdf
- 일본 宅建: https://www.retio.or.jp/exam/exam_detail/
- 칠레 PAES: https://demre.cl/publicaciones/2026/pruebas-oficiales-paes-regular-p2026 (연도별 "pruebas oficiales" 페이지)
- 대만 學測: https://www.ceec.edu.tw/xmfile?xsmsid=0J052424829869345634 (115학년도 6과목 최종 "答案" 파일 목록 확인함. 114학년도는 일부 과목만 이 쪽에 있고 나머지는 다른 쪽 페이지)
- 미국 세관중개사: https://www.cbp.gov/document/publications/past-customs-broker-license-examinations-answer-keys (지난 시험·정답 목록 — 이번에는 사이트 오류로 열리지 않음)
- 독일 Heilpraktiker: https://www.landkreis-muenchen.de/artikel/loesungsschluessel-der-heilpraktikerkenntnisueberpruefung/ (뮌헨 군청 정답 목록), 니더작센 주 사회부 정답 파일
- 스웨덴 대학시험: studera.nu의 지난 시험 목록(이번 작업 환경에서 목록 페이지는 못 엶)

## 7. 다음 작업에 넘길 것

1. 대만 學測: 공식 목록의 최종 "答案" 파일(115학년도 國綜·數B·社會·自然, 114학년도 國綜·自然)과 지금 정답을 대조. 이 작업 환경에서는 그 파일 주소가 열리지 않았으므로, 열 수 있는 환경 또는 사용자가 주소를 전달해야 함.
2. 看護師: 正答 PDF를 눈으로 열어 午前 32·80·90, 午後 9 칸의 두 번째 정답 열을 확인. 80번이 "4 또는 5"면 무효 목록에서 빼고 "4|5"로 바꿔야 함.
3. 薬剤師 287번: 정답 표의 "1,2,3※ いずれか２つ選択で正解" 표기가 287번인지 눈으로 확인 후 "2of:123"로 채우기.
4. 통일 형식(3-2) 적용: Heilpraktiker·덴마크·NEET·CLAT·PAES 파일 변환(생성기 작업 때 함께).
5. 治安警察 예비 문항 101~105를 정답에 넣을지(무효 문항 대체용) 생성기 규칙 정하기.
6. TYT 사회 61~65번(철학 선택)을 선택 정답으로 분리.
7. 라이선스 등급 "?"인 11개 파일 등급 정하기.
