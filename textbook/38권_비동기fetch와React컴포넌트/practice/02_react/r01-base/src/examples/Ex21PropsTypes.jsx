// 38권 · 9 실습 21 props 값의 모양, 구조 분해, 기본값, children (수업 10/19 React-프롭스2)
function ChildComp(props) {
  return <p>{props.p1}, {props.p2}, {props.p3}, {props.p4} / p3 + 1 = {props.p3 + 1}</p>
}

function ChildComp2({ p1, p3 }) { // (선택적) 구조 분해: 쓸 것만 꺼냄
  return <p>{p1}, {p3}</p>
}

function Greeting({ name = '방문자', count = 0 }) { // 기본값: 부모가 안 넘기면
  return <p>{name}님, 새 글 {count}개</p>
}

function Box({ title, children }) { // children: 여는 태그와 닫는 태그 사이의 내용
  return (
    <div style={{ border: '1px solid gray', padding: '4px 8px', margin: '4px 0' }}>
      <b>{title}</b>
      {children}
    </div>
  )
}

function Ex21PropsTypes() {
  const version = 3
  return (
    <>
      <h2>React-프롭스2 (props 값의 모양)</h2>
      <ChildComp p1={'Python'} p2={'Maria' + (10 + 2)} p3={version} p4={`CSS${version}`} />
      <ChildComp p1="Python" p2="Maria12" p3="3" p4="CSS3" />
      <ChildComp2 p1={'Python'} p2={'Maria'} p3={version} />
      <Greeting name="홍길동" count={5} />
      <Greeting />
      <Box title="공지">
        <p>children으로 들어온 문단입니다.</p>
      </Box>
    </>
  )
}

export default Ex21PropsTypes
