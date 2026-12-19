// 38권 · 9 실습 22 컴포넌트 파일 하나 (수업 10/19 components/StudyComp1.jsx)
function StudyComp1(props) {
  return (
    <li>
      <a href="/" onClick={(event) => {
        event.preventDefault() // a 태그의 기본 동작(주소 이동)을 막음
        props.onEvent1()
      }}>학습</a>
    </li>
  )
}

export default StudyComp1
