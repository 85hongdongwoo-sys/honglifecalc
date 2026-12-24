# 시험지 PDF 우리 서버 재게시 — 허용 목록·자동 내려받기·풀기 창 출처 줄 (2026-12-25)


> **최종 검토 16 반영 (2026-12-25, `build/redesign/REVIEW_FINAL16.md`)**: ① 일본 医師国家試験 은 보수적으로 `allow` 에서 빼 `later` 로 옮김(공식 회차 쪽의 별책 그림 비공개·가공 안내 + 그림 안 남의 권리는 글자 검사로 못 찾음) → 허용 11개, 받을 파일 28개. ② 사이트 한도 `site_max_bytes` 를 950,000,000 바이트로 낮춤. ③ `--trim` 이 회차 자료뿐 아니라 시험 쪽 HTML 의 PDF 연결도 공식 주소로 바꾸게 고침. ④ 저장소 이름은 `85hongdongwoo-sys/honglifecalc`. 아래 본문의 医師 관련 줄·985,000,000 은 검토 전 기록이다.

## 1. 한 줄 요약
- 재게시가 법이나 공식 이용 조건으로 허락된 시험만 `build/exams/pdf_allow.json` 허용 목록에 넣었다(12개 시험, 실제로 받을 시험지 파일이 있는 시험 8개·파일 46개).
- 깃허브 자동 작업(`.github/workflows/pdf-data.yml`, 손으로 실행 + 매주 월요일 03:23)이 공식 주소에서 받아 → 남의 저작물 표시 검사 → (허락된 시험만) 압축 → `data-pdf` 브랜치에 저장한다. 본 줄기(main)는 커지지 않는다.
- 배포(`pages.yml`)가 그 브랜치를 `_site/provas-pdf` 로 풀고, 허용 목록 밖 파일은 지우고, 사이트가 1 GB 한도에 가까우면 순위 낮은 시험지부터 빼면서 풀기 창이 공식 주소로 열리게 고친다.
- 풀기 창은 우리 서버 PDF 가 있으면 쪽마다 그리고(별책도 이어서), 시험지 아래에 그 나라 말로 출처·이용 조건 줄을 단다. 네 나라(일본·미국·호주·브라질) 정답 대조 `check_solve` 모두 끝 코드 0.

## 2. 허용 목록 (`allow`, 순서 = 우선순위)

근거 인용은 모두 이번에 공식 쪽을 다시 열어 확인한 문장이다.

