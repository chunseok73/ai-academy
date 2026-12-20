# 42권 · 10 실습 5 포트가 열렸는지 파이썬으로 확인하기 (SSH 22, VNC 5900)
# 접속하기 전에 "어디까지 되는지"를 나눠 보는 도구. 비밀번호나 열쇠는 쓰지 않음.
import socket
import time


def check_port(host, port, timeout=3.0):
    t0 = time.time()
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return "열림", time.time() - t0
    except ConnectionRefusedError:
        return "닫힘(거절)", time.time() - t0
    except (socket.timeout, TimeoutError):
        return "시간 초과", time.time() - t0


# 연습 서버: 이 PC에서 아무 포트나 하나 열어 둠 (로봇의 SSH 서버 대신). listen만 해도 접속은 받아짐
srv = socket.socket()
srv.bind(("127.0.0.1", 0))
srv.listen(5)
port = srv.getsockname()[1]

targets = [("연습 서버", "127.0.0.1", port), ("이 PC의 SSH", "127.0.0.1", 22), ("이 PC의 VNC", "127.0.0.1", 5900),
           ("닿지 않는 주소", "192.0.2.1", 22)]
for name, host, p in targets:
    state, sec = check_port(host, p)
    shown = "임의" if p == port else p
    print(f"{name:<8} {host}:{shown:<5} -> {state:<6} 약 {round(sec)}초")
print()
state, sec = check_port("127.0.0.1", 22, timeout=1.0)
print(f"timeout=1.0 으로 이 PC의 SSH -> {state} 약 {round(sec)}초  (Windows는 거절당해도 두 번 더 시도해서 약 2초 걸림)")
srv.close()
