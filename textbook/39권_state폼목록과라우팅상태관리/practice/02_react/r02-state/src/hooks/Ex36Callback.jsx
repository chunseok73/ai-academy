// 39권 · 9 실습 36 useCallback과 memo: 자식을 쓸데없이 다시 그리지 않기 (수업 10/20 r04-hook UseCallbackComp1, 2)
import { memo, useCallback, useState } from 'react'

function ChildA({ onClick }) {
  console.log('  자식A 그림')
  return <button type="button" onClick={onClick}>자식A 버튼</button>
}

const ChildB = memo(function ChildB({ onClick }) { // memo: props가 같으면 다시 그리지 않음
  console.log('  자식B(memo) 그림')
  return <button type="button" onClick={onClick}>자식B 버튼</button>
})

function Ex36Callback() {
  const [count, setCount] = useState(0)
  const handleA = () => console.log('자식A 클릭') // 그릴 때마다 새 함수
  const handleB = useCallback(() => console.log('자식B 클릭'), []) // 처음 만든 함수를 계속 씀
  console.log(`부모 그림 count=${count}`)
  return (
    <>
      <h2>useCallback과 memo</h2>
      <p>
        count: {count} <button type="button" onClick={() => setCount(count + 1)}>count 올리기</button>
      </p>
      <ChildA onClick={handleA} /> <ChildB onClick={handleB} />
    </>
  )
}

export default Ex36Callback
