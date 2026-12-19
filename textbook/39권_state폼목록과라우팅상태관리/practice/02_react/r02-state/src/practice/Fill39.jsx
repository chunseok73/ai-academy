// 39권 · 9 실습 39 빈칸 채우기: 할 일 목록 (state, 제어 입력칸, 목록 바꾸기)
// "빈칸" 표시가 있는 네 곳만 고쳐서 확인 스크립트가 모두 O가 되게 만듭니다.
// 확인: node tools/39_fill_check.mjs   (r02-state 폴더에서)
import { useState } from 'react'

// 목록을 바꾸는 함수: 원래 배열을 고치지 말고 새 배열을 돌려줍니다
export function addTodo(todos, text) {
  const id = todos.length === 0 ? 1 : Math.max(...todos.map((t) => t.id)) + 1
  todos.push({ id, text, done: false }) // 빈칸 1: 원래 배열을 고침 -> 새 배열을 돌려주게
  return todos
}

export function toggleTodo(todos, id) {
  return todos.map((t) => (t.id === id ? t : t)) // 빈칸 2: 고른 것의 done을 반대로 (새 객체)
}

export function removeTodo(todos, id) {
  return todos.filter((t) => t.id === id) // 빈칸 3: 고른 것만 남음 -> 고른 것만 빠지게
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
        {/* 빈칸 4: 입력칸이 state와 이어지지 않음 (value와 onChange) */}
        <input name="todo" />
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
