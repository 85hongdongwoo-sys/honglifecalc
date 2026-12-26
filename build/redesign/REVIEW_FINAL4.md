# 새 디자인 최종 검토 4 — 베트남(/vn/)·터키(/tr/)·나이지리아(/ng/)·남아공(/za/) (2026-12-23)

## 결론
| 나라 | 판정 |
|---|---|
| 베트남 (/vn/) | 배포 가능 (아래 고친 것 1·2·3 반영 뒤) |
| 터키 (/tr/) | 배포 가능 (아래 고친 것 1·3 반영 뒤) |
| 나이지리아 (/ng/) | 배포 가능 |
| 남아공 (/za/) | 배포 가능 |
| 이미 올라간 10개 나라·첫 화면 | 영향 없음 (버전 글자·사이트맵·공용 파일의 나라별 추가만) |

검토용 빌드 `/home/claude/_site_final4` 는 **배포 전이라 지우지 않고 남겨 둠**. 올리기(푸시·커밋)는 하지 않음.

## 고친 것 (가장 작은 변경)
1. **숨겨 두었던 깨진 계산기 4쪽이 새 디자인에서 링크되던 것** — `build/redesign/data/vn.json`·`tr.json` 의 `exclude`(+ 같은 내용을 `_make_vn.py`·`_make_tr.py` 에도).
   - 대상: `/vn/tinh-lai-vay.html`, `/vn/tinh-lai-kep-2.html`, `/tr/kredi-hesaplama-2.html`, `/tr/bilesik-faiz-hesaplama-2.html`.
   - 증상: 입력 칸·결과가 모두 영어("Loan amount", "Monthly payment")이고 금액이 `undefined1,580.17` 처럼 나옴. 원래 검색 제외(noindex)·사이트맵 없음·**링크 0개**였는데, 새 분야 페이지·사이드바가 6~14쪽에서 링크함.
   - 고침: 새 디자인 대상에서 뺌 → 네 쪽은 원본(`_site`)과 똑같고 링크 0개로 돌아감. 같은 주제의 제대로 된 쪽(`tinh-tien-tra-gop`, `tinh-lai-kep`, `kredi-hesaplama`, `bilesik-faiz-hesaplama`)은 그대로 보임.
   - 터키 가을 묶음(9~11월)의 `kredi-hesaplama-2` 를 `kredi-hesaplama` 로 바꿈.
   - 두 생성 스크립트를 다시 돌려 나온 파일 = 손으로 고친 파일(고치기 전에도 다시 돌려 같은 파일이 나오는 것 확인).
2. **베트남 계산기의 별점 칸이 영어("Was this tool helpful?", "1 star")** — `build/ux/hl-rate.js` 에 베트남어 글(`/vn/` 주소이면서 페이지 언어가 `vi` 일 때만) 추가. 확인: "Công cụ này có giúp ích cho bạn không?", 별 단추 "1 sao".
3. **'최근 쓴 계산기' 띠와 '지난번 입력값을 불러왔어요' 알림이 터키·베트남에서 영어("Recently used", "Your last inputs were restored", "Clear")** — `overlay/assets/app.js` 의 글 목록(`RT`)에 `tr`·`vi` 두 줄 추가(원래 있던 문제, 새 디자인 첫 화면·시험 목록 아래에서 눈에 띔).
   - 확인: "Son kullanılanlar" / "Son girdiğiniz değerler yüklendi" / "Temizle", "Dùng gần đây" / "Đã tải lại số liệu bạn nhập lần trước" / "Xóa".
   - 페이지 언어 앞 두 글자가 `tr`·`vi` 일 때만 쓰임 → 다른 나라 화면은 그대로. 빌드에서는 `_site` 의 `assets/app.js` 같은 줄에 똑같이 적용(배포에서는 풀기 단계가 overlay 를 덮어씀; 그 줄은 뒤 단계들이 바꾸지 않아 두 파일에서 글자가 같음을 확인).
- 화면 파일 버전 `ASSET_V`: `20261223f` → `20261223g` (한 번만).

고친 뒤 처음부터 다시 만들고 2~7장을 다시 확인함.

