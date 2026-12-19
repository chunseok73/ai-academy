// 37권 · 9 실습 11 확인 스크립트: node 11_make_it_check.js [폴더]
const fs = require('fs')
const path = require('path')

const dir = path.resolve(process.argv[2] || __dirname)
const file = path.join(dir, 'student_stats.js')
if (!fs.existsSync(file)) {
  console.log('student_stats.js가 없습니다. 이 폴더에 만들고 다시 실행하세요.')
  process.exit(1)
}
const m = require(file)
const data = [
  { name: '홍길동', age: 30, enrolled: true, score: 46 },
  { name: '이순신', age: 29, enrolled: false, score: 81 },
  { name: '강감찬', age: 31, enrolled: true, score: 91 },
  { name: '유관순', age: 40, enrolled: false, score: 67 },
  { name: '세종대왕', age: 19, enrolled: true, score: 89 },
  { name: '장영실', age: 35, enrolled: true, score: 100 },
]
const frozen = JSON.stringify(data)
let ok = 0
let ng = 0
function check(name, fn) {
  let pass = false
  let got = ''
  try {
    ;[pass, got] = fn()
  } catch (e) {
    got = `${e.name}: ${e.message}`
  }
  pass ? ok++ : ng++
  console.log(`${pass ? 'O' : 'X'} ${name}${pass ? '' : '  -> ' + got}`)
}
const need = ['findByScore', 'enrolledNames', 'average', 'passScores', 'sortedNames']
const missing = need.filter((n) => typeof m[n] !== 'function')
if (missing.length) {
  console.log('module.exports에 없는 함수:', missing.join(', '))
  process.exit(1)
}
check('findByScore 91 -> 강감찬', () => { const r = m.findByScore(data, 91); return [r && r.name === '강감찬', JSON.stringify(r)] })
check('findByScore 50 -> undefined', () => { const r = m.findByScore(data, 50); return [r === undefined, String(r)] })
check('enrolledNames', () => { const r = m.enrolledNames(data); return [JSON.stringify(r) === '["홍길동","강감찬","세종대왕","장영실"]', JSON.stringify(r)] })
check('average 79', () => { const r = m.average(data); return [r === 79, String(r)] })
check('average 빈 배열 0', () => { const r = m.average([]); return [r === 0, String(r)] })
check('passScores 50', () => { const r = m.passScores(data, 50); return [r === '81,91,67,89,100', JSON.stringify(r)] })
check('sortedNames', () => { const r = m.sortedNames(data); return [r === '강감찬|세종대왕|유관순|이순신|장영실|홍길동', JSON.stringify(r)] })
check('sortedNames desc', () => { const r = m.sortedNames(data, true); return [r === '홍길동|장영실|이순신|유관순|세종대왕|강감찬', JSON.stringify(r)] })
check('받은 배열을 바꾸지 않음', () => [JSON.stringify(data) === frozen, '배열의 순서나 값이 바뀌었습니다'])
console.log(ng === 0 ? `성공: ${ok}개 모두 통과` : `${ng}개를 고치세요 (통과 ${ok}개)`)
process.exit(ng === 0 ? 0 : 1)
