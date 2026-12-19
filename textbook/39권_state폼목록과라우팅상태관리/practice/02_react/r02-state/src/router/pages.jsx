// 39권 · 9 실습 32 라우터로 보여 줄 화면들 (수업 10/20 r02-router components)
import { Link, Outlet, useLocation, useParams, useSearchParams } from 'react-router'

export function Home() {
  return (
    <>
      <h2>ReactRouter Home</h2>
      <p>React Router의 홈바디</p>
    </>
  )
}

export function CommonLayout() { // 공통 틀: 머리말과 꼬리말 사이의 Outlet 자리에 자식 경로 화면이 들어감
  return (
    <>
      <header style={{ background: 'lightgray', padding: '10px' }}>CommonLayout header 내용</header>
      <article><Outlet /></article>
      <footer style={{ background: 'lightgray', padding: '10px' }}>CommonLayout footer 내용</footer>
    </>
  )
}

export function RouterIndex() {
  return (
    <>
      <h2>Outlet 인덱스</h2>
      <ul>
        <li>Outlet 컴포넌트</li>
        <li>Route 설정시 index로 지정</li>
      </ul>
    </>
  )
}

export function RouterHook() {
  const location = useLocation()
  const [searchParams, setSearchParams] = useSearchParams()
  const mode = searchParams.get('mode') // ?mode=list 의 list (없으면 null)
  const changeMode = () => {
    setSearchParams({ mode: mode === 'list' ? 'view' : 'list' })
  }
  return (
    <>
      <h2>Outlet 라우터훅</h2>
      <ul>
        <li>URL: {location.pathname}</li>
        <li>쿼리스트링: {location.search}</li>
        <li>mode: {String(mode)}</li>
      </ul>
      <button type="button" onClick={changeMode}>mode변경</button>
    </>
  )
}

const people = { hong: '홍길동', lee: '이순신', gang: '강감찬' }

export function Person() { // 경로의 :id 자리 값을 useParams로 꺼냄
  const { id } = useParams()
  return (
    <>
      <h2>사람: {id}</h2>
      <p>{people[id] ?? '그런 사람이 없습니다'}</p>
      <Link to="/">Home</Link>
    </>
  )
}

export function NotFound() {
  return (
    <>
      <h2>Not Found (404)</h2>
      <p>없는 페이지 경로 입니다</p>
      <Link to="/">Home</Link>
    </>
  )
}
