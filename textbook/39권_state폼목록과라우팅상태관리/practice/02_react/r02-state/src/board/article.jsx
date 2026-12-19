// 39권 · 9 실습 31 게시판 본문들 (수업 r07-board components/article 네 파일을 한 파일로)
import { useState } from 'react'

export function ArticleList({ rows, onSelect }) {
  return (
    <table id="boardTable">
      <thead>
        <tr><th>번호</th><th>이름</th><th>제목</th><th>날짜</th></tr>
      </thead>
      <tbody>
        {rows.map((row) => (
          <tr key={row.idx}>
            <td className="cen">{row.idx}</td>
            <td className="cen">{row.name}</td>
            <td><a href={'/content/' + row.idx} onClick={(event) => {
              event.preventDefault()
              onSelect(row.idx)
            }}>{row.subject}</a></td>
            <td className="cen">{row.regdate}</td>
          </tr>
        ))}
      </tbody>
    </table>
  )
}

export function ArticleWrite({ onWrite }) { // 비제어: 보낼 때 입력칸에서 값을 읽음
  return (
    <form onSubmit={(event) => {
      event.preventDefault()
      const f = event.target
      onWrite(f.writer.value, f.title.value, f.content.value)
    }}>
      <table id="boardTable">
        <tbody>
          <tr><th>이름</th><td><input type="text" name="writer" /></td></tr>
          <tr><th>제목</th><td><input type="text" name="title" /></td></tr>
          <tr><th>내용</th><td><textarea name="content" rows="3" /></td></tr>
        </tbody>
      </table>
      <input type="submit" value="전송" />
    </form>
  )
}

export function ArticleContent({ row }) {
  return (
    <table id="boardTable">
      <tbody>
        <tr><th>번호</th><td>{row.idx}</td></tr>
        <tr><th>이름</th><td>{row.name}</td></tr>
        <tr><th>제목</th><td>{row.subject}</td></tr>
        <tr><th>내용</th><td style={{ whiteSpace: 'pre-wrap' }}>{row.content}</td></tr>
        <tr><th>날짜</th><td>{row.regdate}</td></tr>
      </tbody>
    </table>
  )
}

export function ArticleUpdate({ row, onUpdate }) { // 제어: 처음 값은 고를 글, 입력하면 state가 바뀜
  const [name, setName] = useState(row.name)
  const [subject, setSubject] = useState(row.subject)
  const [content, setContent] = useState(row.content)
  return (
    <form onSubmit={(event) => {
      event.preventDefault()
      onUpdate(name, subject, content)
    }}>
      <table id="boardTable">
        <tbody>
          <tr><th>이름</th><td><input name="writer" value={name} onChange={(e) => setName(e.target.value)} /></td></tr>
          <tr><th>제목</th><td><input name="title" value={subject} onChange={(e) => setSubject(e.target.value)} /></td></tr>
          <tr><th>내용</th><td><textarea name="content" rows="3" value={content} onChange={(e) => setContent(e.target.value)} /></td></tr>
        </tbody>
      </table>
      <input type="submit" value="수정 완료" />
    </form>
  )
}
