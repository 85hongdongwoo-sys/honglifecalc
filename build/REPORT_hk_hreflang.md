# /hk/ 언어 연결(hreflang) 정리 — 2026-12-24

## 사용자 결정
- /hk/ 는 지금처럼 /tw/ 로 이동하는 쪽으로 둔다.
- 다른 쪽에서 /hk/ 를 가리키는 언어 연결만 없앤다.

## 원인
1. 나라 첫 화면 묶음(34쪽): `build/patch_hreflang.py` 가 나라 폴더를 모두 모아 묶음을 만들 때 /hk/ 도 넣어서 `zh-HK → /hk/` 줄이 들어갔다.
2. 언어 첫 화면 묶음(7쪽: /ko/, /zh/, /ru/, /id/, /hi/, /ar/, /en/iq/): 묶음 원본(pkg)에 `zh-Hant → /hk/index.html` 줄이 미리 들어 있었다. /en/iq/ 에는 언어 단추 「繁體中文」 링크도 /hk/ 로 가 있었다.
3. 사이트맵(xml)에는 /hk/ 주소나 언어 연결이 원래 없었다 (확인함).

## 고친 곳 (한 파일만)
`build/patch_hreflang.py` — 작업 흐름 파일(.github/workflows/pages.yml)은 바꾸지 않았다. 이미 있는 단계 「Add hreflang cluster for country hubs」(207번째 줄 근처, x-default 단계 앞, 사이트맵 단계들보다 앞)에서 그대로 돈다.
- 나라 묶음을 만들 때 `SKIP_HUBS = {'hk'}` 로 /hk/ 를 뺐다 → 33개 나라 + 첫 화면이 똑같은 묶음을 서로 가리킨다.
- 스크립트 끝에 정리 부분을 덧붙였다.
  - /hk/index.html: 언어 연결 줄만 모두 뺐다. 이동(새로고침·location.replace)·noindex·canonical(/tw/)은 그대로.
  - 그 밖의 모든 쪽: `zh-HK → /hk/` 줄은 지우고, 다른 언어(zh-Hant 등) → /hk/ 줄과 /hk/ 로 가는 링크는 같은 주소의 /tw/ 쪽이 있으면 /tw/ 로 바꾸고, 없으면 언어 연결 줄만 지운다.
- pkg/, tpkg/, /hk/ 폴더 원본은 건드리지 않았다.

## 시험 빌드 결과 (flock /tmp/rd_build.lock, 보통 복사, 101단계 모두 통과, 복사본은 지움)
- `hreflang="zh-HK"` 남은 쪽: 0 (전: 34)
- /hk/ 를 가리키는 언어 연결 줄: 0 (전: 41쪽), /hk/ 밖에서 /hk/ 로 가는 링크: 0
- 나라 묶음: 33쪽 모두 x-default 를 뺀 언어 연결이 똑같은 34줄 (전 35줄). x-default 는 전과 같음 (첫 화면 묶음은 /, se·my·tr·dk·no 는 원래대로 자기 주소).
- 언어 묶음 7쪽: 모두 똑같은 23줄, `zh-Hant → https://honglifecalc.com/tw/index.html`, x-default 는 그대로 /en/iq/index.html. /en/iq/ 의 「繁體中文」 단추는 /tw/index.html 로.
- _site_final12 와 비교: 바뀐 쪽 중 39쪽은 이번 수정만으로 설명됨(나라 첫 화면 33 + 언어 첫 화면 6). /hk/index.html 은 언어 연결 줄과 묶음 표시(meta hl-hubs)만 빠졌다. 그 밖의 차이는 실시간 자료(ev 299, 지진·오로라 geo 쪽과 그 관련 링크, ca 관련 링크 포함)와 다른 작업자의 아랍에미리트(ae) 새 쪽뿐.
- 빌드가 바꾼 `build/new_pages.json`(환율 단계가 늘 덧붙이는 90줄)은 빌드 전 상태로 되돌렸다.