## 1. 새로 만들기
- `rm -rf _site_final4; cp -a _site _site_final4`(보통 복사) → `overlay/assets/cards/`(카드 그림)·`build/ux/hl-rate.js`·위 3의 `app.js` 한 줄(배포에서는 풀기 단계·`patch_rate.py` 가 하는 일) → 배포 설정의 `patch_root_us.py` 다음 3단계:
  - `patch_redesign.py`: 끝 코드 0. 새 나라 vn 272쪽·tr 262쪽·ng 15쪽·za 18쪽, 분야 18·17·16·18개, 새 주소 vn 20·tr 46·ng 9·za 10, 터키 시험 회차 56개. 이미 올라간 10개 나라 수는 지난번과 같음.
  - `patch_ads_noindex.py`: 83곳(지난번 53 + 새 검색 제외 쪽 30 = vn 3·tr 4·ng 11·za 12). 끝 코드 0.
  - `patch_sitemap_clean.py`: 554줄(네이버 413·그림 122·기본 19) — 지난 배포와 같은 수. 끝 코드 0.
- 파일 열기 추적(strace, 두 번 모두): 저장소와 빌드 폴더 밖의 `/home/claude`·`/tmp` 를 읽은 곳 없음.
- `build/exams/_add/`(올리지 않는 폴더): 모든 나라에서 본 파일에 없는 회차 0개 → 결과에 영향 없음(빼고 올려도 같음).

## 2. 이미 올라간 10개 나라·첫 화면 (`_site_final3` 과 모든 파일 비교)
- 빠진 파일 0. 버전 글자만 다른 파일 4,334개(us 698·jp 691·de 593·es 458·fr 453·br 443·id 353·zh 298·in 184·mx 162·첫 화면 1). **10개 나라 폴더에서 그 밖에 바뀐 파일 0.**
- 그 밖에 바뀐 것:
  - `sitemap.xml`: 빠진 주소 0, 새 주소 85(tr 46·vn 20·za 10·ng 9). `sitemap-naver.xml`: 똑같음.
  - `sitemap-images.xml`: 1,332 → 1,374주소, 1,451 → 1,493장. 기존 항목 바뀐 것 0.
  - 공용 파일: `assets/rd/rd.js`(잘로·메신저 단추 — `data-sh=zalo/messenger` 일 때만), `rd.css`(잘로 단추 색 한 줄), `rd-exam.js`(점수 소수점 기호 `C.r_dec` — 터키만 넣음, 없으면 그대로 `.`), `assets/hl-rate.js`(터키·베트남 글), `assets/app.js`(위 3), 검색 목록 `assets/search/{vn,tr,ng,za}.json`.
  - 공용 파일 변경은 모두 그 나라 주소·언어·단추일 때만 동작함을 코드로 확인. `gen_exams.py`의 시간 표기(`hm`)는 데이터 파일에 `exam.t_hm` 이 있을 때만 바뀜(터키만), `rdlib.py`의 날짜 틀(`{dd}`·`{mm}`)은 기존 `{m}`·`{d}` 결과를 바꾸지 않음, `check_solve.py`는 점수 읽을 때 쉼표를 마침표로 바꾸는 것뿐.
- 새 파일 334개: 카드 그림 119장(vn 42·tr 43·ng 15·za 19), 분야 앱 73개(`app/m/{vn,tr,ng,za}-cat-*`), 나머지는 네 나라 폴더 안뿐.

## 3. 정답 대조 (`check_solve.py`, 나라 하나씩, 고친 뒤 빌드에서 다시)
- au·br·jp·us·cl·de·se·tr·pl·in **10번 모두 끝 코드 0, 모두 일치**. 터키: 자료 26개, 회차 59개, 문항 3,176개, 풀기 시험 528번.
- 터키 점수 표시 직접 확인: YKS TYT 2025 Türkçe 9개 맞음·3개 틀림 → **"Net 8,25 / 40"**(휴대폰·컴퓨터 둘 다). 사진 `tr_solve_net_390.png`.
- 터키 2019 TYT 72번: 원본에서 '무효(정답 처리)' → '채점 제외'로 바뀜(ÖSYM 안내서 3.10.1 "değerlendirme dışı" 근거 적힘). 대조 도구도 제외로 일치 확인.

