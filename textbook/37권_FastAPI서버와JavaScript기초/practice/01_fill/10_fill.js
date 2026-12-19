// 37권 · 9 실습 10 빈칸 채우기: 학생 점수 다루기 (수업 10/15 array-q.js)
// 아래 "빈칸" 표시가 있는 세 줄만 고쳐서 실행 결과를 완성 조건과 같게 만듭니다.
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
const scores = students.map((s) => s.name) // 빈칸 1: 점수를 꺼내도록
console.log('점수:', scores)

// [2] 평균 (reduce)
const total = students.reduce((p, c) => p + c.score) // 빈칸 2: 처음 값을 정하도록
console.log('평균:', total / students.length)

// [3] 점수를 작은 것부터 정렬한 문자열
const sortedText = [...scores].sort().join() // 빈칸 3: 숫자 크기 순서로
console.log('정렬:', sortedText)

// [4] 등록한 학생 이름 (이미 완성)
console.log('등록:', students.filter((s) => s.enrolled).map((s) => s.name).join('|'))
