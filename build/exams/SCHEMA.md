# 시험 채점기 데이터 형식 (build/exams/<cc>/<slug>.json)

한 시험 = 파일 하나. 생성기(build/pages/gen_exams.py, 나중에)가 이 파일로
시험 목록 → 회차 페이지 → 시험지+OMR 채점 창을 그 나라 말로 만든다.

```json
{
  "cc": "br",                       // 사이트 나라 폴더 (br, jp, tw, us, ...)
  "lang": "pt-BR",
  "exam": "ENEM",                    // 현지어 공식 이름 그대로
  "slug": "enem",                    // 주소용 소문자-하이픈
  "group": "vestibular",             // vestibular|servidor|policia|militar|professor|licenca|outro (영문 고정값)
  "group_local": "Vestibular",       // 그 나라 말 분류 이름
  "org": "Inep",                     // 운영 기관 (현지어)
  "official_url": "https://...",     // 기출·정답 공식 페이지 (오늘 열어 확인한 것만)
  "applicants": {"n": 5055818, "year": 2026, "kind": "inscritos", "src": "https://..."},
  "license": {"level": "○", "text": "CC BY-ND 3.0", "src": "https://...", "rehost": true},
                                     // level: ◎ 저작권 없음 / ○ 공개 라이선스 / △ 링크+채점만 / × 불가
                                     // rehost: 시험지 PDF를 우리 서버에 올려도 되면 true
  "format": {"options": "ABCDE", "wrong_penalty": 0, "scoring": "count",
             "notes_local": "..."},  // scoring: count|penalty|net|percent|scaled_table
  "scale_table_src": null,           // 원점수→환산점수 공식 표가 있으면 URL
  "rounds": [
    {
      "year": 2025,
      "label_local": "1º dia · caderno azul",
      "date": "2025-11-09",
      "duration_min": 330,
      "sections": [{"name_local": "Linguagens", "from": 1, "to": 45},
                   {"name_local": "Ciências Humanas", "from": 46, "to": 90}],
      "files": [{"kind": "prova", "url": "https://...pdf", "label_local": "Caderno azul"},
                {"kind": "gabarito", "url": "https://...pdf"}],
      "key": "ABCDE...",            // 정답 문자열. 문항 순서대로, 문항 수와 길이 같게. 모르면 null
      "key_variants": {"1-5:ingles": "....", "1-5:espanhol": "...."},
      "annulled": [123, 132],        // 무효 문항 번호(모두 정답 처리)
      "key_src": "https://...",      // 정답을 실제로 읽은 공식 출처
      "key_checked": "2026-12-23"    // 공식 출처와 대조한 날짜. 대조 못 했으면 null
    }
  ],
  "todo_local": null,                // 못 찾은 것 메모(한국어 가능)
  "checked": "2026-12-23"
}
```

규칙
- 숫자·주소·정답은 오늘 공식 출처에서 직접 확인한 것만. 추정·기억 금지. 못 찾으면 null + todo.
- 정답은 공식 기관 PDF·페이지에서만. 학원·언론 '가답안'은 쓰지 않음(공식 정답을 언론이 그대로 옮긴 표는 공식 URL을 key_src로 적고 대조).
- 최근 10년치까지만.
- 시험지 재게시는 license.rehost=true일 때만. 아니면 files.url은 공식 주소 링크.
- 서술형만 있는 시험은 rounds.key=null, format.scoring="scaled_table" 또는 해당 방식으로 점수 계산기만.

## 서술형 (2026-12-23 추가)
많이 보는 시험은 서술형도 저장한다(답안 쓰기 + 채점 기준으로 스스로 점검하는 창을 만든다).
round 안에 다음을 추가:
```json
"essay_parts": [
  {"name_local": "Redação", "questions": "1", "marks": 1000, "time_min": null,
   "word_limit": "30 linhas",
   "mark_scheme_url": "https://...",            // 공식 채점 기준·모범답안·채점 지침 주소
   "rubric_local": ["Competência 1: ...", "Competência 2: ..."]  // 공식 채점 기준 항목 이름만(문장 복사 금지, 짧게)
  }
]
```
- 객관식이 없는 시험도 파일을 만들고 key=null, format.scoring="essay_rubric".
- 공식 채점 기준(mark scheme, marking instructions, critérios, rettevejledning 등) 주소를 꼭 넣기.

## 골라 푸는 구간 (2026-12-23 추가)
영역(sections[]) 안에 `"attempt": {"from": 36, "to": 50, "n": 10}` — 그 구간은 먼저 답한 n개만 채점(NTA NEET Section B 규칙:
10개 넘게 답하면 앞에서 먼저 답한 10개만). 덜 답하면 앞의 안 푼 문항을 빈칸으로 세고 나머지는 채점 제외.
시험 `format.correct_marks`(+ `wrong_penalty`)가 있으면 풀기 창에 점수(맞음×점수 − 틀림×감점 / 채점 문항×점수, NEET 720)도 나온다.