## 4. 화면 (휴대폰 390 · 컴퓨터 1280, 이 빌드를 honglifecalc.com 주소로 띄움)
- 확인한 쪽(× 2 크기):
  - vn: 첫 화면, 분야 Thuế·Sức khỏe, 계산기 Lương Gross–Net·Thuế TNCN·Tính tiền trả góp·BMI, 시험 분야, 공지, 질문.
  - tr: 첫 화면, 분야 İş ve maaş·Vergi ve harçlar, 계산기 Brütten nete·Kıdem tazminatı·Kredi·KDV, 시험 분야, YKS TYT 목록, YKS TYT 2025·LGS 2025, 풀기 창, 공지, 질문 (+ 영어 쌍둥이 쪽 1개 — 원래대로 옛 디자인, 원본과 같음).
  - ng: 첫 화면, 분야 Salary & PAYE·Loans & budget, 계산기 PAYE·NHF·Pension·Loan, 시험 분야(JAMB·WAEC 준비 중), 공지, 질문.
  - za: 첫 화면, 분야 Tax & VAT·Salary & work, 계산기 Take-home pay·Transfer duty·VAT·Severance, 시험 분야(Matric 준비 중), 공지, 질문.
- 사진: `/home/claude/redesign_shots/final4/`(전체·윗부분 `_top`, 나라별 모음 `sheet_*`). 직접 봄.
- 화면보다 넓은 요소 0, 가로 스크롤 0, 페이지 오류 0, 사이트 안 404 0, 쪽마다 제목 하나(풀기 창은 다른 나라와 같이 제목 없음·검색 제외).
- 잘린 글: 카드 설명 말줄임(디자인)뿐. 검색 칸 숨김 이름표(화면 읽기용)는 원래 숨김.
- 언어: 한글 0(본문·속성 글 모두). 베트남 성조 표기 정상, 터키 ı·İ·ş·ğ 정상(예: "Bağlantıyı kopyala", "Sınavlar"). 영어 나라는 현지 용어(PAYE, NHF, RSA, danfo / SARS, UIF, BCEA, transfer duty, matric). 화면 틀 영어는 상표 "Hong Life Calculators" 뿐(다른 나라와 같음). 위 2·3 고친 뒤 터키·베트남 화면 틀의 영어 0.
- 날짜·숫자: 터키 ₺1.200,00 · 05.06.2022 · 14 Aralık 2026 · "1 sa 20 dk", 베트남 26.215.000 ₫, 나이지리아 ₦500,000, 남아공 R 32 307,69. 공지 목록 날짜 `2026-12-18` 꼴은 이미 올라간 나라와 같은 형식.
- 공유 단추:
  - vn: Zalo → Facebook → Messenger → 링크 복사. 컴퓨터: 잘로·메신저 누르면 링크 복사 + chat.zalo.me / messenger.com 새 창. 휴대폰: 잘로 → 기기 공유 창(페이지 주소 넘어감), 메신저 → 앱 주소(`fb-messenger://share`).
  - tr: WhatsApp → X → Facebook → Telegram → 링크 복사(wa.me 에 터키어 문구 "Şu araca bir bak: …").
  - ng: WhatsApp → Facebook → X → Telegram → Copy link. za: WhatsApp → Facebook → X → Copy link.
- 계산 결과: 16개 계산기를 원본(`_site`)과 새 빌드에서 첫 값·바꾼 값(1,234,567) 모두 비교 → 모두 같음.

## 5. 그림 설명 글
- `card_alt.json` 632개 = `card_images.json` 632개(빠진 것 0).
- 나라마다 무작위 10쪽: 카드 그림 vn 39·tr 23·ng 28·za 31개 모두 설명 글 있음, 그 그림의 설명과 일치, 그 나라 말(베트남 성조 표기·터키 글자 포함), 파일 있음, 한글 0.
- 그림 12장(나라마다 3장)을 설명 글과 눈으로 대조 → 모두 맞음(`alt_sheet.png`).

