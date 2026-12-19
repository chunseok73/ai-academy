// 39권 · 9 실습 39 해답: 할 일 목록
import { useState } from 'react'

// 목록을 바꾸는 함수: 원래 배열을 고치지 말고 새 배열을 돌려줍니다
export function addTodo(todos, text) {
  const id = todos.length === 0 ? 1 : Math.max(...todos.map((t) => t.id)) + 1
  return [...todos, { id, text, done: false }] // 빈칸 1: 펼치고 끝에 더한 새 배열
}

export function toggleTodo(todos, id) {
  return todos.map((t) => (t.id === id ? { ...t, done: !t.done } : t)) // 빈칸 2
}

export function removeTodo(todos, id) {
  return todos.filter((t) => t.id !== id) // 빈칸 3
}

function Fill39() {
  const [todos, setTodos] = useState([{ id: 1, text: 'state 복습', done: true }])
  const [text, setText] = useState('')
  return (
    <>
      <h3>할 일 {todos.length}개</h3>
      <form onSubmit={(event) => {
        event.preventDefault()
        if (text.trim() === '') return
        setTodos(addTodo(todos, text))
        setText('')
      }}>
        {/* 빈칸 4 */}
        <input name="todo" value={text} onChange={(event) => setText(event.target.value)} />
        <input type="submit" value="추가" />
      </form>
      <ul>
        {todos.map((t) => (
          <li key={t.id}>
            <span style={{ textDecoration: t.done ? 'line-through' : 'none' }}
              onClick={() => setTodos(toggleTodo(todos, t.id))}>{t.text}</span>
            <button type="button" onClick={() => setTodos(removeTodo(todos, t.id))}>삭제</button>
          </li>
        ))}
      </ul>
    </>
  )
}

export default Fill39
