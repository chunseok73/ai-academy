// 37권 · 9 실습 3 함수를 만드는 세 가지 방법과 매개변수 (수업 10/16)
console.log('선언 전에 부르기:', add1(1, 2)) // 함수 선언문은 끌어올려져서 먼저 불러도 됨

function add1(a, b) { // (1) 함수 선언문
  return a + b
}
const add2 = function (a, b) { // (2) 함수 표현식: 함수를 변수에 넣음
  return a + b
}
const add3 = (a, b) => a + b // (3) 화살표 함수: 한 줄이면 { }와 return을 생략
console.log('add1, add2, add3:', add1(1, 2), add2(1, 2), add3(1, 2))

const hello = (param) => '<strong>' + param + '</strong>'
console.log('hello:', hello('취업'))

const area = (width = 2, height = 3) => width * height // 기본값 매개변수
console.log('area():', area(), '/ area(4, 5):', area(4, 5), '/ area(4):', area(4))

const sum = (...params) => { // 나머지 매개변수: 받은 값을 모두 배열로
  let total = 0
  for (const v of params) total += v
  return total
}
console.log('sum(1,2,3):', sum(1, 2, 3), '/ sum(1,2,3,4,5,6):', sum(1, 2, 3, 4, 5, 6))
console.log('add1(1):', add1(1), '/ add1(1, 2, 3):', add1(1, 2, 3)) // 개수가 달라도 오류가 아님

const twice = (f, x) => f(f(x)) // 함수를 값처럼 넘기기 (콜백)
console.log('twice:', twice((n) => n * 10, 3))

;(() => { // 만들자마자 한 번 부르기 (IIFE)
  console.log('IIFE: 정의와 호출을 한 번에')
})()
try {
  console.log(add4(1, 2))
} catch (e) {
  console.log('선언 전에 부른 const add4 ->', `${e.name}: ${e.message}`)
}
const add4 = (a, b) => a + b
