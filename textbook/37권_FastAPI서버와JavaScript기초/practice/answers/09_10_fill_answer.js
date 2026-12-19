// 37권 · 9 실습 10 해답
'use strict'
const students = [
  { name: '홍길동', age: 30, enrolled: true, score: 46 },
  { name: '이순신', age: 29, enrolled: false, score: 81 },
  { name: '강감찬', age: 31, enrolled: true, score: 91 },
  { name: '유관순', age: 40, enrolled: false, score: 67 },
  { name: '세종대왕', age: 19, enrolled: true, score: 89 },
  { name: '장영실', age: 35, enrolled: true, score: 100 },
]

// [1] 점수들의 배열
const scores = students.map((s) => s.score)
console.log('점수:', scores)

// [2] 평균 (reduce): 처음 값 0이 없으면 첫 학생 "객체"가 p가 되어 글자 이어 붙이기가 됨
const total = students.reduce((p, c) => p + c.score, 0)
console.log('평균:', total / students.length)

// [3] 기본 sort()는 글자 순서("100"이 "46"보다 앞) -> 비교 함수
const sortedText = [...scores].sort((a, b) => a - b).join()
console.log('정렬:', sortedText)

// [4] 등록한 학생 이름 (이미 완성)
console.log('등록:', students.filter((s) => s.enrolled).map((s) => s.name).join('|'))
