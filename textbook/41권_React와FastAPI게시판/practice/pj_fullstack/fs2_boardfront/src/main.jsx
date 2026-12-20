// 41권 · 화면의 시작점 (수업 main.jsx는 BrowserRouter, 교재는 dist를 권 폴더에서 열려고 HashRouter: 39권과 같음)
import { createRoot } from 'react-dom/client'
import { HashRouter } from 'react-router'
import './index.css'
import App from './App.jsx'
import SearchLoopDemo from './practice/SearchLoopDemo.jsx'
import { runActions } from './bookAuto.js'

const params = new URLSearchParams(location.search)
// 교재 캡처용: ?api=주소 로 부를 서버를 바꿈 (꺼진 서버를 부르는 화면 보기)
if (params.get('api')) globalThis.STUDY_API_BASE = params.get('api')
const Page = params.get('ex') === 'loop' ? SearchLoopDemo : App

createRoot(document.getElementById('root')).render(
  <HashRouter>
    <Page />
  </HashRouter>,
)

// 교재 캡처용: 주소에 &act=... 가 있으면 사람 대신 차례로 입력하고 누른다
if (params.get('act')) runActions(params.get('act'))