| # | 시험 | 근거 (공식 쪽 + 인용) | 제외 조건 | 받을 파일 | 예상 크기 |
|---|---|---|---|---|---|
| 1 | 일본 基本情報技術者試験 `jp/kihon-joho` | IPA 「過去問題の使用方法」 https://www.ipa.go.jp/shiken/mondai-kaiotu/index.html — "当機構で公表している過去の試験問題の使用に関し、法令に特別の定めがある場合を除き許諾や使用料は必要ありません。（ダウンロードでのご利用も特に問題ございません。）" / 자주 묻는 질문 https://www.ipa.go.jp/shiken/faq.html — 출처에 연도·기·시험 구분·시간 구분을 적을 것, 고치면 고쳤다고 적을 것, "著作権は放棄していません" | 압축하지 않음(원본 그대로, 보안 설정 PDF). 출처 줄에 연도·과목 표시 | 14 (2017~2026 공개 회차) | 약 15 MB (추정, 압축 없음) |
| 2 | 미국 Customs Broker License Exam `us/customs-broker-license-exam` | 미국 저작권법 제105조 https://uscode.house.gov/us/usc/t17/s105/ — "Copyright protection under this title is not available for any work of the United States Government" | 남의 표시(©·허락받아 실음) 있으면 보류 | 2 (2024년 5월·10월) | 원본 2~6 MB → 압축 후 약 3 MB (추정) |
| 3 | 호주 QCE Physics `au/qce-physics` | QCAA https://www.qcaa.qld.edu.au/copyright — "QCAA information is provided under a Creative Commons Attribution 4.0 Licence (CC BY 4.0)", 출처 표기 "© State of Queensland (QCAA) [해]" | 같은 쪽: 남의 자료(third-party content)·로고·학생 사진·학생 답안은 제외 → 그런 표시가 보이면 보류. 압축 안 함(고치면 "Modified from" 을 붙여야 해서) | 2 (2025·2021 객관식 문제지) | 약 2 MB (추정) |
| 4 | 호주 QCE Mathematical Methods | 위와 같음 | 위와 같음 | 1 (2024 1부 객관식) | 약 1 MB (추정) |
| 5~8 | 호주 QCE Chemistry·Biology·General Mathematics·Specialist Mathematics | 위와 같음 | 위와 같음 | 0 — 시험 파일에 문제지 주소가 없고 채점 안내만 있음(주소를 채우면 자동으로 받음) | 0 |
| 9 | 일본 看護師国家試験 `jp/kangoshi-kokushi` | 후생노동성 이용 규약 https://www.mhlw.go.jp/chosakuken/index.html — "「公共データ利用規約（第1.0版）」（PDL1.0）に準拠した利用条件の下で、利用することができます。" 예외는 상징·로고와 다른 규칙을 밝힌 콘텐츠뿐. 규약 원문 https://www.digital.go.jp/resources/open_data/public_data_license_v1.0 — "複製、公衆送信、翻訳・変形等の翻案等、自由に利用できます", "商用利用も可能です" | 규약 1.2.1: 제3자 권리가 있는 콘텐츠는 그 사람 허락 필요 → 출처·전재 표시가 보이면 보류. 압축하면 "加工して作成" 이라고 적음 | 6 (2025·2022, 오전 문제·별책·오후 문제) | 원본 약 20 MB → 압축 후 약 10 MB (추정) |
| 10 | 일본 医師国家試験 `jp/ishi-kokushi` | 위와 같음. 공식 회차 쪽 https://www.mhlw.go.jp/seisakunitsuite/bunya/kenkou_iryou/iryou/topics/tp260424-01.html 에는 별책 그림 일부를 공개하지 않거나 고쳐 실었다는 말만 있음 | 위와 같음. ※ 같은 쪽 머리·꼬리에 "All Rights reserved" 문구가 사이트 공통으로 붙어 있음 — 사이트 전체 이용 규약(PDL1.0)이 따로 허락하므로 허용으로 두었지만, 엄격히 보려면 이 시험만 `allow` 에서 빼면 됨 | 18 (2026 문제 6 + 별책 6, 2025 문제 6) | 2026 원본 38.7 MB(공식 쪽 표시 크기 합: 문제 5.8 MB, 별책 32.9 MB) → 압축 후 약 20 MB, 2025 약 4 MB (추정). 시험 한도 35 MB |
| 11 | 브라질 Enamed `br/enamed` | Inep 누리집 꼬리말 https://www.gov.br/inep/pt-br/pagina-inicial — "Todo o conteúdo deste site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada." | 고치기 금지 조건이라 압축하지 않음. 남의 자료 인용 표시("Disponível em", "Fonte:", "Adaptado de" 등)가 보이면 보류 — 의학 문항에 남의 그림·지침 인용이 있으면 보류될 가능성 큼 | 2 (2026 1권·2권) | 약 6~10 MB (추정) |
| 12 | 브라질 Revalida `br/revalida` | 위와 같음 | 위와 같음 | 1 (2024/2 객관식) | 약 3~6 MB (추정) |

예상 합계: 약 65~80 MB(압축 뒤). 예상 크기는 공식 쪽에 크기가 적힌 의사 시험 2026 말고는 추정이고, 실제 값은 자동 작업 요약표와 `_manifest.json` 에 남는다.

### 받지 않는 시험 (`deny`, 기록용 — 내려받기 명령도 거절함)
| 시험 | 이유 |
|---|---|
| 브라질 ENEM | 이용 조건(CC BY-ND 3.0)은 괜찮지만 1일·2일 시험지 모두 시·노래 가사·신문 기사·만화·사진 같은 남의 저작물이 문항에 붙어 있어 떼어 낼 수 없음 → 공식 주소 연결만. `ready.json` 의 'rehost' 표시는 그대로 두었지만 허용 목록이 막으므로 우리 서버 PDF 는 생기지 않음 |
| 브라질 Encceja | 같은 이유 + 공개 회차에 시험지 파일 없음 |
| 프랑스 Bac français·philosophie·DNB | eduscol 법적 고지 https://eduscol.education.gouv.fr/4656/mentions-legales — etalab-2.0 이지만 "les contenus illustratifs, textuels ou sonores réalisés par des tiers"(남이 만든 글·그림) 제외 → 시험지 대부분이 작가·철학자 글 발췌. 게다가 공개 전 |
| 대만 學測(대학입시센터) | 著作權屬大考中心, 僅供非營利目的使用 |
| 중국 江苏 高考 | 版权所有：江苏省教育考试院 |
| 영국 AQA 두 시험 | All rights reserved |
| 캐나다 Alberta 두 시험 | All rights reserved, 앨버타 교사 비영리 용도만 |
| 미국 NY Regents 두 시험·Texas STAAR | 각 기관 저작권 자료 |
| 일본 共通テスト·宅建 | 전재 허락 필요 / 미확인 |
| 칠레 PAES·콜롬비아 Saber 11·튀르키예 YKS 두 시험 | 비영리만 / 모든 권리 보유 / 서면 허락 필요 |

