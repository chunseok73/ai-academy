// 37권 · 8 실습 41 Node.js(JavaScript)에서 API 부르기 (9-2에서 자세히)
const base = process.argv[2] || 'http://127.0.0.1:8000'
const body = { question: '챔버 온도는 몇 도를 넘으면 안 되나요?', history: [], user: null }

const main = async () => {
  const r = await fetch(base + '/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  })
  const data = await r.json()
  console.log(r.status, data.answer)
}
main()
