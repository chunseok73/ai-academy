// 39권 · 9 실습 27 state로 보이는 화면 바꾸기 (수업 10/19 React-state변경)
import { useState } from 'react'
import StudyComp2 from '../components/StudyComp2.jsx'
import HobbyComp2 from '../components/HobbyComp2.jsx'

function Ex27Mode() {
  const [mode, setMode] = useState('both') // 단계 1: state 만들기
  console.log(`mode: ${mode}`)
  const handleMode = (m) => setMode(m) // 단계 3: 바꾸는 함수를 자식에게 넘김

  let contents // 단계 2: state에 따라 보여 줄 것을 고름
  if (mode === 'study') {
    contents = <StudyComp2 onSetMode={handleMode} />
  } else if (mode === 'hobby') {
    contents = <HobbyComp2 onSetMode={handleMode} />
  } else {
    contents = (
      <>
        <StudyComp2 onSetMode={handleMode} />
        <HobbyComp2 onSetMode={handleMode} />
      </>
    )
  }
  return (
    <>
      <h2>
        <a href="/" onClick={(event) => {
          event.preventDefault()
          setMode('both')
        }}>React-state변경</a>
      </h2>
      <ol>{contents}</ol>
      <p>지금 mode: {mode}</p>
    </>
  )
}

export default Ex27Mode
