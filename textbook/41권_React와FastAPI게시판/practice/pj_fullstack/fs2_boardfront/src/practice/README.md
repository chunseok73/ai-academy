# 41권 · 9 실습 61 boardTools.js 만들기

src/practice/boardTools.js 에 아래 세 함수를 만들어 export 합니다. src/api.js의 함수를 불러 써도 됩니다.

1. searchAll(keyword)
   - 이름(name), 제목(subject), 내용(content) 세 가지 검색을 함께(Promise.all) 요청합니다.
   - 결과를 합치되 같은 글(idx)은 한 번만, 번호가 큰 것부터 돌려줍니다.
2. changeSubject(idx, subject)
   - 글을 받아 와서 이름과 내용은 그대로 두고 제목만 바꿔 PUT 합니다. 고친 글을 돌려줍니다.
   - 없는 번호면 오류를 던집니다(메시지에 404가 들어가게).
3. countByName()
   - 전체 목록에서 이름별 글 수를 { 이름: 개수 } 객체로 돌려줍니다.

확인: 서버를 켠 채로 fs2_boardfront 폴더에서 node tools/61_make_it_check.mjs
(다른 곳의 파일은 뒤에 경로). 확인용 글 세 개를 쓰고 끝나면 지웁니다.
