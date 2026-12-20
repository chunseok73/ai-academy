// 42권 · 9 실습 65 상세 + AI 요약 버튼 (41권 Content.jsx에 ★ 표시한 곳을 더함)
import { useEffect, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router'
import { deleteReboard, getReboard, summarizeReboard } from '../../api'

function Content() {
  const navigate = useNavigate()
  const { idx } = useParams() // /content/3 이면 "3" (글자)
  const [selectRow, setSelectRow] = useState(null)
  const [error, setError] = useState('')
  const [ai, setAi] = useState({ state: 'idle' }) // ★ idle, loading, ok, error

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

  // ★ AI 요약: 누를 때만 부름 (느리고 비싼 일이라 화면을 열 때마다 부르지 않음)
  const handleSummary = () => {
    setAi({ state: 'loading' })
    summarizeReboard(idx)
      .then((r) => setAi({ state: 'ok', text: r.summary, meta: `${r.model}, ${r.cached ? '저장된 요약' : r.elapsed_ms + 'ms'}` }))
      .catch((err) => setAi({ state: 'error', text: err.message }))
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
        <button type="button" onClick={handleSummary} disabled={ai.state === 'loading'}>AI 요약</button>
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
        {ai.state === 'loading' && <p className="info">AI가 요약하는 중... (CPU에서는 수십 초 걸릴 수 있어요)</p>}
        {ai.state === 'ok' && <p className="ai">AI 요약: {ai.text} <span className="info">({ai.meta})</span></p>}
        {ai.state === 'error' && <p className="err">요약하지 못했어요 ({ai.text}). 글 보기, 수정, 삭제는 그대로 됩니다.</p>}
      </article>
    </>
  )
}
export default Content
