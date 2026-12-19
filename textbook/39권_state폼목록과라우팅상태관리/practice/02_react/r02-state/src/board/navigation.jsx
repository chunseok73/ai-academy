// 39권 · 9 실습 31 게시판 메뉴들 (수업 r07-board components/navigation 네 파일을 한 파일로)
// 링크를 누르면 부모(BoardApp)가 준 함수를 불러 mode를 바꾸게 한다
const go = (fn) => (event) => {
  event.preventDefault()
  fn()
}

export function NavList({ onChangeMode }) {
  return <nav><a href="/" onClick={go(() => onChangeMode('write'))}>글쓰기</a></nav>
}

export function NavWrite({ onChangeMode }) {
  return <nav><a href="/" onClick={go(() => onChangeMode('list'))}>목록</a></nav>
}

export function NavContent({ onChangeMode, onDelete }) {
  return (
    <nav>
      <a href="/" onClick={go(() => onChangeMode('list'))}>목록</a>
      <a href="/" onClick={go(() => onChangeMode('update'))}>수정</a>
      <a href="/" onClick={go(() => {
        if (window.confirm('삭제할까요?')) onDelete()
      })}>삭제</a>
    </nav>
  )
}

export function NavUpdate({ onChangeMode }) {
  return (
    <nav>
      <a href="/" onClick={go(() => onChangeMode('content'))}>뒤로</a>
      <a href="/" onClick={go(() => onChangeMode('list'))}>목록</a>
    </nav>
  )
}
