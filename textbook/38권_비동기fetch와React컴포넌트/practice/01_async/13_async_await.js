// 38권 · 9 실습 13 async와 await (수업 10/16 promise2: 3초 -> 1초로 줄임)
const wait = (ms, value) => new Promise((resolve) => setTimeout(() => resolve(value), ms))
const fail = (ms) => new Promise((_, reject) => setTimeout(() => reject(new Error('서버 응답 없음')), ms))
let t0 = Date.now()
const ms = () => `약 ${Math.round((Date.now() - t0) / 100) * 100}ms` // 0.1초 단위로 반올림

// (1) 방식1: then()
const f1 = () => {
  return wait(1000, '1초 후에 작업 성공').then((result) => console.log('(1) then:', result, ms()))
}
// (2) 방식2: async/await (추천)
const f2 = async () => {
  const result = await wait(1000, '1초 후에 작업 성공') // 끝날 때까지 이 함수 안에서만 기다림
  console.log('(2) await:', result, ms())
}

const main = async () => {
  await f1()
  t0 = Date.now()
  await f2()

  t0 = Date.now()
  try {
    await fail(300)
    console.log('실행 안 됨')
  } catch (err) {
    console.log('(3) try/catch:', err.message, ms())
  }

  t0 = Date.now()
  const a = await wait(500, 'A')
  const b = await wait(500, 'B')
  console.log('(4) 차례로 기다림:', a, b, ms())

  t0 = Date.now()
  const [c, d] = await Promise.all([wait(500, 'C'), wait(500, 'D')])
  console.log('(5) 동시에 기다림:', c, d, ms())

  const answer = async () => 42
  console.log('(6) async 함수가 돌려주는 것:', answer(), '/ await하면:', await answer())
}
main()
console.log('main()을 부른 다음 줄이 먼저 찍힘')
