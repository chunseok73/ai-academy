// 39권 · 9 실습 28 폼 제출 받기 (수업 10/19 React-폼)
import { useState } from 'react'

function WriteForm(props) {
  return (
    <form onSubmit={(event) => {
      event.preventDefault() // 페이지를 새로 불러오는 기본 동작을 막음
      const gubun = event.target.gubun.value // name으로 입력칸을 찾음
      const title = event.target.title.value
      props.onWrite(gubun, title)
      event.target.title.value = '' // 보낸 뒤 입력칸 비우기
    }}>
      <select name="gubun">
        <option value="study">학습</option>
        <option value="hobby">취미</option>
      </select>
      <input type="text" name="title" />
      <input type="submit" value="추가" />
    </form>
  )
}

function Ex28Form() {
  const [msg, setMsg] = useState('진행중...')
  return (
    <>
      <h2>React-폼</h2>
      <WriteForm onWrite={(g, t) => {
        console.log(`onWrite 받은 값: g=${g}, t=${t}`)
        if (g !== '' && t !== '') {
          setMsg(`넘겨진 값들: ${g} / ${t}`)
        }
      }} />
      <pre>{msg}</pre>
    </>
  )
}

export default Ex28Form
