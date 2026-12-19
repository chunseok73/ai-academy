// 39권 · 9 실습 40 해답: 공부 목록 앱 (react-router + zustand)
import { useState } from 'react'
import { Link, NavLink, Route, Routes, useNavigate, useParams } from 'react-router'
import { create } from 'zustand'

export const useStudyStore = create((set) => ({
  items: ['Python', 'React'],
  addItem: (name) => set((state) => (state.items.includes(name) ? state : { items: [...state.items, name] })),
  removeItem: (name) => set((state) => ({ items: state.items.filter((x) => x !== name) })),
}))

function ListPage() {
  const items = useStudyStore((s) => s.items)
  return (
    <>
      <ul>
        {items.map((x) => (
          <li key={x}><Link to={`/item/${x}`}>{x}</Link></li>
        ))}
      </ul>
      <p>{items.length}개</p>
    </>
  )
}

function AddPage() {
  const addItem = useStudyStore((s) => s.addItem)
  const navigate = useNavigate()
  const [text, setText] = useState('')
  return (
    <form onSubmit={(event) => {
      event.preventDefault()
      if (text.trim() === '') return
      addItem(text.trim())
      navigate('/')
    }}>
      <input name="item" value={text} onChange={(e) => setText(e.target.value)} />
      <input type="submit" value="추가" />
    </form>
  )
}

function ItemPage() {
  const { name } = useParams()
  const removeItem = useStudyStore((s) => s.removeItem)
  const navigate = useNavigate()
  return (
    <>
      <h2>{name}</h2>
      <button type="button" onClick={() => {
        removeItem(name)
        navigate('/')
      }}>지우기</button>
    </>
  )
}

export default function MyStudyApp() {
  return (
    <>
      <nav>
        <NavLink to="/" end>목록</NavLink>
        <NavLink to="/add">추가</NavLink>
      </nav>
      <Routes>
        <Route path="/" element={<ListPage />} />
        <Route path="/add" element={<AddPage />} />
        <Route path="/item/:name" element={<ItemPage />} />
        <Route path="*" element={<p>없는 페이지입니다</p>} />
      </Routes>
    </>
  )
}
