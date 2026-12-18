# 권별 교재를 사이트 개념 카드·문제로 옮기기

집 노트북에서 만든 권별 교재(`Python학습\_src\volNN.txt` 원고와 권 폴더의 `practice\`)를
사이트의 `review/concept_cards/*.json`, `review/problem_bank/*.json` 형식으로 옮기는 도구입니다.
DB나 서버는 건드리지 않고, 저장소 안의 JSON 파일만 만듭니다. 서버 반영은 기존처럼
`import_problem_bank`, `import_concept_cards` 명령으로 합니다.

## 필요한 입력

입력 폴더(INPUT_DIR) 하나에 이렇게 둡니다.

- **저장소로 받을 때**: 원본 교재는 사이트 코드와 기록을 공유하지 않는 별도 브랜치
  `textbook-source`(orphan 브랜치)의 `textbook/` 폴더에만 올립니다. 사이트 브랜치에는 절대 합치지 않습니다.
  변환할 때는 `git worktree add ../textbook-source origin/textbook-source`로 따로 꺼내
  INPUT_DIR = `../textbook-source/textbook`로 씁니다.
- **채널 첨부로 받을 때**: `tools/textbook/input/`(.gitignore)에 풀어 둡니다.

서버는 사이트 반영 브랜치만 `git fetch origin <브랜치>`로 받으므로 원본 교재는 서버에 내려가지 않습니다.
서버에서 이름 없이 `git fetch`(모든 브랜치)를 하지 않습니다.

```
INPUT_DIR/
  _src/vol01.txt ... vol29.txt      원고
  _src/units.js                     단원 목록(선택)
  02권_자료형입력과조건문/practice/... 권 폴더 (또는 volumes/ 아래)
  02권_자료형입력과조건문.zip         폴더 대신 권별 ZIP도 됨 (또는 zips/ 아래, input_extracted/에 풀림)
```

원고의 `@dir` 값이 권 폴더 이름입니다. `{{file:...}}`, `{{run:...}}`, `{{sql:...}}`는 그 폴더 기준 경로입니다.
큰 데이터 파일(csv, 모델 파일)은 없어도 됩니다. 실행 결과는 원고의 ✔ 결과와 해답 파일로 확인합니다.
사이트 반영 브랜치에 들어가는 것은 이 도구와 변환 결과 JSON(review/concept_cards, review/problem_bank)뿐입니다.

## 단계

1. `python tools/textbook/parse_volume.py tools/textbook/input` 
   원고를 읽어 `tools/textbook/staging/volNN.json`을 만듭니다. 장(# 제목)마다
   개념 문단·표, 실습 파일 내용, 실행 결과, 힌트, 해답 파일을 한데 모으고,
   `topic_map.json`으로 사이트 소분류 코드를 붙입니다. 소분류를 못 찾은 장은 목록으로 알려 줍니다.
2. `python tools/textbook/draft_site_files.py` 
   staging을 읽어 `tools/textbook/drafts/` 아래에 문제·카드 초안을 만듭니다.
   - `빈칸을 완성하기`, `예제를 가리고 만들기` 실습 → code 문제 초안(시작 코드, 예상 출력, 힌트 3단계)
   - `개념과 원리` 표 → 카드 points 초안, `자주 하는 실수` 표 → mistakes 초안
3. 초안을 사람이(또는 Claude가) 다듬어 `review/` 폴더로 옮깁니다. 이때 아래 규칙을 지킵니다.

## 옮기는 규칙

- **소분류 대응**: 교재 단원 번호(예: 1-5)와 사이트 소분류(예: 1.4.1)는 다릅니다. 장 제목 단위로
  `topic_map.json`에 손으로 적어 둡니다. 사이트 목차에 없는 내용(예: 파일 입출력·예외 처리)은
  `null`로 두고 따로 정합니다.
- **문제 ID**: `<소분류>-book-<권>-<실습번호>` (예: `1.2.3-book-02-13`). 기존 `basic`, `choice`
  문제와 ID가 겹치지 않으므로 기존 문제는 그대로 둡니다. 같은 수업에 같은 제목이 있으면
  importer가 막으므로 제목은 교재 실습 제목을 씁니다.
- **개념 카드**: 소분류당 카드가 1개뿐이라 새 카드를 만들지 않고, 기존 카드에 교재의 핵심을
  더합니다. summary와 예시는 기존 것을 기본으로 두고, 교재 표·문단에서 기존 points에 없는 내용만
  points에 추가합니다(카드당 points 6개 안쪽). 흔한 실수 표는 mistakes에 합칩니다.
- **input()**: 사이트의 브라우저 실행기(Pyodide Worker)는 키보드 입력을 받지 못합니다.
  `int(input(...))` 줄은 `age = 15  # 입력 대신 값을 정해 둬요`처럼 값으로 바꾸고,
  예상 출력은 그 값으로 실제 실행해 만듭니다.
- **turtle·키보드·exe·파일 쓰기처럼 브라우저에서 못 돌리는 실습**은 choice/short/order 퀴즈로 바꿉니다.
- **SQL**: 교재는 MariaDB의 scott 스키마(emp, dept)를 씁니다. 사이트는 SQLite라서 문제마다
  `setup_sql`에 필요한 행만 넣고, MariaDB 전용 함수(`date_add`, `interval`, `if()`,
  `concat` 등)는 SQLite 문법으로 바꾼 뒤 `review.sql_runner.run_sql`로 예상 출력을 만듭니다.
  권한·프로시저·트리거처럼 SQLite에 없는 기능은 퀴즈형으로 바꿉니다.
- **3번 영역 이후(NumPy·Pandas·시각화·Django·Git·TensorFlow·LLM·FastAPI·React)**: 사이트 실행기는
  표준 Python만 돌려서(패키지를 불러오지 않음) 이 코드는 브라우저에서 실행되지 않습니다. 개념 카드는
  그대로 옮기고, 문제는 "코드의 출력 고르기(choice)", "빈칸 단어(short)", "명령 순서(order)"로 만듭니다.
  카드 예시는 교재 ✔ 결과를 output으로 붙입니다(파이썬 카드 output은 importer가 실행 검사하지 않음).
  NumPy·Pandas는 Pyodide에서 돌릴 수 있으니 나중에 실행기에서 패키지를 불러오게 바꾸면 code 문제로 바꿀 수 있습니다.
- **교재의 Slack 기록·수강생 메시지·로컬 경로(C:\...)는 옮기지 않습니다.**
- 예상 출력은 반드시 실제 실행 결과로 채우고, 교재 ✔ 결과와 다르면 이유를 확인합니다.
