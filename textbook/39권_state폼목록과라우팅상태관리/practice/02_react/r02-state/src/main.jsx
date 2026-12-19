// 39권 · 화면의 시작점: 주소의 ?ex=26 으로 예제를 고르고, 라우터(HashRouter)로 감싼다
import { createRoot } from 'react-dom/client'
import { HashRouter } from 'react-router'
import './index.css'
import App from './App.jsx'
import { pages } from './pages.js'
import { runActions } from './bookAuto.js'

const params = new URLSearchParams(location.search)
const Page = pages[params.get('ex')] || App

// StrictMode는 뺐습니다: 켜 두면 개발 서버에서 컴포넌트를 일부러 두 번 그려 console.log가 두 번씩 찍힙니다
// (수업 r02-router, r07-board의 main.jsx도 주석 처리)
createRoot(document.getElementById('root')).render(
  <HashRouter>
    <Page />
  </HashRouter>,
)

// 교재 캡처용: 주소에 &act=... 가 있으면 사람 대신 차례로 누르고 입력한다
if (params.get('act')) runActions(params.get('act'))
