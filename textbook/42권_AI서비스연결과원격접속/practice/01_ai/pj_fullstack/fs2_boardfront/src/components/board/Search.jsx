// 42권 · 41권과 같음 · 9 실습 57 검색 결과: 주소의 ?subject=... 를 읽어 서버에 검색 요청 (수업 Search.jsx)
import { useEffect, useState } from 'react'
import { Link, useSearchParams } from 'react-router'
import { searchReboards } from '../../api'
import BoardTable from './BoardTable'

const LABELS = { subject: '제목', name: '이름', content: '내용' }

function Search() {
  // (1) 주소의 검색 조건 읽기: /search?name=이순신 → field 'name', keyword '이순신'
  const [params] = useSearchParams() // 수업: new URLSearchParams(useLocation().search) 와 같음
  const field = Object.keys(LABELS).find((f) => params.get(f)) ?? ''
  const keyword = field ? params.get(field) : ''

  // (2) 서버에 요청: 조건이 바뀔 때만 (수업 코드는 [] 가 없어서 9 실습 57의 문제가 생김)
  const [searchData, setSearchData] = useState([])
  const [error, setError] = useState('')
  useEffect(() => {
    if (!field || !keyword) return
    searchReboards(field, keyword)
      .then((rows) => {
        console.log('Search 결과 수:', rows.length)
        setSearchData(rows)
      })
      .catch((err) => setError(err.message))
  }, [field, keyword])

  return (
    <>
      <header>
        <h2>게시판-검색결과</h2>
      </header>
      <nav>
        <Link to="/list">목록</Link>
      </nav>
      <article>
        <h4>{LABELS[field] ?? '조건 없음'} / 키워드: &apos;{keyword}&apos;</h4>
        {error && <p className="err">{error}</p>}
        <BoardTable rows={searchData} empty="검색결과가 없어요" />
      </article>
    </>
  )
}
export default Search
