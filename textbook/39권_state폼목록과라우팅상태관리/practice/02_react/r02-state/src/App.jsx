// 39권 · 예제 목록 (주소에 ?ex= 가 없을 때 보이는 첫 화면)
const list = [
  [26, 'state 기초'], [27, 'state로 화면 바꾸기'], [28, '폼 제출'], [29, '제어 컴포넌트'],
  [30, '목록 state 바꾸기'], [31, '게시판(목록·쓰기·보기·수정·삭제)'],
  [32, 'react-router'], [33, 'useEffect와 생명주기'], [34, 'useEffect로 JSON 받기'],
  [35, 'useRef'], [36, 'useCallback과 memo'], [37, 'zustand'], [38, 'Redux Toolkit'],
]

function App() {
  return (
    <>
      <h2>39권 React 예제</h2>
      <ul>
        {list.map(([n, title]) => (
          <li key={n}><a href={`?ex=${n}`}>9 실습 {n} {title}</a></li>
        ))}
      </ul>
    </>
  )
}

export default App
