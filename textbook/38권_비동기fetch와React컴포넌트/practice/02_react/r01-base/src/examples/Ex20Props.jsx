// 38권 · 9 실습 20 props: 부모가 자식에게 값을 넘김 (수업 10/19 React-프롭스1)
function StudyComp(props) {
  const rows = []
  for (let i = 0; i < props.data1.length; i++) { // 수업의 for 문 방식
    rows.push(<li key={i}>{props.data1[i]}</li>)
  }
  return (
    <>
      <li>{props.title}</li>
      <ul>{rows}</ul>
    </>
  )
}

function HobbyComp(props) {
  return (
    <>
      <li>{props.title}</li>
      <ul>
        {props.data2.map((item) => <li key={item}>{item}</li>)} {/* map 방식 (더 흔함) */}
      </ul>
    </>
  )
}

function Ex20Props() {
  const sDatas = ['Python', 'Maria', 'Django', 'React']
  const hDatas = ['수영', '헬쓰', '여행', '주짓수']
  return (
    <>
      <h2>React-프롭스1</h2>
      <ol>
        <StudyComp title="학습" data1={sDatas} />
        <HobbyComp title="취미" data2={hDatas} />
        <HobbyComp title="주말" data2={['등산', '독서']} />
      </ol>
    </>
  )
}

export default Ex20Props
