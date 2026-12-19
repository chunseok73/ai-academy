// 38권 · 9 실습 12 Promise: 나중에 끝나는 일을 담는 객체 (수업 10/16 promise1)
console.log('1. 시작')
setTimeout(() => console.log('8. setTimeout(0ms) 콜백'), 0)

const pm = new Promise((resolve, reject) => { // 객체 생성
  console.log('2. Promise 안의 함수는 만들 때 바로 실행')
  const flag = true
  if (flag) resolve('작업 성공')
  else reject(new Error('작업 실패'))
})
pm.then((result) => console.log('5. then:', result)) // 객체 사용: 성공하면
console.log('3. pm =', pm)
console.log('4. 지금 줄까지가 동기 코드 (then은 아직 안 불림)')

const wait = (ms, value) => new Promise((resolve) => setTimeout(() => resolve(value), ms))
const later = wait(300, '0.3초 뒤의 값')
console.log('   later =', later)
later
  .then((v) => {
    console.log('9. then:', v, '/ later =', later)
    return v.length // then이 돌려준 값은 다음 then으로
  })
  .then((n) => console.log('10. 다음 then:', n))

const bad = new Promise((resolve, reject) => reject(new Error('작업 실패')))
bad
  .then((v) => console.log('실행 안 됨', v))
  .catch((err) => console.log('6. catch:', err.message))
  .finally(() => console.log('7. finally: 성공이든 실패든 마지막에'))
