// 39권 · 9 실습 31 게시판: 목록·쓰기·보기·수정·삭제를 state 하나(mode)로 바꾸기 (수업 10/20 r07-board)
import { useState } from 'react'
import './board.css'
import { NavContent, NavList, NavUpdate, NavWrite } from './navigation.jsx'
import { ArticleContent, ArticleList, ArticleUpdate, ArticleWrite } from './article.jsx'

function Header({ title }) {
  return <header><h2>{title}</h2></header>
}

function BoardApp() {
  const [boardData, setBoardData] = useState([ // (1) 데이터
    { idx: 1, name: '홍길동', subject: '제목1', content: '내용1\n두 번째 줄', regdate: '2026-10-20' },
    { idx: 2, name: '이순신', subject: '제목2', content: '내용2', regdate: '2026-10-20' },
    { idx: 3, name: '강감찬', subject: '제목3', content: '내용3', regdate: '2026-10-20' },
  ])
  const [mode, setMode] = useState('list') // (2) 지금 화면
  const [nextIdx, setNextIdx] = useState(4) // 새 글 번호
  const [idx, setIdx] = useState(null) // 고른 글 번호
  console.log(`mode=${mode} idx=${idx} 글 ${boardData.length}개`)

  const selectRow = boardData.find((row) => row.idx === idx) // 고른 글 (없으면 undefined)
  let title, nav, article
  if (mode === 'list') {
    title = '게시판-목록'
    nav = <NavList onChangeMode={setMode} />
    article = <ArticleList rows={boardData} onSelect={(pidx) => {
      setIdx(pidx)
      setMode('content')
    }} />
  } else if (mode === 'write') {
    title = '게시판-작성'
    nav = <NavWrite onChangeMode={setMode} />
    article = <ArticleWrite onWrite={(w, t, c) => {
      const today = new Date().toISOString().slice(0, 10)
      setBoardData([...boardData, { idx: nextIdx, name: w, subject: t, content: c, regdate: today }])
      setNextIdx(nextIdx + 1)
      setMode('list')
    }} />
  } else if (mode === 'content') {
    title = '게시판-상세'
    nav = <NavContent onChangeMode={setMode} onDelete={() => {
      setBoardData(boardData.filter((row) => row.idx !== idx)) // 지우기: filter로 새 배열
      setMode('list')
    }} />
    article = <ArticleContent row={selectRow} />
  } else if (mode === 'update') {
    title = '게시판-수정'
    nav = <NavUpdate onChangeMode={setMode} />
    article = <ArticleUpdate row={selectRow} onUpdate={(w, t, c) => {
      setBoardData(boardData.map((row) => (row.idx === idx ? { ...row, name: w, subject: t, content: c } : row)))
      setMode('content')
    }} />
  }
  return (
    <>
      <Header title={title} />
      {nav}
      {article}
    </>
  )
}

export default BoardApp
