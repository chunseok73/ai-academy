# 42권 · 10 실습 8 my_port_check.py 만들기

02_remote 폴더에 my_port_check.py 를 만들어 아래 두 함수를 둡니다. socket 모듈만 씁니다.

1. check_port(host, port, timeout=3.0)
   - 접속되면 "열림", 거절되면 "닫힘", timeout 초 안에 답이 없으면 "시간 초과"를 돌려줍니다.
2. check_robot(host, ports=None, timeout=3.0)
   - ports를 주지 않으면 {"SSH": 22, "VNC": 5900} 을 씁니다.
   - {"SSH": "열림", "VNC": "닫힘"} 처럼 이름별 결과 사전을 돌려줍니다.
3. (더 해 보기) python my_port_check.py 192.168.1.101 처럼 실행하면 결과를 표로 출력합니다.

주의: Windows는 닫힌 포트에서 거절당해도 약 2초 동안 다시 시도합니다. timeout이 그보다 짧으면 "시간 초과"가 됩니다.

확인: python 08_make_it_check.py (다른 곳의 파일은 뒤에 경로)
확인 스크립트는 이 PC에 연습용 포트를 잠깐 열고 닫으며 시험합니다.
