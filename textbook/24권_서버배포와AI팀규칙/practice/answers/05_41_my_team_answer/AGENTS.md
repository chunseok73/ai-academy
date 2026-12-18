# Project: my_team (5 실습 41 해답 예)

## 프로젝트 개요
- Python 3 + Django 6.1, DB는 SQLite(db.sqlite3)
- 앱: hello (첫 화면 index, 오류 시험 boom)
- 배포: PythonAnywhere, settings.py의 DEPLOY로 개발과 배포 설정을 나눔

## 실행 방법
- 가상환경을 켠 뒤 py manage.py runserver
- 접속: http://127.0.0.1:8000/

## 테스트
- py manage.py test 가 OK여야 커밋한다
- 화면을 바꾸면 hello/tests.py도 함께 고친다

## 수정 금지
- .env (비밀 키가 들어 있음, 읽거나 출력하지 않는다)
- config/settings.py 의 DEPLOY·ALLOWED_HOSTS·SECRET_KEY 부분 (팀장과 상의)
- staticfiles/, db.sqlite3 (만들어지는 파일)

## 코딩 규칙
- 함수 이름은 영어 소문자_밑줄, 주석과 화면 글자는 한국어
- 한 번에 한 기능만 고치고, 고친 파일과 이유를 짧게 알려 준다
- 비밀 키, 비밀번호, API 키를 코드에 쓰지 않는다
