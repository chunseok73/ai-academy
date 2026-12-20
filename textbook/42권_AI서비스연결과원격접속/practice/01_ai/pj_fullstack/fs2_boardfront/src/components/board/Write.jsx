// 42권 · 41권과 같음 · 9 실습 56 글쓰기: 폼 값을 JSON으로 POST (수업 Write.jsx)
import { useState } from 'react'
import { Link, useNavigate } from 'react-router'
import { createReboard } from '../../api'

function Write() {
  const navigate = useNavigate()
  const [error, setError] = useState('')

  const handleSubmit = (e) => {
    e.preventDefault()
    const item = {
      name: e.target.writer.value, // 수업처럼 name="writer"인 입력칸의 값
      subject: e.target.title.value,
      content: e.target.content.value,
    }
    // 서버(수업 schemas.py)는 빈 글자도 받아 주므로, 빈칸은 화면에서 먼저 막음
    if (Object.values(item).some((v) => v.trim() === '')) {
      setError('이름, 제목, 내용을 모두 쓰세요')
      return
    }
    createReboard(item)
      .then((saved) => {
        console.log('저장된 글:', saved.idx, saved.subject)
        navigate('/list') // 저장이 끝난 뒤에 이동
      })
      .catch((err) => setError(err.message)) // 422 등: 화면에 그대로 남아서 고칠 수 있음
  }

  return (
    <>
      <header>
        <h2>게시판-작성</h2>
      </header>
      <nav>
        <Link to="/list">목록</Link>
      </nav>
      <article>
        <form onSubmit={handleSubmit}>
          <table id="boardTable">
            <tbody>
              <tr><th>이름</th><td><input type="text" name="writer" /></td></tr>
              <tr><th>제목</th><td><input type="text" name="title" /></td></tr>
              <tr><th>내용</th><td><textarea name="content" rows="3" /></td></tr>
            </tbody>
          </table>
          <input type="submit" value="전송" />
        </form>
        {error && <p className="err">저장하지 못했어요: {error}</p>}
      </article>
    </>
  )
}
export default Write
