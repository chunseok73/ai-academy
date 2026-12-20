# 46권 · 10 실습 51 연습용 시리얼 포트: 정해 둔 바이트를 read(16)마다 조금씩 돌려줌 (진짜 serial.Serial 대신)
class FakeSerial:
    def __init__(self, chunks):
        self.chunks = list(chunks)               # read() 한 번에 돌려줄 바이트들 (도착한 만큼)

    def read(self, size=16):
        if not self.chunks:
            return b""                           # timeout: 아무것도 안 옴
        data = self.chunks.pop(0)
        return data[:size]


# 웨이크워드 신호 aa 55 03 00 fb 가 두 번 옴. 두 번째는 read() 두 번에 걸쳐 나뉘어 도착
STREAM = [
    bytes.fromhex("00 11 aa 55 03 00 fb 22"),    # 첫 번째 "Hello, Hiwonder"
    bytes.fromhex("33 44"),
    bytes.fromhex("55 aa 55 03"),                # 두 번째의 앞 3바이트
    bytes.fromhex("00 fb 66"),                   # 나머지 2바이트
    b"",
]
