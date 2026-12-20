# 42권 · 10 실습 8 해답
import socket
import sys


def check_port(host, port, timeout=3.0):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return "열림"
    except ConnectionRefusedError:
        return "닫힘"
    except (socket.timeout, TimeoutError):
        return "시간 초과"


def check_robot(host, ports=None, timeout=3.0):
    ports = ports or {"SSH": 22, "VNC": 5900}
    return {name: check_port(host, port, timeout) for name, port in ports.items()}


if __name__ == "__main__":
    host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    for name, state in check_robot(host).items():
        print(f"{host} {name:<4} {state}")
