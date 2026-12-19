// 37권 · 9 실습 2 변수의 범위: var, let, const (수업 10/16 js02)
function f0() {
  globalVar = 1 // 선언 없이 값을 넣으면 전역 변수가 생김 ('use strict'가 없을 때)
  var localVar = 2 // 함수 안의 var는 그 함수 안에서만
}
f0()
console.log('globalVar', globalVar)
try {
  console.log(localVar)
} catch (e) {
  console.log('localVar ->', `${e.name}: ${e.message}`)
}

for (var i = 0; i < 3; i++) {}
console.log('for 밖의 var i', i) // var는 블록 { }을 무시함
for (let j = 0; j < 3; j++) {}
try {
  console.log(j)
} catch (e) {
  console.log('for 밖의 let j ->', `${e.name}: ${e.message}`)
}

console.log('선언보다 먼저 쓴 var v:', v) // 선언만 위로 끌어올려짐(호이스팅), 값은 아직 없음
var v = 10
try {
  console.log(w)
} catch (e) {
  console.log('선언보다 먼저 쓴 let w ->', `${e.name}: ${e.message}`)
}
let w = 20

const obj = { name: '홍길동', age: 20 }
obj.name = '이순신' // const여도 안의 값은 바꿀 수 있음
obj.age = 30
console.log('obj', obj)
try {
  obj = { name: '강감찬' } // 변수 자체를 다른 객체로 바꾸는 것은 안 됨
} catch (e) {
  console.log('obj = {...} ->', `${e.name}: ${e.message}`)
}

;(function () {
  'use strict' // 엄격 모드: 선언 없는 변수를 오류로
  try {
    strictVar = 1
  } catch (e) {
    console.log("'use strict' ->", `${e.name}: ${e.message}`)
  }
})()
