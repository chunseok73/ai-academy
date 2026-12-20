// 41권 · 9 실습 61 해답 (src/practice/boardTools.js 로 두고 씀)
import { getReboard, listReboards, searchReboards, updateReboard } from '../api.js'

export async function searchAll(keyword) {
  const lists = await Promise.all(['name', 'subject', 'content'].map((f) => searchReboards(f, keyword)))
  const byIdx = new Map() // 같은 번호는 한 번만
  for (const row of lists.flat()) byIdx.set(row.idx, row)
  return [...byIdx.values()].sort((x, y) => y.idx - x.idx)
}

export async function changeSubject(idx, subject) {
  const row = await getReboard(idx) // 없으면 api.js가 "404 ..." 오류를 던짐
  return updateReboard(idx, { name: row.name, subject, content: row.content })
}

export async function countByName() {
  const counts = {}
  for (const row of await listReboards()) counts[row.name] = (counts[row.name] ?? 0) + 1
  return counts
}
