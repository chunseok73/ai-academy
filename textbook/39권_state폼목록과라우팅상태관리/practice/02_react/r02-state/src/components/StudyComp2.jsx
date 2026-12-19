// 39권 · 9 실습 27 자식: 눌리면 부모가 준 onSetMode를 부른다 (수업 10/19 StudyComp2)
function StudyComp2(props) {
  return (
    <li>
      <a href="/" onClick={(event) => {
        event.preventDefault()
        props.onSetMode('study')
      }}>학습</a>
    </li>
  )
}
export default StudyComp2
