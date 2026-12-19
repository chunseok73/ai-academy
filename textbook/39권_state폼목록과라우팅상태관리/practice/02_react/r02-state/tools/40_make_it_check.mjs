// 39권 · 9 실습 40 확인 스크립트 (r02-state 폴더에서 node tools/40_make_it_check.mjs [파일])
import { existsSync } from 'node:fs'
import { html, loadModule, withServer } from './render.mjs'

const file = process.argv[2] || 'src/practice/MyStudyApp.jsx'
if (!existsSync(file)) {
  console.log(`파일이 없습니다: ${file} (만들고 다시 실행하세요)`)
  process.exit(1)
}
globalThis.alert = (m) => console.log('  [alert]', m)
let ok = 0
let ng = 0
const check = (name, got, want) => {
  const pass = JSON.stringify(got) === JSON.stringify(want)
  if (pass) ok++
  else ng++
  console.log(`${pass ? 'O' : 'X'} ${name}` + (pass ? '' : `\n    받은 값: ${JSON.stringify(got)}\n    기대 값: ${JSON.stringify(want)}`))
}

await withServer(async (server) => {
  const m = await loadModule(file, server)
  if (typeof m.useStudyStore !== 'function' || typeof m.default !== 'function') {
    console.log('export가 필요합니다: useStudyStore(이름 붙은 export), 앱 컴포넌트(export default)')
    process.exit(1)
  }
  // (1) 저장소
  const st = m.useStudyStore
  check('처음 목록', st.getState().items, ['Python', 'React'])
  const first = st.getState().items
  st.getState().addItem('Redux')
  check('addItem', st.getState().items, ['Python', 'React', 'Redux'])
  check('addItem은 새 배열', first !== st.getState().items && first.length === 2, true)
  st.getState().addItem('React')
  check('같은 이름은 안 넣음', st.getState().items.length, 3)
  st.getState().removeItem('Python')
  check('removeItem', st.getState().items, ['React', 'Redux'])
  st.setState({ items: ['Python', 'React'] }) // 화면 검사 전에 처음으로
  // (2) 경로마다 화면
  const at = (url) => html(m.default, {}, url)
  check('/ 에 목록 두 개', (at('/').match(/<li>/g) || []).length, 2)
  check('/ 에 개수', at('/').includes('2개'), true)
  check('/add 에 입력칸', /<input[^>]*name="item"/.test(at('/add')), true)
  check('/item/React', at('/item/React').includes('<h2>React</h2>'), true)
  check('없는 경로', at('/zzz').includes('없는 페이지'), true)
  check('메뉴 링크', /href="\/add"/.test(at('/')), true)
})
console.log(ng === 0 ? `성공: ${ok}개 모두 통과` : `${ng}개를 고치세요 (통과 ${ok}개)`)
process.exit(ng === 0 ? 0 : 1)
