// 39권 · 9 실습 35 useRef: 다시 그려도 남는 값, 태그 직접 잡기 (수업 10/20 r04-hook UseRefComp1, 2)
import { useEffect, useRef, useState } from 'react'

function RefCompare() {
  const [stateNum, setStateNum] = useState(0)
  const refNum = useRef(0) // { current: 0 } 상자. 바꿔도 다시 그리지 않음
  let varNum = 0
  return (
    <div>
      <p>stateNum: {stateNum} / refNum: {refNum.current} / varNum: {varNum}</p>
      <button type="button" onClick={() => setStateNum(stateNum + 1)}>stateNum 올리기</button>
      <button type="button" onClick={() => {
        refNum.current = refNum.current + 1
        console.log(`refNum ${refNum.current}`)
      }}>refNum 올리기</button>
      <button type="button" onClick={() => console.log(`varNum ${++varNum}`)}>varNum 올리기</button>
    </div>
  )
}

function PwdCheck() {
  const pwdRef1 = useRef(null) // ref={pwdRef1} 을 단 태그가 current에 들어감
  const pwdRef2 = useRef(null)
  useEffect(() => {
    console.log('pwdRef1.current는', pwdRef1.current.tagName, pwdRef1.current.name)
    pwdRef1.current.focus() // 화면이 뜨면 첫 칸에 커서
  }, [])

  const checkPwd = () => {
    const [a, b] = [pwdRef1.current.value, pwdRef2.current.value]
    if (a === '') {
      alert('비밀번호를 입력해주세요')
      pwdRef1.current.focus()
    } else if (a === b) {
      alert('비밀번호 일치(O)')
    } else {
      alert('비밀번호 불일치(X)')
      pwdRef1.current.value = ''
      pwdRef2.current.value = ''
      pwdRef1.current.focus()
    }
  }
  return (
    <form>
      비밀번호1: <input type="password" ref={pwdRef1} name="pwd1" autoComplete="new-password" />
      <br />
      비밀번호2: <input type="password" ref={pwdRef2} name="pwd2" autoComplete="new-password" />
      <br />
      <button type="button" onClick={checkPwd}>비밀번호 일치확인</button>
    </form>
  )
}

function Ex35Ref() {
  return (
    <>
      <h2>useRef 비교</h2>
      <RefCompare />
      <h2>useRef 사용</h2>
      <PwdCheck />
    </>
  )
}

export default Ex35Ref
