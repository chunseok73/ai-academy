// 41권 · 9 실습 60 빈칸 채우기: 글 고치기(PUT)와 검색 함수
// "____" 네 곳을 고치세요. 확인: node tools/60_fill_check.mjs  (fs2_boardfront 폴더에서, 서버를 켠 채로)
const BASE = 'http://127.0.0.1:8000'

export async function updateItem(idx, item) {
  const res = await fetch(`${BASE}/reboards/${idx}`, {
    method: '____', // 빈칸 1: 고치기에 쓰는 HTTP 메서드
    headers: { '____': 'application/json' }, // 빈칸 2: 본문이 JSON이라고 알리는 헤더 이름
    body: '____', // 빈칸 3: item 객체를 JSON 글자로
  })
  if (!res.ok) throw new Error(`${res.status}`)
  return res.json()
}

export async function searchBy(field, keyword) {
  const res = await fetch(`${BASE}/reboards/search?${field}=${keyword}`) // 빈칸 4: keyword를 주소에 안전하게
  if (!res.ok) throw new Error(`${res.status}`)
  return res.json()
}
