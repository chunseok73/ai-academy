# 8 실습 35 서비스 상태 확인 함수 만들기
이 폴더에 my_health.py를 만들고 세 함수를 작성합니다. 8 실습 31~33을 보지 않고 씁니다.
- parse_addr(addr): 주소 글에서 (호스트, 포트)를 꺼냄
  - "http://localhost:11434/api/version" -> ("localhost", 11434)
  - "127.0.0.1:8000" -> ("127.0.0.1", 8000)          (http:// 가 없어도 됨)
  - "http://example.com" -> ("example.com", 80), "https://example.com" -> ("example.com", 443)
- check_port(host, port, timeout=1.0): 그 포트에 연결되면 True, 아니면 False (예외를 밖으로 내지 않음)
- report(services): {"이름": "주소", ...}를 받아 ["이름 OK", "이름 FAIL", ...] 목록을 같은 순서로 돌려줌
다 만들면 py 35_make_it_check.py 로 확인합니다. 확인 스크립트는 이 PC 안에 잠깐 연 포트로 검사합니다.
