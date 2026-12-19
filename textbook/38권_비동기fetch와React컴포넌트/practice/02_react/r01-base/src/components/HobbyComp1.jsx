// 38권 · 9 실습 22 (수업 10/19 components/HobbyComp1.jsx)
function HobbyComp1({ onEvent2 }) {
  const childMsg = '자식의 메세지'
  return (
    <li>
      <a href="/test" onClick={(event) => {
        event.preventDefault()
        onEvent2(childMsg) // 자식이 부모에게 값을 돌려줌
      }}>취미</a>
    </li>
  )
}

export default HobbyComp1
