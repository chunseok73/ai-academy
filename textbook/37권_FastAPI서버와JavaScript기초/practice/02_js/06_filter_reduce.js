// 37권 · 9 실습 6 filter와 reduce (수업 10/15 js01)
const arr = [1, 2, 3, 4, 5]
console.log('홀수만:', arr.filter((v) => v % 2 === 1))
const objArr = [
  { idx: 1, name: '홍길동' },
  { idx: 2, name: '이순신' },
  { idx: 3, name: '강감찬' },
]
console.log('idx가 홀수인 사람:', objArr.filter((item) => item.idx % 2 === 1))

console.log('1. 초기값 없음, 돌려주는 값 없음')
arr.reduce((pValue, cValue, index) => {
  console.log('  ', pValue, cValue, index)
})
console.log('2. 초기값 0, 돌려주는 값 없음')
arr.reduce((pValue, cValue, index) => {
  console.log('  ', pValue, cValue, index)
}, 0)
console.log('3. 합계 (돌려준 값이 다음 pValue)')
const total = arr.reduce((pValue, cValue) => {
  console.log('  ', pValue, '+', cValue)
  return pValue + cValue
}, 0)
console.log('   result', total)

const dup = [0, 1, 2, 3, 3, 3, 4, 5, 5, 6, 6]
const unique = dup.reduce((pValue, cValue) => {
  if (pValue.indexOf(cValue) === -1) pValue.push(cValue)
  return pValue
}, [])
console.log('4. 중복 제거:', unique)
console.log('   빈 배열에 초기값 없이:')
try {
  ;[].reduce((p, c) => p + c)
} catch (e) {
  console.log('  ', `${e.name}: ${e.message}`)
}
