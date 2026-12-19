// 39권 · 9 실습 29 제어 컴포넌트: 입력칸의 값을 state가 쥔다 (수업 10/20 r07-board ArticleUpdate)
import { useState } from 'react'

function Ex29Controlled() {
  const [name, setName] = useState('')
  const [subject, setSubject] = useState('처음 제목')
  const [saved, setSaved] = useState('')
  const empty = name.trim() === '' || subject.trim() === ''

  return (
    <>
      <h2>React-제어 컴포넌트</h2>
      <form onSubmit={(event) => {
        event.preventDefault()
        setSaved(`${name} / ${subject}`)
        setName('') // state를 비우면 입력칸도 비워짐
      }}>
        이름: <input name="name" value={name} onChange={(event) => setName(event.target.value)} />
        <br />
        제목: <input name="subject" value={subject} onChange={(event) => setSubject(event.target.value)} />
        <span> ({subject.length}글자)</span>
        <br />
        <input type="submit" value="저장" disabled={empty} />
        <button type="button" onClick={() => setSubject(subject.toUpperCase())}>제목 대문자로</button>
      </form>
      <p>미리 보기: {name || '(이름 없음)'}님의 글 「{subject}」</p>
      <p>저장된 값: {saved}</p>
    </>
  )
}

export default Ex29Controlled
