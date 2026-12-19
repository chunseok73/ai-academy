# r02-state (39권 9-4, 9-5 React 연습 프로젝트)

38권의 r01-base를 복사해 이름을 바꾸고(node_modules, dist는 빼고) 패키지를 더한 프로젝트입니다.

- 처음 한 번: npm install   (package.json에 적힌 패키지를 받음, ZIP에는 node_modules를 넣지 않았음)
- 개발 서버: npm run dev    -> http://localhost:5173  (예제는 주소 끝에 ?ex=26 ~ ?ex=38, 라우터 예제는 ?ex=32#/intro)
- 빌드: npm run build       -> dist 폴더
- 검사: npm run lint
- 컴포넌트를 HTML로 보기: node tools/render.mjs src/examples/Ex26State.jsx
- 주소의 &act=... 는 교재 캡처용(사람 대신 누르고 입력함, src/bookAuto.js). 직접 공부할 때는 쓰지 않아도 됩니다.
