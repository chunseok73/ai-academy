// 37권 · 9 실습 4 템플릿 문자열, 펼치기(...), 구조 분해, for...of (수업 10/16)
const a = 1
const b = 2
console.log('합은 ' + (a + b) + '이다') // 옛 방법
console.log(`합은 ${a + b}이다`) // 템플릿 문자열(백틱)
console.log(`'작은 따옴표'와 "큰 따옴표", 여러 줄도
그대로`)

const arr1 = [1, 2, 3]
const arr2 = [4, 5, 6]
console.log('concat:', arr1.concat(arr2), '/ 펼치기:', [...arr1, ...arr2])
console.log('글자 펼치기:', [...'ES6'], '/ Math.max(...arr2):', Math.max(...arr2))
let man = { name: '이순신', addr: '서울' }
man = { ...man, age: 20 } // 뒤에 더하기
man = { no: 10, ...man } // 앞에 더하기
console.log('객체 펼치기:', man)
console.log('같은 키는 뒤가 이김:', { ...man, addr: '부산' })

const copy = arr1 // 같은 배열을 가리킴
const clone = [...arr1] // 새 배열
copy.push(99)
console.log('arr1:', arr1, '/ clone:', clone)

const [firstName, lastName] = '순신 이'.split(' ') // 배열 구조 분해
console.log('구조 분해:', firstName, lastName)
const [s1, s2, ...rest] = ['봄', '여름', '가을', '겨울']
console.log('s1, s2, rest:', s1, s2, rest)
const { name, age, phone = '없음' } = man // 객체 구조 분해 (React의 props에서 많이 씀)
console.log('name, age, phone:', name, age, phone)

const list = [1, '이', 3]
for (const v of list) console.log('for...of 값:', v)
for (const i in list) console.log('for...in 키:', i, typeof i)
