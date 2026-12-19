# 36권 · 8 실습 35 해답: 서비스 상태 확인 함수
import socket
from urllib.parse import urlparse


def parse_addr(addr):
    if "://" not in addr:
        addr = "http://" + addr                       # urlparse가 호스트를 알아보게
    u = urlparse(addr)
    return u.hostname, u.port or (443 if u.scheme == "https" else 80)


def check_port(host, port, timeout=1.0):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def report(services):
    return [f"{name} {'OK' if check_port(*parse_addr(addr)) else 'FAIL'}" for name, addr in services.items()]
