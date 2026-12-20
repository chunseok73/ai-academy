// 41권 · 9 실습 60 확인: node tools/60_fill_check.mjs [파일]   (서버를 켠 채로)
// 확인용 글을 하나 쓰고, 끝나면 지웁니다.
import { attempt, check, finish, loadTarget, makePost, readPost, removePost } from './check_lib.mjs'

const m = await loadTarget('../src/practice/fillApi.js')
const post = await makePost({ name: '확인용', subject: 'C++ & React 질문', content: '빈칸 확인' })
try {
  const changed = { name: '확인용', subject: 'C++ & React 질문(고침)', content: '빈칸 확인' }
  const got = await attempt(() => m.updateItem(post.idx, changed))
  check('updateItem 결과의 제목', got.subject ?? got, changed.subject)
  check('updateItem 뒤 다시 읽은 제목', (await readPost(post.idx)).subject, changed.subject)
  check('updateItem 없는 번호는 404 오류', await attempt(() => m.updateItem(999999, changed)), 'ERROR 404')
  const idxs = async (field, kw) => {
    const r = await attempt(() => m.searchBy(field, kw))
    return Array.isArray(r) ? r.map((x) => x.idx).includes(post.idx) : r
  }
  check('searchBy 이름 확인용', await idxs('name', '확인용'), true)
  check('searchBy 제목 C++ &', await idxs('subject', 'C++ &'), true)
  check('searchBy 제목 #1 은 오류 없이 빈 결과', await attempt(async () => (await m.searchBy('subject', '#1')).length), 0)
} finally {
  await removePost(post.idx)
}
finish()
