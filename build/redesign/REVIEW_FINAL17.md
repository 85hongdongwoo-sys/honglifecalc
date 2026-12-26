# 최종 검토 17 — 실시간 지진 지도 3D 지구본 (9쪽) + 물결 고리 (2026-12-25)

판정: **배포해도 됨** (아래 고친 것 포함). 커밋·푸시는 하지 않았습니다.

## 1. 파일·다시 만들기·사용 허락

- `build/geo/gen_quake.py`: 승인된 9쪽(us·zh·jp·tr·ph·ca·nz·in·en)에만 단추 스크립트 1개를 붙임. 단추 파일 내용의 해시로 `?v=` 를 붙여 캐시 문제 없음.
- `overlay/assets/quake.js`: 지도를 다시 그릴 때 `window.QKDATA` 와 `qk:data` 알림 한 줄만 더함. 기존 동작 그대로.
- `build/quake3d/`: 원본·`package.json`·`package-lock.json`·`build.mjs`·시험 파일. `build/quake3d/.gitignore` 와 저장소 맨 위 `.gitignore` 가 모두 `node_modules/` 를 빼므로 올라가지 않음(`git check-ignore` 로 확인, 207MB).
- 깨끗한 곳에서 `npm ci && node build.mjs` 를 다시 해 보니 **글자 하나까지 같은 결과**(처음 원본, 그리고 이번에 고친 뒤 원본 두 번 모두). 두 번 연달아 만들어도 같음.
- 묶음에 실제로 들어간 꾸러미 16개(리액트·리액트 돔·스케줄러 2판·리액트 스리 파이버·드레이·three·three-stdlib·camera-controls·zustand·its-fine·suspend-react·react-use-measure·react-reconciler·use-sync-external-store·@babel/runtime)를 묶기 기록으로 뽑아 보니 **모두 MIT**. 아파치·BSD 꾸러미(rapier, draco, hls 등)는 설치만 되고 묶음에는 0바이트.
- 원래 묶음 끝에는 리액트 쪽 알림 글만 있고 three·리액트 스리 파이버 등 나머지 MIT 알림이 없었음 → **고침**:
  - `build.mjs` 가 묶을 때 실제로 들어간 꾸러미의 LICENSE 를 모아 `overlay/assets/quake3d/THIRD-PARTY-NOTICES.txt` 를 만들고(MIT 가 아니면 멈춤), 지구 사진(미항공우주국 블루 마블, 공개 자료) 출처도 적음. LICENSE 파일이 없는 리액트 스리 파이버는 MIT 원문을 넣음.
  - 묶음 맨 앞에 알림 파일 위치를 적은 한 줄 주석을 넣음.

## 2. 9쪽 동작 (390px·1280px, 헤드리스 크롬 소프트웨어 웹지엘, 새로 만든 시험 사본)

| 확인 | 결과 |
|---|---|
| 단추 위치 | 9쪽 × 2너비 모두 지도 안 오른쪽 위, 확대 단추·출처 표시와 겹침 0, 쪽 가로 넘침 0 |
| 단추 글자 | 3D view / 3D 地球 / 3D表示 / 3D görünüm (쪽 언어와 맞음) |
| 처음 열 때 | 지구본 파일 요청 0, 단추 파일만 받음 |
| 누른 뒤 | 지구본 파일 + 휴대폰 1024·컴퓨터 2048 사진, 그림판 생김, 범례·조작 단추 쪽 언어, 「평면 지도」로 돌아가면 지도 다시 보이고 단추로 초점 돌아옴 |
| 웹지엘 끔 | 9쪽 × 2너비 모두 지구본 파일 안 받고 쪽 언어 안내(영·중·일·튀르키예어 문장 확인) |
| 콘솔 오류 | 우리 사이트 오류 0 (바깥 주소는 시험 환경에서 막혀 뺌) |

화면 사진을 직접 봄: 휴대폰에서 지구가 잘리지 않고 범례·단추가 겹치지 않음, 컴퓨터 화면도 정상.
시험 끝에 사본·사진은 지웠습니다.

### 장소 이름 옮기기 (언어별 60곳 표본: 저장된 스냅숏 108곳 + 어려운 꼴 34개)

중국어 간체는 고칠 것 없음(대만은 「中国台湾」, 16방위 「东北偏东」 등 바름). 일본어·튀르키예어에서 틀린 곳을 찾아 **고침**:

| 원문 | 전 | 후 |
|---|---|---|
| 6 km N of Gölcük, Turkey (튀르키예어) | Gölcük’un (모음 ö·ü 를 o·u 로 바꿔 버려 모음 조화가 틀림) | Gölcük’ün |
| 12 km S of Ürgüp, Turkey | Ürgüp’un | Ürgüp’ün |
| 20 km E of Hualien City, Taiwan | Hualien City’in | Hualien City’nin |
| off the coast of Oregon | Oregon, ABD kıyısı açıkları | Oregon (ABD) kıyısı açıkları |
| near the coast of central Chile (일본어) | チリ中部岸付近 | チリ中部沿岸 |

