// 39권 · 9 실습 30 목록 state 바꾸기: 새 배열·새 객체를 만들어 넘긴다 (수업 10/19 React-아이템추가)
import { useState } from 'react'

const ContentComp = (props) => {
  return (
    <ol>
      <li>학습</li>
      <ul>
        {props.data.study.map((item, i) => <li key={i}>{item}</li>)}
      </ul>
      <li>취미</li>
      <ul>
        {props.data.hobby.map((item) => <li key={item}>{item}</li>)}
      </ul>
    </ol>
  )
}

function Ex30Items() {
  const [items, setItems] = useState({
    study: ['Python', 'Maria', 'Django', 'React'],
    hobby: ['수영', '헬쓰', '여행', '주짓수'],
  })
  console.log('그리기: study', items.study.length, '개, hobby', items.hobby.length, '개')

  const addStudy = () => { // 이렇게 하면 안 됨!
    items.study.push('AWS') // 원래 배열을 고침
    setItems(items) // 같은 객체 -> React는 "안 바뀌었다"고 보고 다시 그리지 않음
    console.log('addStudy 뒤 study 배열:', items.study.length, '개')
  }
  const addHobby = () => { // 이렇게 해야 함!
    const newHobby = [...items.hobby, '게임'] // 새 배열
    const newItems = { ...items, hobby: newHobby } // 새 객체
    setItems(newItems)
  }
  const removeSwim = () => {
    setItems({ ...items, hobby: items.hobby.filter((h) => h !== '수영') }) // 지우기는 filter
  }
  const renameReact = () => {
    setItems({ ...items, study: items.study.map((s) => (s === 'React' ? 'React 19' : s)) }) // 고치기는 map
  }
  return (
    <>
      <h2>React-아이템추가</h2>
      <ContentComp data={items} />
      <button type="button" onClick={addStudy}>학습아이템 추가</button>
      <button type="button" onClick={addHobby}>취미아이템 추가</button>
      <button type="button" onClick={removeSwim}>수영 지우기</button>
      <button type="button" onClick={renameReact}>React 이름 바꾸기</button>
    </>
  )
}

export default Ex30Items
