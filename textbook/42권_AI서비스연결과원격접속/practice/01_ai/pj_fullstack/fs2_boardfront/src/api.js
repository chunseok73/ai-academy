// 42권 · 9 실습 65 (41권 9 실습 53 + 맨 아래 AI 두 줄) 백엔드(fs1_boardback)를 부르는 함수를 한곳에 모음
// 수업 코드는 컴포넌트마다 fetch('http://localhost:8080/...')를 직접 썼습니다. 하는 일은 같습니다.
// 서버 주소: 수업은 --host 0.0.0.0 --port 8080, 교재는 127.0.0.1:8000 (바꿀 곳은 여기 한 줄)
export const DEFAULT_BASE = 'http://127.0.0.1:8000'
export const apiBase = () => globalThis.STUDY_API_BASE ?? DEFAULT_BASE

// FastAPI의 오류 본문 {"detail": ...}을 사람이 읽을 글자로
function detailText(detail) {
  if (Array.isArray(detail)) return detail.map((d) => `${d.loc.at(-1)}: ${d.msg}`).join(', ') // 422
  return typeof detail === 'string' ? detail : JSON.stringify(detail)
}

async function request(path, options = {}) {
  const res = await fetch(apiBase() + path, options) // 서버가 꺼져 있으면 여기서 TypeError
  const data = await res.json()
  if (!res.ok) throw new Error(`${res.status} ${detailText(data.detail)}`) // 4xx, 5xx도 fetch는 성공이라 직접 확인
  return data
}

// 본문을 JSON으로 보낼 때의 옵션 (수업 Write.jsx, Update.jsx와 같은 모양)
const sendJson = (method, obj) => ({
  method,
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(obj),
})

export const listReboards = () => request('/reboards') // R1
export const getReboard = (idx) => request(`/reboards/${idx}`) // R2
export const searchReboards = (field, keyword) => // R3~R5: field는 name, subject, content
  request(`/reboards/search?${field}=${encodeURIComponent(keyword)}`)
export const createReboard = (item) => request('/reboards', sendJson('POST', item)) // C
export const updateReboard = (idx, item) => request(`/reboards/${idx}`, sendJson('PUT', item)) // U
export const deleteReboard = (idx) => request(`/reboards/${idx}`, { method: 'DELETE' }) // D

// 42권 · AI 기능 (요청 본문 없이 번호만 보냄: 무엇을 어떻게 물을지는 서버가 정함)
export const summarizeReboard = (idx) => request(`/ai/summary/${idx}`, { method: 'POST' })
export const getHealth = () => request('/health')
