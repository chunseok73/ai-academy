// 37권 · 9 실습 5 forEach와 map (수업 10/15 js01)
const arr = ['봄', '여름', '가을', '겨울']
arr.forEach((currentValue, index) => {
  console.log(`현재값: ${currentValue}, 인덱스: ${index}`)
})

let sum = 0
;[1, 2, 3, 4, 5].forEach((v) => (sum += v))
console.log('forEach 합계:', sum)

const nums = [1, 2, 3, 4, 5]
const doubled = nums.map((v) => v * 2) // 같은 길이의 새 배열
console.log('map:', doubled, '/ 원래 배열:', nums)
console.log('forEach의 결과:', nums.forEach((v) => v * 2)) // forEach는 돌려주는 값이 없음

const objArr = [
  { idx: 1, name: '홍길동' },
  { idx: 2, name: '이순신' },
  { idx: 3, name: '강감찬' },
]
const rows = objArr.map((item) => ({ no: item.idx, age: item.idx * 10, writer: item.name }))
console.log('새 객체 배열:', rows)

const items = objArr.map((item) => '<li>' + item.idx + ': ' + item.name + '</li>')
console.log('글자로 바꾸면(쉼표):', String(items))
console.log("join('')        :", items.join(''))
