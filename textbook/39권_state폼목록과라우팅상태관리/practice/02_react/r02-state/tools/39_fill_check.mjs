// 39권 · 9 실습 39 확인 스크립트 (r02-state 폴더에서 node tools/39_fill_check.mjs [파일])
import { html, loadModule, withServer } from './render.mjs'

const file = process.argv[2] || 'src/practice/Fill39.jsx'
let ok = 0
let ng = 0
const check = (name, got, want) => {
  const pass = JSON.stringify(got) === JSON.stringify(want)
  if (pass) ok++
  else ng++
  console.log(`${pass ? 'O' : 'X'} ${name}` + (pass ? '' : `\n    받은 값: ${JSON.stringify(got)}\n    기대 값: ${JSON.stringify(want)}`))
}
const freeze = (arr) => Object.freeze(arr.map((t) => Object.freeze({ ...t }))) // 고치려 하면 오류가 나는 배열
const run = (f) => {
  try {
    return f()
  } catch (e) {
    return `오류: ${e.constructor.name}`
  }
}

await withServer(async (server) => {
  const m = await loadModule(file, server)
  const base = freeze([{ id: 1, text: 'a', done: false }, { id: 3, text: 'b', done: true }])
  check('addTodo 새 배열', run(() => m.addTodo(base, 'c')),
    [{ id: 1, text: 'a', done: false }, { id: 3, text: 'b', done: true }, { id: 4, text: 'c', done: false }])
  check('addTodo 빈 배열', run(() => m.addTodo(freeze([]), '첫 일')), [{ id: 1, text: '첫 일', done: false }])
  check('toggleTodo', run(() => m.toggleTodo(base, 1)), [{ id: 1, text: 'a', done: true }, { id: 3, text: 'b', done: true }])
  check('removeTodo', run(() => m.removeTodo(base, 3)), [{ id: 1, text: 'a', done: false }])
  check('원래 배열은 그대로', base.length, 2)
  const out = html(m.default)
  check('입력칸에 value', /<input name="todo" value=""/.test(out), true)
  check('처음 화면 목록', /<h3>할 일 1개<\/h3>.*line-through.*state 복습/.test(out), true)
})
console.log(ng === 0 ? `성공: ${ok}개 모두 통과` : `${ng}개를 고치세요 (통과 ${ok}개)`)
process.exit(ng === 0 ? 0 : 1)
