// 39권 · 9 실습 26 state: 바뀌면 화면을 다시 그리는 값 (수업 10/19 오후, 10/20 r04-hook UseRefComp1)
import { useState } from 'react'

function Ex26State() {
  const [count, setCount] = useState(0) // [지금 값, 바꾸는 함수] = useState(처음 값)
  let varNum = 0 // 보통 변수: 그릴 때마다 0부터 다시
  console.log(`그리기(render) count=${count}`)

  const plus = () => {
    setCount(count + 1)
    console.log(`plus 안의 count는 아직 ${count}`)
  }
  const plusVar = () => {
    varNum = varNum + 1
    console.log(`varNum은 ${varNum}이지만 화면은 그대로`)
  }
  return (
    <>
      <h2>React-state</h2>
      <p>count: {count}</p>
      <p>varNum: {varNum}</p>
      <button type="button" onClick={plus}>count 올리기</button>
      <button type="button" onClick={plusVar}>varNum 올리기</button>
      <button type="button" onClick={() => setCount(0)}>0으로</button>
      <br />
      <button type="button" onClick={() => { setCount(count + 1); setCount(count + 1) }}>두 번 부르기</button>
      <button type="button" onClick={() => { setCount((c) => c + 1); setCount((c) => c + 1) }}>함수로 두 번</button>
    </>
  )
}

export default Ex26State
