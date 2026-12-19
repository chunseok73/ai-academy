// 38권 · 화면의 시작점: index.html의 <div id="root"> 안에 컴포넌트를 그린다
import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import './App.css'
import App from './App.jsx'
import Ex18 from './examples/Ex18Jsx.jsx'
import Ex19 from './examples/Ex19Components.jsx'
import Ex20 from './examples/Ex20Props.jsx'
import Ex21 from './examples/Ex21PropsTypes.jsx'
import Ex22 from './examples/Ex22Events.jsx'
import Ex23 from './examples/Ex23Style.jsx'

// 교재용: 주소 끝의 #ex18 ... #ex23 으로 예제를 골라 본다 (9-5에서 react-router로 바꿈)
const pages = { '#ex18': Ex18, '#ex19': Ex19, '#ex20': Ex20, '#ex21': Ex21, '#ex22': Ex22, '#ex23': Ex23 }
const key = location.hash.replace('-click', '')
const Page = pages[key] || App

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <Page />
  </StrictMode>,
)

// 교재 확인용: 주소 끝이 -click 이면 화면의 링크를 차례로 한 번씩 누른다 (사람이 누른 것과 같음)
if (location.hash.endsWith('-click')) {
  setTimeout(() => document.querySelectorAll('#root a').forEach((a) => a.click()), 300)
}
