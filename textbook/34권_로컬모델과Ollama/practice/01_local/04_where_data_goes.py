# 34권 · 8 실습 4 내 질문은 어디로 가나: 주소로 보내는 곳을 가리고, 밖으로 나갈 때는 개인 정보를 가림
import ipaddress
import re
from urllib.parse import urlparse


def where(base_url):
    host = urlparse(base_url).hostname
    if host == "localhost":
        return "이 PC"
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:                       # 이름 주소(api.openai.com 등)는 밖의 서버로 봄
        return "외부(클라우드)"
    if ip.is_loopback:
        return "이 PC"
    if ip.is_private:
        return "사내망(다른 PC)"
    return "외부(클라우드)"


def mask(text):
    """밖으로 보내기 전에 메일 주소와 전화번호를 가림"""
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[메일]", text)
    return re.sub(r"01[016789]-?\d{3,4}-?\d{4}", "[전화]", text)


question = "작업자 hong@example.com(010-1234-5678)이 TS-2000 챔버 온도 경보를 보고했어. 조치 순서는?"
for url in ["http://localhost:11434/v1", "http://127.0.0.1:11434", "http://192.168.1.250:11434",
            "https://api.openai.com/v1"]:
    place = where(url)
    send = question if place != "외부(클라우드)" else mask(question)
    print(f"{url:28} -> {place}\n   보낼 글: {send}")
