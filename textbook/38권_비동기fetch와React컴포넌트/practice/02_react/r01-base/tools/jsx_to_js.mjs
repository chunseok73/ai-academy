// 38권 · 9 실습 18 JSX가 어떤 JavaScript로 바뀌는지 보기 (Vite가 빌드할 때 하는 일)
import { transformWithOxc } from 'vite'

const jsx = `const el = (
  <li className="hobby" onClick={() => alert('클릭')}>
    {name} 님
  </li>
)`
const out = await transformWithOxc(jsx, 'demo.jsx', { jsx: { runtime: 'automatic' } })
console.log('[JSX]\n' + jsx + '\n')
console.log('[바뀐 JavaScript]\n' + out.code.trim())
