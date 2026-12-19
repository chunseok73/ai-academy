// 39권 · 9 실습 34 useEffect로 JSON 받아 오기 (수업 10/20 r03_life LocalFetcher.jsx, json 폴더)
import { useEffect, useState } from 'react'

const BASE = import.meta.env.BASE_URL // public 폴더 파일의 주소 앞부분 (보통 '/')

function LocalList(props) { // 자식 1: 목록
  const [datas, setDatas] = useState([])
  useEffect(() => {
    const fetchData = async () => {
      try {
        const resObj = await fetch(BASE + 'json/datas.json')
        console.log('(1) status', resObj.status)
        const jsObjArr = await resObj.json()
        console.log('(2) 받은 사람 수', jsObjArr.length)
        setDatas(jsObjArr)
      } catch (err) {
        console.error('에러발생: ', err)
      }
    }
    fetchData()
  }, []) // 빈 배열: 처음 한 번만

  return (
    <nav>
      <ul>
        {datas.map((jsObj) => (
          <li key={jsObj.id}>
            <a href={jsObj.id} data-id={jsObj.num} onClick={(event) => {
              event.preventDefault()
              props.onLinkClick(event.target.dataset.id) // data-id 속성 값 (글자)
            }}>{jsObj.id}</a>
          </li>
        ))}
      </ul>
    </nav>
  )
}

function LocalContent({ onData }) { // 자식 2: 한 사람 보기
  if (!onData.num) return <p>위에서 아이디를 고르세요.</p>
  return (
    <>
      <h3>{onData.name}</h3>
      <ul>
        <li>num: {onData.num}</li>
        <li>id: {onData.id}</li>
        <li>phone: {onData.phone}</li>
        <li>desc: {onData.desc}</li>
      </ul>
    </>
  )
}

function Ex34LocalFetcher() { // 부모
  const [data, setData] = useState({})
  return (
    <>
      <h2>로컬 데이터 가져오기</h2>
      <LocalList onLinkClick={(num) => {
        fetch(`${BASE}json/data${num}.json`)
          .then((resObj) => resObj.json())
          .then((jsObj) => {
            console.log('(3) 고른 사람', jsObj.name)
            setData(jsObj)
          })
      }} />
      <LocalContent onData={data} />
    </>
  )
}

export default Ex34LocalFetcher
