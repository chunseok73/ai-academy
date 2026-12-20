# 47권 · 10 실습 57 부저: 수업 명령 "삐-", "삐삐삐"와 학교종 연주 (보내는 시간 간격의 차이)
import csv

import matplotlib.pyplot as plt

from ros_lib import HERE, show

BUZ = "ros2 topic pub --once /study_board/set_buzzer study_board_msgs/msg/BuzzerState"
show([f'{BUZ} "{{freq: 1900, on_time: 0.2, off_time: 0.01, repeat: 1}}"',
      f'{BUZ} "{{freq: 1900, on_time: 0.1, off_time: 0.1, repeat: 3}}" > /dev/null'],
     bg=["python3 fake_board.py --ros-args -p out:=beep"], bg_log=True)
show(["python3 school_bell.py"], bg=["python3 fake_board.py --ros-args -p out:=bell_ok"])
show(["python3 school_bell.py rush"], bg=["python3 fake_board.py --ros-args -p out:=bell_rush"])


def played(name):
    """보드 기록 -> 실제로 울린 (시작, 끝, 주파수). 다음 명령이 일찍 오면 앞 소리는 그때 끊김"""
    with open(HERE / "_out" / f"{name}.csv", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["kind"] == "buzzer"]
    out = []
    for k, r in enumerate(rows):
        t, freq, on, off, rep = float(r["t"]), int(r["a"]), float(r["b"]), float(r["c"]), int(r["d"])
        nxt = float(rows[k + 1]["t"]) if k + 1 < len(rows) else 1e9
        for j in range(rep):
            a, b = t + j * (on + off), min(t + j * (on + off) + on, nxt)
            if freq and b > a:
                out.append((a, b, freq, b - a >= on - 0.02))    # 마지막 값: 끝까지 울렸나
    return out


plt.rcParams["font.family"] = "Malgun Gothic"
fig, axes = plt.subplots(1, 2, figsize=(11, 3.6), sharey=True)
for ax, name, title in ((axes[0], "bell_ok", "기다리며 보냄"), (axes[1], "bell_rush", "한꺼번에 보냄")):
    notes = played(name)
    t0 = notes[0][0] if notes else 0
    full = sum(n[3] for n in notes)
    print(f"{name}: 보드가 받은 음표 {len(notes)}개, 끝까지 울린 음표 {full}개, 도중에 끊긴 음표 {len(notes) - full}개")
    for a, b, freq, _ in notes:
        ax.barh(freq, b - a, left=a - t0, height=25, color="#1F4E79")
    ax.set_title(f"{title}: 끝까지 울린 음표 {full}/{len(notes)}개", fontsize=10)
    ax.set_xlabel("시간(초)")
    ax.grid(alpha=0.3)
axes[0].set_yticks([523, 587, 659, 784, 880])
axes[0].set_yticklabels(["도 523", "레 587", "미 659", "솔 784", "라 880"])
fig.tight_layout()
plt.show()
