// 42권 · 41권과 같음 · 9 실습 58 수정: 원래 값을 받아 입력칸에 채우고(제어 컴포넌트) PUT (수업 Update.jsx)
import { useEffect, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router'
import { getReboard, updateReboard } from '../../api'

function Update() {
  const navigate = useNavigate()
  const { idx } = useParams()
  const [name, setName] = useState('')
  const [subject, setSubject] = useState('')
  const [content, setContent] = useState('')
  const [error, setError] = useState('')

  useEffect(() => {
    getReboard(idx)
      .then((row) => {
        setName(row.name)
        setSubject(row.subject)
        setContent(row.content)
      })
      .catch((err) => setError(err.message))
  }, [idx])

  const handleSubmit = (e) => {
    e.preventDefault()
    updateReboard(idx, { name, subject, content }) // state에 든 값을 그대로 보냄
      .then((saved) => {
        console.log('고친 글:', saved.idx, saved.subject)
        navigate(`/content/${idx}`)
      })
      .catch((err) => setError(err.message))
  }

  return (
    <>
      <header>
        <h2>게시판-수정</h2>
      </header>
      <nav>
        <Link to="/list">목록</Link>
        <Link to={`/content/${idx}`}>취소</Link>
      </nav>
      <article>
        <form onSubmit={handleSubmit}>
          <table id="boardTable">
            <tbody>
              <tr><th>이름</th><td><input name="writer" value={name} onChange={(e) => setName(e.target.value)} /></td></tr>
              <tr><th>제목</th><td><input name="title" value={subject} onChange={(e) => setSubject(e.target.value)} /></td></tr>
              <tr><th>내용</th><td><textarea name="content" rows="3" value={content} onChange={(e) => setContent(e.target.value)} /></td></tr>
            </tbody>
          </table>
          <input type="submit" value="수정" />
        </form>
        {error && <p className="err">수정하지 못했어요: {error}</p>}
      </article>
    </>
  )
}
export default Update
