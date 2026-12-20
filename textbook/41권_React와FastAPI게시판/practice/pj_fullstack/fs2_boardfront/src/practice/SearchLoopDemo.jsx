// 41권 · 9 실습 57 수업 Search.jsx의 useEffect처럼 두 번째 인자([])를 빼면? (교재 확인용, 앱에는 연결 안 함)
// 그대로 두면 끝없이 요청하므로, 10번째에서 멈추는 장치를 달았습니다.
import { useEffect, useState } from 'react'
import { searchReboards } from '../api'

let calls = 0 // 요청 횟수 (state가 아니라서 바뀌어도 다시 그리지 않음)

function SearchLoopDemo() {
  const [searchData, setSearchData] = useState([])
  useEffect(() => {
    if (calls >= 10) return // 멈추는 장치 (수업 코드에는 없음)
    calls += 1
    console.log(`useEffect 실행 ${calls}번째 → 서버에 검색 요청`)
    searchReboards('name', '이순신').then((rows) => setSearchData(rows)) // 새 배열 → 다시 그림 → 다시 useEffect
  }) // ← 두 번째 인자가 없음: 그릴 때마다 실행
  return (
    <p>
      결과 {searchData.length}개 / 요청 {calls}번 {calls >= 10 && '(10번에서 멈춤 장치가 막음)'}
    </p>
  )
}
export default SearchLoopDemo
