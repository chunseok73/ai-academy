// 42권 · 41권과 같음 · 목록 표 (수업은 List.jsx와 Search.jsx에 같은 코드가 두 번 있어서 한 컴포넌트로 뺌)
import { Link } from 'react-router'

function BoardTable({ rows, empty = '글이 없어요' }) {
  const listTag = rows.map((row) => (
    <tr key={row.idx}>
      <td className="cen">{row.idx}</td>
      <td className="cen">{row.name}</td>
      <td><Link to={`/content/${row.idx}`}>{row.subject.substring(0, 20)}</Link></td>
      <td className="cen">{row.regdate.substring(0, 10)}</td>
    </tr>
  ))
  return (
    <table id="boardTable">
      <thead>
        <tr>
          <th>번호</th>
          <th>이름</th>
          <th>제목</th>
          <th>날짜</th>
        </tr>
      </thead>
      <tbody>
        {listTag.length > 0 ? listTag : (
          <tr>
            <td colSpan="4" className="cen">{empty}</td>
          </tr>
        )}
      </tbody>
    </table>
  )
}
export default BoardTable
