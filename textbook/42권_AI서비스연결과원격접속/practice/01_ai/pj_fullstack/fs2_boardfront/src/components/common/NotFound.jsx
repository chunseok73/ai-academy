// 42권 · 41권과 같음 · 없는 주소 (수업 NotFound.jsx)
import { Link } from 'react-router'

function NotFound() {
  return (
    <>
      <h2>Not Found</h2>
      <p>페이지를 찾을 수 없어요 (잘못된 주소인 것 같아요)</p>
      <Link to="/list">목록</Link>
    </>
  )
}
export default NotFound
