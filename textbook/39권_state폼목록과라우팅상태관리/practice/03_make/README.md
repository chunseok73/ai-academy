# 39권 · 9 실습 40 공부 목록 앱 만들기 (라우터 + zustand)

r02-state/src/practice/MyStudyApp.jsx 한 파일에 만듭니다.

1. 저장소 useStudyStore (zustand create, export const useStudyStore = ...)
   - items: 처음 값 ['Python', 'React']
   - addItem(name): 이미 있는 이름이면 넣지 않음. 있으면 새 배열로 끝에 더함
   - removeItem(name): 그 이름을 뺀 새 배열
2. 화면 (export default function MyStudyApp)
   - 위에 메뉴: Link 또는 NavLink로 "/" (목록), "/add" (추가)
   - Routes
     - "/"           : 목록. ul 안에 이름마다 li (li 안에는 이름 글자만, 링크는 li 밖이나 다른 태그에), 그 아래 "N개"
                       ※ 확인 스크립트는 <li>의 개수를 셉니다. 메뉴를 li로 만들지 마세요(nav 안에 Link만).
     - "/add"        : form 안에 <input name="item"> 과 추가 버튼. 보내면 addItem 후 "/" 로 이동(useNavigate)
     - "/item/:name" : h2 안에 name, 그 이름을 지우는 버튼(removeItem 후 "/" 로)
     - "*"           : "없는 페이지" 글자
3. 라우터(HashRouter)는 main.jsx가 이미 감싸므로 MyStudyApp 안에 BrowserRouter를 또 넣지 않습니다.

확인: r02-state 폴더에서 node tools/40_make_it_check.mjs
화면: src/pages.js에 40: MyStudyApp 를 더하고 npm run dev, http://localhost:5173/?ex=40#/
