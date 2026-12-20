// 42권 · 41권과 같음 · 교재 캡처용 도우미: 사람이 누르고 입력하는 것을 대신한다 (React 공부 내용은 아님, 39권과 같고 u: 추가)
// act 예: u:제목1~t:writer=홍길동~c:전송   (~로 단계를 나눔)
//   u:글자      화면에 그 글자가 나올 때까지 기다림 (서버 응답 기다리기, 최대 5초)
//   c:글자      글자가 같은 버튼, 링크를 누름
//   t:이름=값    name이 같은 입력칸(select 포함)에 값을 넣음 (사람이 친 것처럼 input, change 이벤트)
//   w:밀리초    기다림
const sleep = (ms) => new Promise((r) => setTimeout(r, ms))
const label = (el) => (el.tagName === 'INPUT' ? el.value : el.textContent).trim()

function setValue(el, value) {
  const proto = Object.getPrototypeOf(el)
  Object.getOwnPropertyDescriptor(proto, 'value').set.call(el, value) // React가 바뀐 것을 알아채게
  el.dispatchEvent(new Event('input', { bubbles: true }))
  el.dispatchEvent(new Event('change', { bubbles: true }))
}

export async function runActions(spec) {
  window.alert = (m) => console.log('[alert]', m)
  window.confirm = (m) => {
    console.log('[confirm]', m, '-> 확인')
    return true
  }
  for (const step of spec.split('~')) {
    await sleep(200)
    const [kind, arg = ''] = [step.slice(0, 1), step.slice(2)]
    if (kind === 'w') await sleep(Number(arg))
    else if (kind === 'u') {
      for (let i = 0; i < 50 && !document.querySelector('#root').textContent.includes(arg); i++) await sleep(100)
    } else if (kind === 'c') {
      const all = [...document.querySelectorAll('#root button, #root a, #root input[type=submit], #root input[type=button]')]
      const el = all.find((e) => label(e) === arg)
      if (el) el.click()
      else console.log('[act] 못 찾음:', step)
    } else if (kind === 't') {
      const [name, ...rest] = arg.split('=')
      const el = document.querySelector(`#root [name="${name}"]`)
      if (el) setValue(el, rest.join('='))
      else console.log('[act] 입력칸 없음:', name)
    }
  }
}