### 나중에 (`later`, 근거는 좋지만 지금은 공개 전이거나 주소 없음)
- 대만 고시 5개(高普考·地方特考·警察特考·導遊領隊·司法官律師): 저작권법 제9조 제1항 제5호 https://law.moj.gov.tw/LawClass/LawAll.aspx?Pcode=J0070017 — "依法令舉行之各類考試試題及其備用試題" 는 저작권 대상이 아님(◎). 다만 `ready.json` 에 없어 공개 전이고, 시험지 주소가 `.ashx`(파일 이름 없음)라 이름 규칙을 정해야 함. 國文 과목은 현대 작가 글 발췌가 있어 제외할 것.
- 미국 연방 시험 5개(IRS SEE·CBP 입사 시험·AFOQT·FAA·아마추어 무선): ◎ 이지만 공개 목록에 없거나 정답 없음.
- 일본 薬剤師国家試験(시험지 주소 없음), 스페인 Guardia Civil(공개 회차에 파일 없음).
- 한국 시험(한국교육과정평가원 등)은 이 사이트 시험 자료에 없음 — 해당 없음.

## 3. 바꾼 파일
| 파일 | 내용 |
|---|---|
| `build/exams/pdf_allow.json` (새) | 허용·금지·나중 목록, 시험별 출처 문구(그 나라 말), 이용 조건 이름·주소, 압축 여부, 시험별·전체 크기 한도, 남의 저작물 표시 정규식, 사람 확인 후 풀어 주는 `approve` |
| `build/exams/fetch_pdfs.py` (다시 씀) | 허용 목록 + `ready.json` 'rehost' + `license.rehost` 셋 다 맞는 시험만. 공개 회차(생성기 `publishable` 그대로)만, 최신 해부터. PDF 머리 확인 → `pdftotext` 로 표시 검사(보류 파일은 저장 안 함) → 허락된 시험만 ghostscript /ebook(15% 넘게 줄고 쪽 수 같을 때만, 암호 PDF 는 그대로) → `_manifest.json`. 허용 목록에서 빠진 파일은 지움. `--dry-run`, `--mock`, `--only`, `--refresh` |
| `build/exams/pdf_budget.py` (새) | 배포 때 `--gate`(목록에 'ok' 로 있고 허용된 시험 파일만 남김, 목록 파일은 사이트에서 뺌) / `--trim`(사이트가 985,000,000 바이트를 넘으면 순위 낮은 시험·오래된 해·큰 파일부터 빼고 회차 자료의 `local` 을 비워 공식 주소로) |
| `build/exams/pdf_hash.py` (새) | 자동 작업이 바뀜 여부를 판단하는 지문(목록 생성 시각은 뺌) |
| `.github/workflows/pdf-data.yml` (새) | 손으로 실행(입력: `only`, `refresh`, `deploy`) + 매주 월요일. 도구 설치 → 지난 `data-pdf` 받기 → 받기·검사·압축 → 요약표 → 바뀌었을 때만 `data-pdf` 에 이력 1개로 덮어쓰기 → 배포 다시 실행 |
| `.github/workflows/pages.yml` | 사이트 풀기 바로 뒤 "시험지 PDF" 단계(브랜치 풀기 + `--gate`), 올리기 바로 앞 "사이트 크기 1 GB 한도" 단계(`--trim`). 둘 다 실패해도 배포는 계속 |
| `build/pages/gen_exams.py` | `rehost_file`: 허용 목록에 있는 시험만, 파일 이름은 `%20` 을 풀고 `?` 뒤를 버린 이름(내려받기와 같은 규칙), 주소는 다시 부호화(예전엔 이름에 `%20` 이 있으면 깨졌음). 우리 서버 PDF 가 있는 회차 자료에 `pdf_src`(출처 문구·공식 주소·이용 조건 이름·주소) |
| `build/redesign/assets/rd-exam.js` | 같은 영역의 별책(医師 'A問題 別冊', 看護師 '午前 問題 別冊')이 우리 서버에 있으면 문제지 뒤에 이어서 그림, 시험지 아래 출처 줄(출처 문구 → 공식 원본, 이용 조건 이름 → 이용 조건 쪽) |
| `build/redesign/assets/rd-exam.css` | 출처 줄 모양(작은 글씨, 연보라 바탕, 긴 줄 줄바꿈) |
| `build/redesign/rdlib.py` | `ASSET_V` 를 `20261225p` 로(풀기 창 파일 캐시 갱신) |

