// 42권 · 41권과 같음 · 9 실습 54 목록: 화면이 처음 그려진 뒤 서버에서 글을 받아 옴 (수업 List.jsx)
// 9 실습 57: 검색 폼 (수업 List.jsx 아래쪽)
import { useEffect, useState } from 'react'
import { Link, useNavigate } from 'react-router'
import { listReboards } from '../../api'
import BoardTable from './BoardTable'

function List() {
  const [boardData, setBoardData] = useState([])
  const [status, setStatus] = useState('loading') // loading → ok 또는 error
  const [error, setError] = useState('')

  useEffect(() => {
    listReboards()
      .then((rows) => {
        console.log('List 받은 글 수:', rows.length)
        setBoardData(rows)
        setStatus('ok')
      })
      .catch((err) => {
        console.log('List 오류:', err.message)
        setError(err.message)
        setStatus('error')
      })
  }, []) // [] : 처음 한 번만 (9 실습 32)

  // 검색: 고른 칸과 검색어를 주소(/search?subject=...)로 넘김
  const navigate = useNavigate()
  const [field, setField] = useState('subject')
  const [keyword, setKeyword] = useState('')
  const handleSearch = (e) => {
    e.preventDefault()
    if (keyword.trim() === '') return
    navigate(`/search?${field}=${encodeURIComponent(keyword)}`)
  }

  return (
    <>
      <header>
        <h2>게시판-목록</h2>
      </header>
      <nav>
        <Link to="/write">글쓰기</Link>
      </nav>
      <article>
        <form className="search" onSubmit={handleSearch}>
          <select name="field" value={field} onChange={(e) => setField(e.target.value)}>
            <option value="subject">제목</option>
            <option value="name">이름</option>
            <option value="content">내용</option>
          </select>
          <input name="keyword" placeholder="검색어 입력" value={keyword}
            onChange={(e) => setKeyword(e.target.value)} />
          <button type="submit">검색</button>
        </form>
        {status === 'loading' && <p className="info">불러오는 중...</p>}
        {status === 'error' && <p className="err">서버에 연결하지 못했어요 ({error})</p>}
        {status === 'ok' && <BoardTable rows={boardData} />}
      </article>
    </>
  )
}
export default List
