# 46권 · 10 실습 51 웨이크워드 바이트 찾기 (수업 11/25 WAKE = bytes.fromhex('aa550300fb'))
from fake_serial import STREAM, FakeSerial

WAKE = bytes.fromhex("aa550300fb")             # 수업: Hello, Hiwonder 를 들으면 모듈이 보내는 5바이트
print("WAKE =", WAKE, "=", WAKE.hex(" "), "=", list(WAKE))

print("--- 수업 코드처럼: 읽은 조각마다 WAKE in d ---")
s = FakeSerial(STREAM)
found = 0
while (d := s.read(16)):
    hit = WAKE in d
    found += hit
    print(f"read {len(d)}바이트 {d.hex(' '):24s} {'깨어남!' if hit else ''}")
print(f"찾은 횟수 {found} (실제로 온 신호 2번)")

print("--- 받은 바이트를 모아 두고 찾기 ---")
s = FakeSerial(STREAM)
buf = b""
found = 0
while (d := s.read(16)):
    buf += d
    while (i := buf.find(WAKE)) >= 0:
        found += 1
        print(f"read {d.hex(' '):24s} -> 깨어남! (모아 둔 바이트의 {i}번째부터)")
        buf = buf[i + len(WAKE):]              # 찾은 데까지 버림
    buf = buf[-(len(WAKE) - 1):]               # 다음 조각과 이어질 수 있는 끝 4바이트만 남김
print(f"찾은 횟수 {found}")
