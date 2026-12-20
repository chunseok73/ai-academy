# 46권 · 10 실습 46 소리 장치 목록 읽기: 수업 11/24 arecord -l, aplay -l 결과에서 카드와 장치 번호 찾기
import re

from sound_lib import HERE

text = (HERE / "course" / "arecord_aplay_l_1124.txt").read_text(encoding="utf-8")
kind = None
devices = []
for line in text.splitlines():
    if "CAPTURE" in line:
        kind = "녹음(마이크)"
    elif "PLAYBACK" in line:
        kind = "재생(스피커)"
    m = re.match(r"card (\d+): (\S+) \[(.*?)\], device (\d+): (.*?) \[", line)
    if m:
        card, short, name, dev, dev_name = m.groups()
        devices.append((kind, int(card), int(dev), name))
        print(f"{kind}  card {card}, device {dev}  {name} / {dev_name}")

usb = [d for d in devices if "USB" in d[3]]
card, dev = usb[0][1], usb[0][2]
print(f"\nUSB 장치 이름: hw:{card},{dev} (그대로) / plughw:{card},{dev} (형식을 자동으로 바꿔 줌)")
print("녹음과 재생에 함께 쓰는 카드:", sorted({d[1] for d in devices if d[0].startswith("녹음")} & {d[1] for d in devices if d[0].startswith("재생")}))
print(f"\n기본 장치로 정하는 ~/.asoundrc (수업 11/25):\ndefaults.pcm.card {card}\ndefaults.ctl.card {card}")
print(f"\n수업 11/24 녹음 3초 후 재생:\narecord -D plughw:{card},{dev} -d 3 -f S16_LE -r 16000 test.wav && aplay -D plughw:{card},{dev} test.wav")
