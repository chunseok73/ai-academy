// 41권 · 9 실습 61 확인: node tools/61_make_it_check.mjs [파일]   (서버를 켠 채로)
// 확인용 글 세 개를 쓰고, 끝나면 지웁니다.
import { attempt, check, finish, loadTarget, makePost, readPost, removePost } from './check_lib.mjs'

const m = await loadTarget('../src/practice/boardTools.js')
for (const f of ['searchAll', 'changeSubject', 'countByName']) check(`${f} 함수가 있음`, typeof m[f], 'function')

const KW = '통합검사'
const a = await makePost({ name: KW, subject: `${KW} 이름과 제목`, content: '하나' })
const b = await makePost({ name: '검사용', subject: '둘째', content: `${KW}가 내용에` })
const c = await makePost({ name: '검사용', subject: `${KW} 제목만`, content: '셋' })
try {
  check('searchAll: 세 글, 겹치지 않게, 큰 번호부터', await attempt(async () => (await m.searchAll(KW)).map((r) => r.idx)), [c.idx, b.idx, a.idx])
  check('searchAll: 없는 검색어는 빈 배열', await attempt(async () => (await m.searchAll('없을것같은글자')).length), 0)
  const up = await attempt(() => m.changeSubject(b.idx, '제목을 바꿈'))
  check('changeSubject: 돌려준 글의 제목', up.subject ?? up, '제목을 바꿈')
  const again = await readPost(b.idx)
  check('changeSubject: 이름과 내용은 그대로', [again.name, again.content], ['검사용', `${KW}가 내용에`])
  const err = await attempt(() => m.changeSubject(999999, 'x'))
  check('changeSubject: 없는 번호는 404 오류', typeof err === 'string' && err.startsWith('ERROR') && err.includes('404'), true)
  const all = await (await fetch('http://127.0.0.1:8000/reboards')).json()
  const expected = {}
  for (const r of all) expected[r.name] = (expected[r.name] ?? 0) + 1
  const counts = await attempt(() => m.countByName())
  check('countByName: 검사용 2개', counts['검사용'], 2)
  check('countByName: 모든 이름이 맞음', Object.keys(expected).every((k) => counts[k] === expected[k]), true)
} finally {
  for (const p of [a, b, c]) await removePost(p.idx)
}
finish()
