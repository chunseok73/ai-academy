// 42권 · 41권과 같음 · 9 실습 54 주소와 화면 잇기 (수업 fs2_boardfront App.jsx)
import { Route, Routes } from 'react-router'
import List from './components/board/List'
import Write from './components/board/Write'
import Content from './components/board/Content'
import Update from './components/board/Update'
import Search from './components/board/Search'
import NotFound from './components/common/NotFound'

function App() {
  return (
    <Routes>
      <Route path="/" element={<List />} />
      <Route path="/list" element={<List />} />
      <Route path="/write" element={<Write />} />
      <Route path="/content/:idx" element={<Content />} />
      <Route path="/update/:idx" element={<Update />} />
      <Route path="/search" element={<Search />} />
      <Route path="*" element={<NotFound />} />
    </Routes>
  )
}
export default App
