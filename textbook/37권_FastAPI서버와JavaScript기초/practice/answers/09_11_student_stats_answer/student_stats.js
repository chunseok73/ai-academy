// 37권 · 9 실습 11 해답: student_stats.js
const findByScore = (students, score) => students.find((s) => s.score === score)

const enrolledNames = (students) => students.filter((s) => s.enrolled).map((s) => s.name)

const average = (students) =>
  students.length === 0 ? 0 : students.reduce((p, c) => p + c.score, 0) / students.length

const passScores = (students, min) =>
  students
    .map((s) => s.score)
    .filter((score) => score >= min)
    .join()

const sortedNames = (students, desc = false) => {
  const names = students.map((s) => s.name).sort() // map이 새 배열을 만들어서 원래 배열은 그대로
  return (desc ? names.reverse() : names).join('|')
}

module.exports = { findByScore, enrolledNames, average, passScores, sortedNames }
