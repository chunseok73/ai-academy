// 38권 · 9 실습 15 fetch로 POST 요청 (수업 10/16 fetch2와 "방식2 미션")
const BASE = process.argv[2] || 'http://127.0.0.1:8000'

// (1) 방식1: then()
const f1 = () => {
  return fetch(BASE + '/posts', {
    method: 'POST',
    body: JSON.stringify({ title: '리액트', userId: 1 }),
    headers: { 'Content-type': 'application/json;charset=UTF-8' },
  })
    .then((response) => {
      console.log('(1) status:', response.status)
      return response.json()
    })
    .then((jsObj) => console.log('(1) jsObj:', jsObj))
}

// (2) 방식2: async/await (미션)
const f2 = async () => {
  const response = await fetch(BASE + '/posts', {
    method: 'POST',
    body: JSON.stringify({ title: 'async/await', userId: 2, body: '두 번째 글' }),
    headers: { 'Content-type': 'application/json;charset=UTF-8' },
  })
  console.log('(2) status:', response.status, await response.json())
}

// (3) 흔한 실수 두 가지
const mistakes = async () => {
  const r1 = await fetch(BASE + '/posts', {
    method: 'POST',
    body: { title: '객체 그대로', userId: 1 }, // JSON.stringify를 빠뜨림
    headers: { 'Content-type': 'application/json' },
  })
  console.log('(3) stringify 없음 ->', r1.status, (await r1.json()).detail[0].msg)
  const r2 = await fetch(BASE + '/posts', {
    method: 'POST',
    body: JSON.stringify({ title: '헤더 없음', userId: 1 }), // Content-type을 빠뜨림
  })
  console.log('(3) 헤더 없음 ->', r2.status, (await r2.json()).detail[0].msg)
}

const main = async () => {
  await f1()
  await f2()
  await mistakes()
}
main()
