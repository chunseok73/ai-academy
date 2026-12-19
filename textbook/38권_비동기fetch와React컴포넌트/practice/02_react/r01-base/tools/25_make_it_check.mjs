// 38권 · 9 실습 25 확인 스크립트 (r01-base 폴더에서 node tools/25_make_it_check.mjs [파일])
import { existsSync } from 'node:fs'
import { html, loadComponent, withServer } from './render.mjs'

const file = process.argv[2] || 'src/practice/MyComps.jsx'
if (!existsSync(file)) {
  console.log(`파일이 없습니다: ${file} (만들고 다시 실행하세요)`)
  process.exit(1)
}
let ok = 0
let ng = 0
const check = (name, got, want) => {
  const pass = got === want
  if (pass) ok++
  else ng++
  console.log(`${pass ? 'O' : 'X'} ${name}` + (pass ? '' : `\n    받은 값: ${got}\n    기대 값: ${want}`))
}
await withServer(async (server) => {
  const m = await loadComponent(file, server)
  const need = ['Title', 'ItemList', 'Badge', 'default']
  const missing = need.filter((n) => typeof m[n] !== 'function')
  if (missing.length) {
    console.log('export가 없는 컴포넌트:', missing.join(', '))
    process.exit(1)
  }
  check('Title', html(m.Title, { text: '안녕' }), '<h2>안녕</h2>')
  check('ItemList', html(m.ItemList, { title: '학습', items: ['Python', 'React'] }),
    '<li>학습</li><ul><li>Python</li><li>React</li></ul>')
  check('ItemList 빈 목록', html(m.ItemList, { title: '취미', items: [] }), '<li>취미</li><ul></ul>')
  check('Badge 색 지정', html(m.Badge, { label: 'NEW', color: 'red' }), '<span class="badge" style="color:red">NEW</span>')
  check('Badge 기본 색', html(m.Badge, { label: '보통' }), '<span class="badge" style="color:gray">보통</span>')
  const app = html(m.default)
  check('App에 제목', app.includes('<h2>오늘의 공부</h2>'), true)
  check('App에 ol과 목록 두 개', /<ol>.*<li>학습<\/li>.*<li>취미<\/li>.*<\/ol>/.test(app), true)
  check('App에 Badge', app.includes('class="badge"'), true)
})
console.log(ng === 0 ? `성공: ${ok}개 모두 통과` : `${ng}개를 고치세요 (통과 ${ok}개)`)
process.exit(ng === 0 ? 0 : 1)
