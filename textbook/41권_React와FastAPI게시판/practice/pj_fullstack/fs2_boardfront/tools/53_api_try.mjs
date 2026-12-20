// 41권 · 9 실습 53 api.js를 브라우저 없이 Node.js로 불러 보기 (서버를 먼저 켜 둠)
// 사용: node tools/53_api_try.mjs   (fs2_boardfront 폴더에서)
import * as api from '../src/api.js'

console.log('서버 주소:', api.apiBase())

// (1) fetch가 돌려주는 것: 응답 객체 → .json()으로 꺼낸 JS 값
const res = await fetch(api.apiBase() + '/reboards/3')
console.log('(1) status', res.status, '/ ok', res.ok, '/ content-type', res.headers.get('content-type'))
const one = await res.json()
console.log('    본문', one)
console.log('    regdate의 타입:', typeof one.regdate, '/ 앞 10글자:', one.regdate.substring(0, 10))

// (2) api.js 함수로
const rows = await api.listReboards()
console.log('(2) listReboards:', rows.length, '개, 앞 3개 번호', rows.slice(0, 3).map((r) => r.idx))
const found = await api.searchReboards('name', '이순신')
console.log('    searchReboards(name, 이순신):', found.map((r) => r.idx))
console.log('    주소에 들어간 모양:', 'search?name=' + encodeURIComponent('이순신'))

// (3) 실패하는 경우 세 가지
for (const [label, job] of [
  ['없는 번호', () => api.getReboard(99)],
  ['검사 실패', () => api.createReboard({ name: '가'.repeat(21), subject: '제목', content: '내용' })],
]) {
  try {
    await job()
  } catch (err) {
    console.log(`(3) ${label} -> ${err.name}: ${err.message}`)
  }
}
globalThis.STUDY_API_BASE = 'http://127.0.0.1:8009' // 아무도 없는 포트
try {
  await api.listReboards()
} catch (err) {
  console.log(`(3) 꺼진 서버 -> ${err.name}: ${err.message}`)
}
