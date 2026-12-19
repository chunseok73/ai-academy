// 39권 · 9 실습 37, 38 저장소를 화면 없이 써 보기 (r02-state 폴더에서 node tools/store_demo.mjs)
import { withServer, loadModule } from './render.mjs'

globalThis.alert = (m) => console.log('  [alert]', m) // Node에는 alert가 없어서 대신 찍음

await withServer(async (server) => {
  const { default: useCountStore } = await loadModule('src/store/countStore.js', server)
  console.log('[zustand] 처음', useCountStore.getState().count)
  const unsub = useCountStore.subscribe((s, prev) => console.log(`  바뀜 ${prev.count} -> ${s.count}`))
  const { increase, decrease, reset } = useCountStore.getState()
  for (let i = 0; i < 6; i++) increase() // 6번 올리면?
  reset()
  decrease()
  unsub()
  console.log('[zustand] 끝', useCountStore.getState().count)

  const { default: store } = await loadModule('src/store/reduxStore.js', server)
  const slice = await loadModule('src/store/countSlice.js', server)
  console.log('\n[redux] 처음', JSON.stringify(store.getState()))
  const action = slice.add(10)
  console.log('[redux] action 모양', JSON.stringify(action))
  const before = store.getState()
  store.dispatch(action)
  store.dispatch(slice.increase())
  console.log('[redux] dispatch 두 번 뒤', JSON.stringify(store.getState()))
  console.log('[redux] 바뀌기 전 객체는 그대로?', JSON.stringify(before), '/ 같은 객체?', before === store.getState())
  console.log('[redux] reducer만 따로:', JSON.stringify(slice.default({ value: 1 }, slice.decrease())))
})
