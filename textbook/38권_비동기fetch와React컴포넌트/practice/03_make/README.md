# 9 실습 25 MyComps.jsx 만들기

`practice/02_react/r01-base/src/practice/MyComps.jsx` 파일을 만들고, 아래 세 컴포넌트를 **이름 붙은 export**로,
그리고 세 컴포넌트를 함께 쓰는 `App`을 **export default**로 내보냅니다.

| 컴포넌트 | 받는 props | 그려야 하는 HTML |
|---|---|---|
| Title | text | `<h2>text</h2>` |
| ItemList | title, items(글자 배열) | `<li>title</li><ul><li>항목1</li>...</ul>` (items가 비면 ul 안이 빈 채로) |
| Badge | label, color(기본값 'gray') | `<span class="badge" style="color:색">label</span>` |

App은 `<Title text="오늘의 공부" />`, 학습(Python, React)과 취미(수영) ItemList 두 개를 `<ol>` 안에, Badge 하나를 그립니다.

확인 (r01-base 폴더에서): `node tools/25_make_it_check.mjs`
다른 곳의 파일은 `node tools/25_make_it_check.mjs 파일경로`
