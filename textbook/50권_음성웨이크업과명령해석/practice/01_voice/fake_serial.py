# 50권 · 연습용 웨이크업 모듈 (46권 10 실습 51과 같은 바이트). 진짜는 serial.Serial(port, 115200, timeout=1)
WAKE = bytes.fromhex("aa550300fb")              # "Hello, Hiwonder"를 들으면 모듈이 보내는 5바이트 (수업 11/25)


class FakeSerial:
    """read()할 때마다 정해 둔 바이트를 한 덩어리씩 돌려줌. 다 쓰면 b"" (timeout)"""

    def __init__(self, chunks):
        self.chunks = list(chunks)

    def read(self, size=16):
        return self.chunks.pop(0)[:size] if self.chunks else b""

    def waiting(self):
        return bool(self.chunks)


class WakeListener:
    """수업 awake.WonderEchoPro의 wakeup()과 같은 일. 46권에서 본 것처럼 두 번에 나뉘어 와도 찾도록 앞 4바이트를 남겨 둠"""

    def __init__(self, ser):
        self.ser, self.buf = ser, b""

    def wakeup(self):
        self.buf = (self.buf + self.ser.read(16))[-32:]
        if WAKE in self.buf:
            self.buf = b""
            return True
        self.buf = self.buf[-(len(WAKE) - 1):]
        return False
