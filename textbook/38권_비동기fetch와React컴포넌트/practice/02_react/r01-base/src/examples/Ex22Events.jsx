// 38권 · 9 실습 22 컴포넌트 파일 나누기와 함수 props (수업 10/19 React-이벤트)
import StudyComp from '../components/StudyComp1.jsx' // export default를 내 이름으로 받음
import HobbyComp from '../components/HobbyComp1.jsx'

function Ex22Events() {
  const parentMsg = '부모의 메세지'
  return (
    <>
      <h2>React-이벤트(컴포넌트 파일로 분리)</h2>
      <ol>
        <StudyComp onEvent1={() => console.log('onEvent1:', parentMsg)} />
        <HobbyComp onEvent2={(result) => console.log('onEvent2:', result)} />
      </ol>
      <p>수업은 alert()로 띄웠고, 교재는 결과를 붙이려고 console.log로 바꿨습니다.</p>
    </>
  )
}

export default Ex22Events