출처 줄 예(풀기 창에서 실제로 보인 글):
- 일본: 出典：厚生労働省ホームページ（第120回医師国家試験問題及び正答）を加工して作成（ファイル容量の圧縮のみ） · 公共データ利用規約（第1.0版）
- 일본: 出典：令和8年度 公開問題 · 科目A 基本情報技術者試験（独立行政法人情報処理推進機構） · IPA「過去問題の使用方法」
- 미국: Source: U.S. Customs and Border Protection (CBP), October 2024 Customs Broker License Exam. U.S. government work, not subject to copyright · 17 U.S.C. §105
- 호주: © State of Queensland (QCAA) 2025 — Paper 1 question book, reproduced unchanged · CC BY 4.0
- 브라질: Fonte: Inep — Caderno 2, Enamed 2026. Arquivo reproduzido sem alterações · Licença Creative Commons Atribuição-SemDerivações 3.0 (CC BY-ND 3.0)

## 4. 이 환경에서 해 본 시험
- 문법 검사: 두 작업 파일 모두 `yamllint`(줄 길이 빼고)·`actionlint` 통과.
- `fetch_pdfs.py --allow --dry-run`: 46개 파일 계획(위 표와 같음). 금지 시험(`br enem`)을 예전 방식으로 부르면 거절(끝 코드 1).
- 가짜 PDF 로 전체 흐름(`--mock`): 44개 'ok', 남의 표시를 넣은 2개('Disponível em…', 'courtesy of Getty Images')는 '보류'로 저장 안 됨. 그림이 큰 가짜 PDF(19 MB)는 ghostscript 로 46 KB 가 됨(쪽 수 같음). `--only` 로 한 시험만 다시 돌려도 다른 시험 기록은 남음. 허용 목록 밖 폴더(`br/enem`)에 둔 파일은 지워짐.
- 작업 흐름대로 사이트 한 벌을 빌드(가짜 PDF 포함, 잠금 파일 사용) → `--gate` 44개 유지 → `check_solve` 일본·미국·호주·브라질 모두 끝 코드 0("모두 일치"). 출처 문구를 바꾼 뒤엔 `check_solve` 가 생성기 출력과 공개 자료의 `pdf_src` 차이를 잡아냄(다시 맞춘 뒤 0).
- `--trim` 을 일부러 낮은 한도로 돌림: 순위 낮은 브라질 2개·의사 시험 7개를 빼고 회차 자료 4개를 고침 → 다시 `check_solve` 일본·브라질 0, 브라질 Enamed 풀기 창은 공식 주소로 돌아감.
- 화면: 1280px·390px 에서 의사·기본정보·관세사·Enamed·물리 풀기 창 확인 — 의사 A問題는 문제지 3쪽 + 별책 3쪽 = 6쪽, 가로 넘침 없음, 출처 줄 잘림 없음.
- 빌드 사본은 지웠다. 빌드 동안 `build/new_pages.json` 을 빌드 전 내용으로 되돌렸는데(기존 방식과 같음), 그 사이 다른 작업이 이 파일을 고쳤다면 되돌려졌을 수 있음 — 지금 파일은 00:37 에 다른 작업이 다시 고친 상태.

## 5. 크기 한도 — 꼭 보기
- 이번 로컬 빌드 사이트(가짜 PDF 포함) 945.4 MB. 실제 배포는 여기에 충전소·환율·아르헨티나·지진 데이터 브랜치가 더해져 더 크다. GitHub Pages 한도는 1 GB 라서 시험지에 쓸 수 있는 여유는 많아야 40 MB 안팎으로 보인다.
- 그래서 `--trim` 이 배포 때마다 실제 크기를 재고 한도(985,000,000 바이트)를 넘으면 순위 낮은 것(브라질 → 의사 → 간호사 …)부터 뺀다. 기본정보·관세사·퀸즐랜드는 작아서 남을 가능성이 크다.
- 사이트가 PDF 없이도 한도에 다가가면 이 단계가 "PDF 를 다 빼도 넘음" 경고를 낸다 — 그건 시험지와 상관없는 크기 문제다.

