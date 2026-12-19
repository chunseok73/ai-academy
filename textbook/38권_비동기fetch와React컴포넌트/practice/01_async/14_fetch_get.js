// 38권 · 9 실습 14 fetch로 GET 요청 (수업 10/16 fetch1, 주소만 이 PC의 연습용 API로)
const BASE = process.argv[2] || 'http://127.0.0.1:8000'

async function f() {
  try {
    const response = await fetch(BASE + '/todos/1')
    console.log('status:', response.status, '/ ok:', response.ok, '/', response.headers.get('content-type'))
    const jsObj = await response.json() // JSON 글자 -> JS 객체
    console.log('jsObj:', jsObj)
    console.log('jsObj.title:', jsObj.title)
    console.log('JSON.stringify:', JSON.stringify(jsObj)) // JS 객체 -> JSON 글자
  } catch (err) {
    console.error('데이터 가져오기 실패:', err.message)
  }
}

async function notFound() {
  const response = await fetch(BASE + '/todos/999') // 404여도 예외가 아님
  console.log('\n없는 번호 -> status:', response.status, '/ ok:', response.ok, '/', await response.json())
}

async function serverOff() {
  try {
    await fetch('http://127.0.0.1:8999/todos/1') // 아무도 듣지 않는 포트
  } catch (err) {
    console.log('\n꺼진 서버 ->', `${err.name}: ${err.message}`, '/ 원인:', err.cause?.code)
  }
}

const main = async () => {
  await f()
  await notFound()
  await serverOff()
  const list = await (await fetch(BASE + '/todos?completed=false')).json()
  console.log('\n안 끝난 할 일:', list.map((t) => t.title))
}
main()
