# 47권 · 10 실습 55 연습용 보드: 수업 로봇의 ros_robot_controller처럼 배터리를 알리고 부저, LED, RGB 명령을 받음
# 알림 /study_board/battery (std_msgs/UInt16, mV)   받음 /study_board/set_buzzer, set_led, set_rgb
# 소리와 빛을 낼 수 없으므로 받은 명령을 시각과 함께 기록하고, 끝날 때(Ctrl+C) _out/이름.csv와 부저 소리 _out/이름.wav로 저장
# 파라미터: start_mv(처음 전압 mV), drain(1초에 줄어드는 mV), battery_hz(1초에 알리는 횟수), out(저장 이름)
import csv
import signal
import time
import wave
from pathlib import Path

import numpy as np
import rclpy
from rclpy.node import Node
from rclpy.signals import SignalHandlerOptions
from std_msgs.msg import UInt16
from study_board_msgs.msg import BuzzerState, LedState, RGBStates

OUT = Path(__file__).resolve().parent / "_out"
RGB_INDEX = (1, 2)            # RGB LED 번호 (수업 index 1, 2)
LED_ID = (1, 2)               # 보드 LED 번호
RATE = 16000


class FakeBoard(Node):
    def __init__(self):
        super().__init__("fake_board")
        self.mv = float(self.declare_parameter("start_mv", 8431).value)
        self.drain = float(self.declare_parameter("drain", 0.5).value)
        self.hz = float(self.declare_parameter("battery_hz", 1.0).value)
        self.out = self.declare_parameter("out", "board").value
        self.t0 = time.monotonic()
        self.rng = np.random.default_rng()
        self.events = []                      # (시각, 종류, 값들..., 그때 전압)
        self.notes = []                       # 부저: [시작, freq, on, off, repeat, 끊긴 시각]
        self.bat_pub = self.create_publisher(UInt16, "/study_board/battery", 10)
        self.create_subscription(BuzzerState, "/study_board/set_buzzer", self.on_buzzer, 10)
        self.create_subscription(LedState, "/study_board/set_led", self.on_led, 10)
        self.create_subscription(RGBStates, "/study_board/set_rgb", self.on_rgb, 10)
        self.create_timer(1 / self.hz, self.tick_battery)
        self.get_logger().info(f"연습용 보드 준비: 배터리 {self.mv:.0f} mV, RGB {RGB_INDEX}, LED {LED_ID}")

    def now(self):
        return time.monotonic() - self.t0

    def record(self, kind, *values):
        self.events.append((round(self.now(), 3), kind, *values, round(self.mv)))

    def tick_battery(self):
        self.mv -= self.drain / self.hz
        self.bat_pub.publish(UInt16(data=int(round(self.mv + self.rng.normal(0, 4)))))   # 측정 잡음 약 ±4 mV

    def on_buzzer(self, m):
        t = self.now()
        if self.notes:
            last = self.notes[-1]
            end = last[0] + (last[2] + last[3]) * last[4]
            if end > t + 0.02 and last[5] is None:     # 0.02초 이내 차이는 전달 지연으로 봄
                last[5] = t                                       # 앞 소리가 끝나기 전에 새 명령 -> 앞 소리를 끊음
                self.get_logger().warn(f"앞 소리({last[1]}Hz)를 {t - last[0]:.2f}초 만에 끊고 새 소리")
        self.notes.append([t, m.freq, m.on_time, m.off_time, m.repeat, None])
        self.record("buzzer", m.freq, round(m.on_time, 3), round(m.off_time, 3), m.repeat)
        what = f"{m.freq}Hz" if m.freq else "소리 없음(0Hz)"
        self.get_logger().info(f"부저 {what} 울림 {m.on_time:.2f}초 쉼 {m.off_time:.2f}초 × {m.repeat}번")

    def on_led(self, m):
        if m.id not in LED_ID:
            self.get_logger().warn(f"없는 LED 번호 {m.id} -> 무시")
            return
        self.record("led", m.id, round(m.on_time, 3), round(m.off_time, 3), m.repeat)
        self.get_logger().info(f"보드 LED {m.id} 깜빡임 켬 {m.on_time:.2f}초 끔 {m.off_time:.2f}초 × {m.repeat}번")

    def on_rgb(self, m):
        parts = []
        for s in m.states:
            if s.index not in RGB_INDEX:
                self.get_logger().warn(f"없는 RGB 번호 {s.index} -> 무시")
                continue
            self.record("rgb", s.index, s.red, s.green, s.blue)
            parts.append(f"{s.index}=({s.red},{s.green},{s.blue})")
        if parts:
            self.get_logger().info("RGB " + " ".join(parts))

    def save(self):
        OUT.mkdir(exist_ok=True)
        with open(OUT / f"{self.out}.csv", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["t", "kind", "a", "b", "c", "d", "mv"])
            for e in self.events:
                w.writerow(list(e[:-1]) + [""] * (6 - len(e[:-1])) + [e[-1]])
        if any(n[1] for n in self.notes):                          # 부저 소리를 WAV로 (46권 10 실습 47)
            end = max(n[0] + (n[2] + n[3]) * n[4] for n in self.notes) + 0.3
            x = np.zeros(int(end * RATE))
            for start, freq, on, off, rep, cut in self.notes:
                for k in range(rep):
                    a, b = start + k * (on + off), start + k * (on + off) + on
                    if cut is not None:
                        b = min(b, cut)
                    if freq and b > a:
                        t = np.arange(int(a * RATE), int(b * RATE)) / RATE
                        x[int(a * RATE):int(a * RATE) + len(t)] = 0.2 * np.sign(np.sin(2 * np.pi * freq * t))  # 부저는 네모 모양 소리
            with wave.open(str(OUT / f"{self.out}.wav"), "wb") as wv:
                wv.setnchannels(1)
                wv.setsampwidth(2)
                wv.setframerate(RATE)
                wv.writeframes((x * 32767).astype("<i2").tobytes())


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)   # Ctrl+C를 파이썬이 받게 함: ROS가 먼저 꺼지지 않아 기록을 저장할 수 있음 (48권)
    signal.signal(signal.SIGINT, signal.default_int_handler)     # 뒤에서(&) 켜도 Ctrl+C 신호를 받게 함
    node = FakeBoard()
    try:
        while True:                  # 0.1초마다 돌아와야 Ctrl+C를 바로 처리함
            rclpy.spin_once(node, timeout_sec=0.1)
    except KeyboardInterrupt:
        pass
    node.save()
    rclpy.try_shutdown()


if __name__ == "__main__":
    main()
