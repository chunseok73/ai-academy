# 9 실습 11 student_stats.js 만들기

이 폴더에 `student_stats.js`를 만들고, 아래 다섯 함수를 `module.exports = { ... }`로 내보냅니다.
학생 하나는 `{ name, age, enrolled, score }` 객체이고, 함수들은 **받은 배열을 바꾸지 않아야** 합니다.

| 함수 | 돌려주는 값 |
|---|---|
| findByScore(students, score) | 점수가 같은 첫 학생 객체, 없으면 undefined |
| enrolledNames(students) | 등록(enrolled가 true)한 학생 이름 배열 (원래 순서) |
| average(students) | 점수 평균(숫자). 학생이 없으면 0 |
| passScores(students, min) | min 이상 점수를 원래 순서대로 쉼표로 이은 문자열 (예: '81,91,67,89') |
| sortedNames(students, desc = false) | 이름을 가나다순으로 정렬해 '|'로 이은 문자열. desc가 true면 반대 순서 |

확인: `node 11_make_it_check.js` (다른 폴더의 파일은 `node 11_make_it_check.js 폴더`)
