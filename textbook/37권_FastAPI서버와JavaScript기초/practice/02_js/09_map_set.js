// 37권 · 9 실습 9 Map과 Set (수업 10/16)
const map = new Map()
map.set('name', '홍길동')
map.set('age', 20)
map.set('addr', '서울시')
console.log('size:', map.size, '/ get:', map.get('name'), '/ has age:', map.has('age'))
map.delete('age')
console.log('delete 뒤 has age:', map.has('age'))
for (const [k, v] of map) console.log(`  k: ${k}, v: ${v}`)

const objKey = { idx: 1 }
const m2 = new Map([[objKey, '객체가 키'], [2, '숫자가 키']])
console.log('Map은 키의 종류를 지킴:', m2.get(objKey), m2.get(2), m2.get('2'))
const plain = {}
plain[objKey] = '객체가 키'
plain[2] = '숫자가 키'
console.log('일반 객체의 키는 글자로 바뀜:', Object.keys(plain))

const set = new Set()
set.add(1).add(2).add(3).add(2)
console.log('Set size:', set.size, [...set])
const seasons = ['봄', '여름', '가을', '겨울', '가을']
const s = new Set(seasons)
s.delete('여름')
console.log('size:', s.size, '/ 봄 있나:', s.has('봄'), '/ 배열로:', [...s])

const dup = [0, 1, 2, 3, 3, 3, 4, 5, 5, 6, 6]
console.log('중복 제거(Set):', [...new Set(dup)])
console.log('중복 제거(filter):', dup.filter((v, i) => dup.indexOf(v) === i))
console.log('객체를 JSON 글자로:', JSON.stringify({ name: '홍길동', tags: [...s] }))
