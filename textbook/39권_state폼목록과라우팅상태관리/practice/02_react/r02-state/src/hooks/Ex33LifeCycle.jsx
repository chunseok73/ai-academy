// 39권 · 9 실습 33 useEffect와 컴포넌트 생명주기 (수업 10/20 r03_life LifeCycle.jsx)
import { useEffect, useState } from 'react'

function BoxComp(props) {
  console.log('(1) step1 그리기 시작')
  const [position, setPosition] = useState(props.initPosition)
  const [leftCount, setLeftCount] = useState(1)
  const boxStyle = {
    backgroundColor: 'red', position: 'relative', textAlign: 'center', color: 'white',
    width: '100px', height: '60px', margin: '10px', lineHeight: '60px', left: `${position}px`,
  }
  const moveLeft = () => {
    setPosition(position - 10)
    setLeftCount(leftCount + 1)
  }
  const moveRight = () => setPosition(position + 10)

  useEffect(() => {
    console.log(`(3) step3 effect 실행 (leftCount=${leftCount})`)
    return () => console.log(`(4) step4 정리(cleanup) (leftCount=${leftCount})`)
  }, [leftCount]) // 의존성 배열: leftCount가 바뀔 때만 (4)(3)을 다시 함

  console.log('(2) step2 그리기 끝')
  return (
    <>
      <div style={boxStyle}>{leftCount}</div>
      <input type="button" value="좌측이동" onClick={moveLeft} />
      <input type="button" value="우측이동" onClick={moveRight} />
    </>
  )
}

function Ex33LifeCycle() {
  const [show, setShow] = useState(true)
  return (
    <>
      <h2>React훅-useEffect</h2>
      <button type="button" onClick={() => setShow(!show)}>상자 {show ? '숨기기' : '보이기'}</button>
      {show && <BoxComp initPosition={50} />}
    </>
  )
}

export default Ex33LifeCycle