## 6. 본 세션이 할 일 (실행 순서)
저장소 이름은 `85hongdongwoo-sys/honglifecalc` 로 보았다(다르면 바꿀 것). 손 실행 요청은 작업 파일이 기본 줄기에 올라가 있어야 받아진다.

1. 위 3장 파일들을 커밋·푸시(이 작업에서는 하지 않음).
2. 실행(전체):
   ```
   gh api -X POST repos/85hongdongwoo-sys/honglifecalc/actions/workflows/pdf-data.yml/dispatches -f ref=main -f "inputs[deploy]=true"
   ```
   한 시험만: `-f "inputs[only]=jp/kihon-joho"` (여럿은 빈칸으로: `"inputs[only]=jp/kihon-joho us/customs-broker-license-exam"`), 다시 받기: `-f "inputs[refresh]=true"`. 같은 일: `gh workflow run pdf-data.yml -R 85hongdongwoo-sys/honglifecalc -f deploy=true`.
3. 진행 확인:
   ```
   gh run list -R 85hongdongwoo-sys/honglifecalc --workflow pdf-data.yml -L 1 --json databaseId,status,conclusion
   gh run view <번호> -R 85hongdongwoo-sys/honglifecalc --log | grep -E "ok |hold|error|skip|done"
   ```
   실행 쪽 요약표에 파일마다 상태·크기·보류 이유가 나온다.
4. 결과 브랜치 크기·목록:
   ```
   gh api "repos/85hongdongwoo-sys/honglifecalc/git/trees/data-pdf?recursive=1" --jq '[.tree[]|select(.type=="blob")|.size]|add'
   gh api "repos/85hongdongwoo-sys/honglifecalc/contents/provas-pdf/_manifest.json?ref=data-pdf" --jq .content | base64 -d | python3 -c "import json,sys;[print(f['status'],f['cc'],f['slug'],f['name'],f.get('bytes'),f.get('hits','')) for f in json.load(sys.stdin)['files']]"
   ```
5. 바뀐 게 있으면 배포가 저절로 다시 돈다(`deploy` 가 true 일 때). 배포 기록의 "시험지 PDF" 단계(`gate: keep N`)와 "사이트 크기" 단계(`site … MB`, `trim …`)를 볼 것. 지난 배포 묶음 크기: `gh api "repos/85hongdongwoo-sys/honglifecalc/actions/artifacts?name=github-pages&per_page=1" --jq '.artifacts[0].size_in_bytes'`.
6. 실제 확인: `curl -sI https://honglifecalc.com/provas-pdf/jp/kihon-joho/2026r08_fe_kamoku_a_qs.pdf` 가 200 이고, 기본정보 2026 풀기 창 아래에 출처 줄이 보이면 끝.
7. 보류된 파일: 공식 원본을 열어 남의 그림·글이 정말 없는지(또는 기관 자신의 것인지) 사람이 보고, 괜찮으면 `pdf_allow.json` 의 `approve` 에 `"cc/slug/파일 이름": "sha256 앞 12자리: 이유"` 를 넣고 그 시험만 다시 실행. 남의 저작물이면 그대로 둔다(공식 주소 연결).

## 7. 남은 점
- 표시 검사는 글자만 본다. 그림 안에 박힌 출처 표시(사진 아래 작은 글씨가 그림인 경우)는 못 찾는다 — 별책 그림이 많은 의사·간호사 시험은 처음 한 번 사람이 훑어보는 것이 안전.
- 퀸즐랜드 4과목·대만 고시·미국 연방 시험 5개는 근거는 좋지만 시험지 주소가 없거나 공개 전이다. 주소를 채우고 `ready.json` 을 'rehost' 로 바꾸면 다음 주 실행에 저절로 들어간다(대만 `.ashx` 주소는 이름 규칙을 먼저 정할 것).
- 브라질 ENEM 은 남의 지문 때문에 공식 주소 연결로 남는다. 우리 서버에 두려면 Inep 의 별도 허락이 필요하다.
