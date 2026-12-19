// 37권 · 9 실습 8 sort: 정렬의 함정 두 가지 (수업 10/15 array-q의 Q7, Q8)
const nums = [10, 9, 1, 100, 25]
console.log('sort():', [...nums].sort()) // 기본은 글자 순서
console.log('sort((a, b) => a - b):', [...nums].sort((a, b) => a - b))
console.log('sort((a, b) => b - a):', [...nums].sort((a, b) => b - a))

const scores = [46, 81, 91, 67, 89]
const sorted = scores.sort((a, b) => a - b) // sort는 원래 배열을 바꾸고, 그 배열을 돌려줌
console.log('sorted:', sorted, '/ scores:', scores, '/ 같은 배열인가:', sorted === scores)
const scores2 = [46, 81, 91, 67, 89]
const sorted2 = scores2.toSorted((a, b) => a - b) // 새 배열 (원래 배열은 그대로)
console.log('toSorted:', sorted2, '/ scores2:', scores2)

const names = ['홍길동', '이순신', '강감찬', '유관순', '세종대왕']
console.log('이름 오름차순:', [...names].sort().join('|'))
console.log('이름 내림차순:', [...names].sort().reverse().join('|'))
console.log("localeCompare:", [...names].sort((a, b) => b.localeCompare(a, 'ko')).join('|'))

const students = [
  { name: '홍길동', score: 46 },
  { name: '이순신', score: 81 },
  { name: '강감찬', score: 91 },
]
const result = students
  .map((s) => s.score)
  .sort((a, b) => a - b)
  .join()
console.log('점수 오름차순 문자열:', result, typeof result)
console.log('점수 높은 순 이름:', [...students].sort((a, b) => b.score - a.score).map((s) => s.name))
