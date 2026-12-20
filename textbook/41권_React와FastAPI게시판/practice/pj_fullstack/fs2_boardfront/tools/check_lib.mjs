// 41권 · 9 실습 60, 61 확인 스크립트의 공통 도우미
// 확인할 파일은 src/practice 안으로 잠깐 복사해서 불러온다 (../api.js 같은 상대 경로가 맞게)
import { copyFileSync, existsSync, rmSync } from 'node:fs'
import path from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const BASE = 'http://127.0.0.1:8000'

export async function loadTarget(defaultRel) {
  const target = path.resolve(process.argv[2] ?? path.join(HERE, defaultRel))
  if (!existsSync(target)) {
    console.log(`파일이 없습니다: ${path.basename(target)} (만들고 다시 실행하세요)`)
    process.exit(0)
  }
  try {
    await fetch(BASE + '/reboards')
  } catch {
    console.log('서버가 꺼져 있습니다. pj_fullstack 폴더에서 먼저 켜세요:')
    console.log('  python -m uvicorn fs1_boardback.app.main:app --port 8000')
    process.exit(0)
  }
  const temp = path.join(HERE, '..', 'src', 'practice', `__check_${Date.now()}.js`)
  copyFileSync(target, temp)
  try {
    return await import(pathToFileURL(temp).href)
  } finally {
    rmSync(temp, { force: true })
  }
}

let ok = 0
let ng = 0
export function check(label, got, expected) {
  const same = JSON.stringify(got) === JSON.stringify(expected)
  same ? ok++ : ng++
  console.log(same ? 'O' : 'X', label, same ? '' : `(나온 값 ${JSON.stringify(got)}, 맞는 값 ${JSON.stringify(expected)})`)
}
export async function attempt(fn) { // 오류가 나면 오류 글자를 돌려줌
  try {
    return await fn()
  } catch (err) {
    return 'ERROR ' + err.message
  }
}
export function finish() {
  console.log(ng === 0 ? `성공: ${ok}개 모두 통과` : `${ng}개를 고치세요 (통과 ${ok}개)`)
}

// 확인용 글을 쓰고 지우는 도우미 (확인 스크립트가 직접 부름, 확인할 파일과는 따로)
export async function makePost(item) {
  const r = await fetch(BASE + '/reboards', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(item) })
  return r.json()
}
export async function removePost(idx) {
  await fetch(`${BASE}/reboards/${idx}`, { method: 'DELETE' })
}
export async function readPost(idx) {
  return (await fetch(`${BASE}/reboards/${idx}`)).json()
}
