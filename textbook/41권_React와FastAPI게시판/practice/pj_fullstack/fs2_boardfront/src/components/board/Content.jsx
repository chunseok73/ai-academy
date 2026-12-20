// 41권 · 9 실습 55 상세: 주소의 번호(:idx)로 글 하나 받기 (수업 Content.jsx)
// 9 실습 59: 삭제 버튼
import { useEffect, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router'
import { deleteReboard, getReboard } from '../../api'

function Content() {
  const navigate = useNavigate()
  const { idx } = useParams() // /content/3 이면 "3" (글자)
  const [selectRow, setSelectRow] = useState(null)
  const [error, setError] = useState('')

  useEffect(() => {
    getReboard(idx)
      .then((row) => setSelectRow(row))
      .catch((err) => setError(err.message))
  }, [idx]) // 번호가 바뀌면 다시 받기

  const handleDelete = () => {
    if (!window.confirm(`${idx}번 글을 삭제할까요?`)) return
    deleteReboard(idx)
      .then((res) => {
        console.log('삭제 결과:', res)
        navigate('/list')
      })
      .catch((err) => alert('삭제 실패: ' + err.message))
  }

  if (error) return (
    <>
      <h2>게시판-상세</h2>
      <p className="err">글을 볼 수 없어요 ({error})</p>
      <Link to="/list">목록</Link>
    </>
  )
  if (!selectRow) return <p className="info">불러오는 중...</p>

  return (
    <>
      <header>
        <h2>게시판-상세</h2>
      </header>
      <nav>
        <Link to="/list">목록</Link>
        <Link to={`/update/${idx}`}>수정</Link>
        <button type="button" onClick={handleDelete}>삭제</button>
      </nav>
      <article>
        <table id="boardTable">
          <colgroup>
            <col width="20%" />
            <col width="*" />
          </colgroup>
          <tbody>
            <tr><th>번호</th><td>{selectRow.idx}</td></tr>
            <tr><th>이름</th><td>{selectRow.name}</td></tr>
            <tr><th>제목</th><td>{selectRow.subject}</td></tr>
            <tr><th>내용</th><td style={{ whiteSpace: 'pre-wrap' }}>{selectRow.content}</td></tr>
            <tr><th>날짜</th><td>{selectRow.regdate.replace('T', ' ')}</td></tr>
          </tbody>
        </table>
      </article>
    </>
  )
}
export default Content
