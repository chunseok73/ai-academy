// 41권 · 9 실습 60 해답
const BASE = 'http://127.0.0.1:8000'

export async function updateItem(idx, item) {
  const res = await fetch(`${BASE}/reboards/${idx}`, {
    method: 'PUT', // 빈칸 1
    headers: { 'Content-Type': 'application/json' }, // 빈칸 2
    body: JSON.stringify(item), // 빈칸 3
  })
  if (!res.ok) throw new Error(`${res.status}`)
  return res.json()
}

export async function searchBy(field, keyword) {
  const res = await fetch(`${BASE}/reboards/search?${field}=${encodeURIComponent(keyword)}`) // 빈칸 4
  if (!res.ok) throw new Error(`${res.status}`)
  return res.json()
}
