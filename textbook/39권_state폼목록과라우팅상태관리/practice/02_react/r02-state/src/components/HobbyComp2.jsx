// 39권 · 9 실습 27 자식: props를 구조 분해로 받기 (수업 10/19 HobbyComp2)
function HobbyComp2({ onSetMode }) {
  return (
    <li>
      <a href="/" onClick={(event) => {
        event.preventDefault()
        onSetMode('hobby')
      }}>취미</a>
    </li>
  )
}
export default HobbyComp2
