// 37권 · 9 실습 7 some, every, find (수업 10/15 js01)
const arr = [1, 2, 3, 4, 5]
const hasEven = arr.some((v) => {
  console.log('  some이 본 값', v)
  return v % 2 === 0
})
console.log('some 짝수가 있나:', hasEven) // 하나라도 참이면 바로 멈춤
const allEven = arr.every((v) => {
  console.log('  every가 본 값', v)
  return v % 2 === 0
})
console.log('every 모두 짝수인가:', allEven) // 하나라도 거짓이면 바로 멈춤

const members = [
  { idx: 1, name: '홍길동', active: false },
  { idx: 2, name: '이순신', active: true },
  { idx: 3, name: '강감찬', active: true },
]
if (members.some((m) => m.active)) {
  console.log('활성 멤버:', members.filter((m) => m.active).map((m) => m.name))
}

const students = [
  { idx: 1, name: '홍길동', score: 99 },
  { idx: 2, name: '이순신', score: 78 },
  { idx: 3, name: '강감찬', score: 85 },
  { idx: 4, name: '유관순', score: 61 },
]
function getGrade(score) {
  if (score >= 90) return 'A'
  if (score >= 80) return 'B'
  if (score >= 70) return 'C'
  if (score >= 60) return 'D'
  return 'F'
}
if (students.every((s) => s.score >= 0 && s.score <= 100)) {
  console.table(students.map((s) => ({ name: s.name, score: s.score, grade: getGrade(s.score) })))
}
console.log('find 85점:', students.find((s) => s.score === 85))
console.log('find 50점:', students.find((s) => s.score === 50))
console.log('findIndex 85점:', students.findIndex((s) => s.score === 85), '/ 50점:', students.findIndex((s) => s.score === 50))
console.log('includes(3):', arr.includes(3), '/ indexOf(9):', arr.indexOf(9))
