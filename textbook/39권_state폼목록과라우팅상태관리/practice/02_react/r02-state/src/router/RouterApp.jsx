// 39권 · 9 실습 32 react-router: 주소(경로)에 따라 다른 컴포넌트 보여 주기 (수업 10/20 r02-router App.jsx)
import { Link, NavLink, Route, Routes } from 'react-router'
import { CommonLayout, Home, NotFound, Person, RouterHook, RouterIndex } from './pages.jsx'

function TopNavi() {
  return (
    <nav>
      <NavLink to="/" end>Home</NavLink>
      <NavLink to="/intro" end>인트로</NavLink>
      <NavLink to="/intro/router">Router Hook</NavLink>
      <NavLink to="/person/lee">이순신</NavLink>
      <Link to="/aaa">잘못된 URL</Link>
    </nav>
  )
}

function RouterApp() {
  return (
    <>
      <TopNavi />
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/intro" element={<CommonLayout />}>
          <Route index element={<RouterIndex />} />
          <Route path="router" element={<RouterHook />} />
        </Route>
        <Route path="/person/:id" element={<Person />} />
        <Route path="*" element={<NotFound />} />
      </Routes>
    </>
  )
}

export default RouterApp