튀르키예 지역 이름에 ö·ü 가 많아(Gölcük, Düzce, Kütahya…) 튀르키예 쪽에서는 중요한 고침입니다. 시험 파일에 이 6가지 예를 더함(모두 22개, 실패 0, 사전에 없는 이름 0).
시간 형식: en-US「Dec 18, 2026, 09:54 PM」, en-NZ·en-IN「18 Dec 2026」, ja「2026年12月18日 21:54」, tr「18 Ara 2026 21:54」·소수점 쉼표「5,4」, zh「2026年12月18日 21:54」 — 모두 맞음.
남은 작은 점: 「The Geysers’in」처럼 소리와 철자가 다른 영어 마을 이름은 철자대로 어미가 붙음(드묾).

## 3. 무게

| 파일 | 크기 | 압축 전송 |
|---|---|---|
| quake3d-btn.js (쪽 열 때) | 7.7 KB | 3.2 KB |
| quake3d.js (누를 때만) | 946 KB | 266 KB |

처음 쪽 무게 증가는 단추 파일 3.2KB 뿐임을 요청 기록으로 확인.

## 4. 검색 영향

- 정식 배포 흐름 103단계로 사본 1벌(`flock`, 일반 복사, 실패 0), `_site_final15` 와 비교.
- 9쪽: 제목·설명·정규 주소·og·구조화 자료(날짜 빼고)·h1·h2·본문 글자 그대로. 차이는 단추 스크립트 1줄·실시간 자료뿐. 예외는 튀르키예 쪽(아래 6).
- 단추가 들어간 쪽은 정확히 9쪽. 나머지 차이는 판 번호·날짜·실시간 숫자, 동시에 하던 다른 작업(멕시코 새 4쪽 등)뿐이고 이번 작업과 관계없음.

## 5. 접근성

- 모든 단추에 쪽 언어 이름(글자). 지구본 영역 이름(aria-label), 카드 닫기 단추 이름 있음.
- 동작 줄이기 설정: 9쪽 모두 처음부터 멈춤(「Rotate/旋转/回転/Döndür」), 1.3초 간격 두 화면이 같음(고리도 멈춤).
- **고침**: 멈추기 단추가 글자도 바뀌고 `aria-pressed` 도 바뀌어 화면 읽기 프로그램에서 「Rotate, 눌림」처럼 헷갈리게 읽혔음 → `aria-pressed` 를 빼고 글자만 바뀌게 함.
- 남은 권고(막지 않음): 3D 를 열면 「3D 보기」 단추가 숨으면서 초점이 문서 처음으로 감 → 나중에 「평면 지도」 단추로 초점을 옮기면 더 좋음. 지구본 위 점은 키보드로 고를 수 없지만, 같은 자료가 평면 지도 아래 목록에 있음.

## 6. 튀르키예 쪽 html lang

- 원인: 생성기가 튀르키예 폴더의 첫 영어 쪽(50-30-20-budget-calculator)을 틀로 써서 `en-TR` 를 물려받음. 제목·본문은 튀르키예어.
- 고침: `gen_quake.py` 에서 틀의 언어가 쪽 언어와 다르면 `{언어}-{나라}` 로 바꿈. 지진 15쪽 중 해당은 튀르키예 1쪽뿐.
- 전 `<html lang="en-TR">` → 후 `<html lang="tr-TR">` (튀르키예 첫 쪽과 같은 값). 정규 주소 그대로, 이 쪽에는 원래 hreflang 이 없음(생성기가 지움) — 일관됨.
- 덤으로 lang 을 보는 뒤 단계들이 튀르키예어로 바꿔 줌: 「You may also like」→「Bunlar da ilginizi çekebilir」, 꼬리말 「Terms · Contact」→「Kullanım koşulları · İletişim」, 목록 시간 「8 hr. ago · 12/24/26」→「9 sa. önce · 24.12.2026」.
- 남은 것(따로 고칠 거리): 영어 틀 때문에 꼬리말 일부(「All calculators · Privacy · Contact」, 「Estimates for information only…」, 「About · Editorial policy · Report an error」)가 아직 영어. 생성기가 튀르키예어 틀을 고르게 하면 풀림.

## 참고

- 시험 사본을 만드는 동안 `build/new_pages.json` 을 만들기 전 상태로 되돌렸음. 그 뒤 다른 작업(rv16)이 이 파일을 다시 바꾸고 있었음 — 이번 커밋에 넣지 않음.
- `.github/workflows/pages.yml` 의 바뀐 부분은 시험지 PDF 작업 몫이라 넣지 않음.

## 커밋할 파일 (이번 작업만)

```
build/geo/gen_quake.py
overlay/assets/quake.js
build/quake3d/.gitignore
build/quake3d/REPORT.md
build/quake3d/build.mjs
build/quake3d/package.json
build/quake3d/package-lock.json
build/quake3d/src/dict.js
build/quake3d/src/i18n.js
build/quake3d/src/loader.js
build/quake3d/src/main.jsx
build/quake3d/src/place.js
build/quake3d/src/rings.js
build/quake3d/src/three-r3f.js
build/quake3d/test/place.test.mjs
overlay/assets/quake3d/quake3d.js
overlay/assets/quake3d/quake3d-btn.js
overlay/assets/quake3d/THIRD-PARTY-NOTICES.txt
overlay/assets/quake3d/earth-1024.jpg
overlay/assets/quake3d/earth-2048.jpg
build/redesign/REVIEW_FINAL17.md
```
