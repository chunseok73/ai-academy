# 40권 · 9 실습 51 할 일(todo) API를 DB로 만들기

04_make/my_todo_api.py 한 파일에 만듭니다. DB 접속 정보는 02_db/fs1_boardback/.env를 같이 씁니다.

1. 표(모델) : 클래스 Todo, 표 이름 study_py_todo  (다른 이름의 표는 만들지 마세요)
   - id: 정수, 기본 키, 자동 증가
   - title: 글자 30자까지, 비면 안 됨
   - done: 참거짓, 기본값 False
2. 모듈에 있어야 하는 이름: app (FastAPI), Base (declarative_base), engine
3. 경로
   - POST   /todos            본문 {"title": "...", "done": false(생략 가능)} -> 201, 만든 할 일
                               title이 ""이거나 30자 넘으면 422
   - GET    /todos            모두 (id 오름차순). ?done=true 또는 false 를 주면 그것만
   - GET    /todos/{id}       하나, 없으면 404
   - PUT    /todos/{id}       본문 {"title": "...", "done": true} 로 바꿈, 없으면 404
   - DELETE /todos/{id}       {"result": true}, 없으면 404
   응답은 {"id": 1, "title": "...", "done": false} 모양 (response_model)

확인: 04_make 폴더에서  python 51_make_it_check.py
      (확인 스크립트는 study_py_todo 표를 지우고 새로 만든 뒤 시험합니다)
서버로 보기: 04_make 폴더에서  python -m uvicorn my_todo_api:app --port 8000  후 http://127.0.0.1:8000/docs
