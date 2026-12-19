// 38권 · 9 실습 18 JSX: HTML처럼 생긴 JavaScript (수업 10/19 r01-base 첫 App)
function Ex18Jsx() {
  // JavaScript 부분의 주석
  const name = 'React'
  const today = new Date(2026, 9, 19) // 월은 0부터: 9 = 10월
  const items = ['Python', 'Maria', 'Django', name]
  return (
    <>
      {/* JSX 부분의 주석: 중괄호 안에 */}
      <h2>React-기본 ({today.getMonth() + 1}월 {today.getDate()}일)</h2>
      <ol>
        <li>학습 {items.length}개</li>
        <ul>
          <li>{items[0]}</li>
          <li>{items[1]}</li>
          <li>{items[2]}</li>
          <li>{items[3].toUpperCase()}</li>
        </ul>
        <li>취미</li>
        <ul>
          <li>수영</li>
          <li>헬쓰</li>
        </ul>
      </ol>
      <form>
        <select name="gubun">
          <option value="study">학습</option>
          <option value="hobby">취미</option>
        </select>
        <input type="text" name="title" />
        <input type="submit" value="추가" />
      </form>
      <p className="hobby">{name.length > 3 ? '긴 이름' : '짧은 이름'} / {null} {undefined} {false} {0}</p>
    </>
  )
}

export default Ex18Jsx