## 6. 검색 노출 (네 나라)
- 기존 페이지 598개(vn 279·tr 284·ng 16·za 19, 이동 페이지 698개 별도): 제목·설명·대표 주소·다른 언어 연결·검색 제외 표시·h1·구조화 데이터 바뀐 것 0, 이동 페이지 바뀐 것 0.
- 새 페이지 117개: 검색에 내보낼 85개 모두 사이트맵에 있고 대표 주소 맞음, h1 하나, 구조화 데이터 문법 오류 0. 검색 제외 30개(풀기·글쓰기 창 8, 계산기 없는 분야 22)는 사이트맵에 없고 광고 코드 없음.
- 사이트맵·그림 사이트맵: XML 읽기 통과, 네 나라 주소 모두 파일 있음·검색 제외 아님, 그림 파일 모두 있음·설명 있음.
- 내부 링크: 네 나라 링크 111,877개 — 깨진 링크 0.
- 참고(고치지 않음): `/ng/category/exams-and-results.html`·`/za/category/matric-and-exams.html` 은 공개 시험·계산기가 아직 없어 생성기 규칙대로 사이트맵에 넣지 않았지만 검색 제외 표시도 없음(내용은 안내 글·'준비 중' 목록). 시험을 공개하면 자동으로 사이트맵에 들어감.

## 7. 다른 나라
- 무작위 40쪽(au·ca·en·hi·it·ko·my·nl·no·pl·ru·se·tw·uk) → 40개 모두 원본과 같음. 전체로도 14개 나라·assets·app 밖 파일 15,179개 중 바뀐 것 0.

## 8. 남은 것 (원래 있던 문제, 이번에 고치지 않음)
- 사주 쪽(`/tr/kore-saju-hesaplama.html`, `/vn/xem-la-so-tu-tru.html`) 표 머리에 `undefined` 글자 3곳(원본에도 있음, 검색 제외 쪽). 새 디자인이 링크를 늘림(tr 63→119, vn 0→8쪽).
- 읽기 속도 쪽(`/tr/home/okuma-hizi-hesaplama.html`, `/vn/home/do-toc-do-doc.html`) 계산 과정 줄에 `NaN`(원본에도 있음).
- 사이트 검색 목록(`assets/search/vn.json`·`tr.json`)에 위 1의 네 쪽이 원래부터 들어 있음.
- `app.js` 의 휴대폰 '홈 화면에 추가'·퍼가기 글에 터키어가 없음(영어로 나옴, 아이폰 안내 창 등 일부 상황).
- 중국(간체) 화면의 '최근 쓴 계산기' 띠도 영어("Recently used") — 이미 올라간 나라라 이번에 손대지 않음. 위 3과 같은 자리에 `zh` 한 줄이면 됨.
- 빼낸 두 터키 쪽의 카드 그림(`tr-kredi-taksit.webp`, `tr-bilesik-faiz-aylik.webp`)은 쓰이지 않지만 올려도 해 없음.

## 9. 올릴 파일 (저장소 /home/claude/honglifecalc)
수정:
- `build/redesign/rdlib.py`(ASSET_V·날짜 틀), `build/pages/gen_exams.py`, `build/exams/check_solve.py`
- `build/redesign/assets/rd.js`, `rd.css`, `rd-exam.js`
- `build/redesign/card_images.json`, `build/redesign/card_alt.json`
- `build/ux/hl-rate.js`, `overlay/assets/app.js`
- `build/exams/tr/yks-tyt.json`, `build/exams/tr/yks-ayt.json`
새 파일:
- `build/redesign/data/{vn,tr,ng,za}.json`, `build/redesign/data/_make_{vn,tr,ng,za}.py`
- `build/cards/scenes_{vn,tr,ng,za}.py`, `build/cards/src/{vn,tr,ng,za}-*.svg`(119개)
- `overlay/assets/cards/{vn,tr,ng,za}-*.webp`(119개) — **꼭 필요**(없으면 카드 그림이 안 나옴)
- 보고서: `build/redesign/REPORT_{vn,tr,ng,za}.md`, `build/redesign/REVIEW_FINAL4.md`
빼야 할 것: `build/__pycache__/`(바뀐 .pyc), `build/exams/_backup/`, `build/exams/_add/`, `build/exams/_add2/`, 작업 폴더(`/home/claude/rv` 등). 비밀 정보 든 파일 없음.
