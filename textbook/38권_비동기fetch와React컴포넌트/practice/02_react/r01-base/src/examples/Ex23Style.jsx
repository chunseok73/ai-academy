// 38권 · 9 실습 23 스타일과 이미지 (수업 10/19 React-스타일/스테이틱)
import react from '../assets/react.svg' // 빌드할 때 파일 주소로 바뀜
import maria from '../assets/maria.png'

function Ex23Style() {
  const localStyle = { color: 'white', backgroundColor: 'green' }
  const imgStyle = { maxHeight: '30px' }
  return (
    <>
      <h2>React-스타일/스테이틱</h2>
      <ol>
        <li className="hobby">취미</li>
        <ul>
          <li id="hobbySub">수영</li>
          <li className="warnings">헬쓰</li>
          <li style={{ color: 'white', backgroundColor: 'blue' }}>여행</li>
          <li style={localStyle}>주짓수</li>
        </ul>
        <li style={{ color: 'red' }}>학습</li>
        <ul>
          <li><img src={react} style={{ maxHeight: '20px' }} alt="React" /> React</li>
          <li><img src={maria} style={imgStyle} alt="MariaDB" /> MariaDB</li>
          <li><img src={import.meta.env.BASE_URL + 'favicon.svg'} style={imgStyle} alt="public 폴더" /> public 폴더의 파일</li>
        </ul>
      </ol>
    </>
  )
}

export default Ex23Style
