# 11 실습 20 · 수업 12/15 질문 "로봇 여러 대의 실시간 위치를 DB에 저장해서 공유할까?"를 재 보기
# SQLite(파이썬 기본)로 두 방법을 같은 데이터에 돌려, 줄 수와 '지금 위치' 읽는 시간을 비교합니다.
import math
import sqlite3
import time
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import font_manager

for name in ("Malgun Gothic", "NanumGothic"):
    if any(f.name == name for f in font_manager.fontManager.ttflist):
        plt.rcParams["font.family"] = name
        break

ROBOTS = 2
ODOM_HZ = 10          # /odom이 오는 빠르기
MINUTES = 10          # 시험 길이(분). 하루 8시간은 곱해서 어림
OUT = Path(__file__).with_name("_out")
OUT.mkdir(exist_ok=True)


def odom_stream():
    """로봇 두 대가 원을 그리며 도는 가짜 /odom: (시각, 로봇, x, y)"""
    for k in range(MINUTES * 60 * ODOM_HZ):
        t = k / ODOM_HZ
        for r in range(ROBOTS):
            a = 0.05 * t + r * math.pi
            yield t, f"amr{r + 1}", round(1.5 * math.cos(a), 3), round(1.5 * math.sin(a), 3)


def method_a(con):
    """A: 오는 위치를 모두 INSERT (DB가 곧 공유 통로)"""
    con.execute("CREATE TABLE pos_all (t REAL, robot TEXT, x REAL, y REAL)")
    con.executemany("INSERT INTO pos_all VALUES (?, ?, ?, ?)", odom_stream())


def method_b(con):
    """B: 지금 위치는 한 줄씩 덮어쓰고(UPSERT), 기록은 1초에 한 번만 INSERT"""
    con.execute("CREATE TABLE pos_now (robot TEXT PRIMARY KEY, t REAL, x REAL, y REAL)")
    con.execute("CREATE TABLE pos_log (t REAL, robot TEXT, x REAL, y REAL)")
    last = {}
    for t, robot, x, y in odom_stream():
        con.execute("INSERT INTO pos_now VALUES (?, ?, ?, ?) ON CONFLICT(robot) DO UPDATE SET t=excluded.t, x=excluded.x, y=excluded.y",
                    (robot, t, x, y))
        if t - last.get(robot, -1) >= 1:
            con.execute("INSERT INTO pos_log VALUES (?, ?, ?, ?)", (t, robot, x, y))
            last[robot] = t


def read_now_ms(con, sql, n=50):
    t0 = time.perf_counter()
    for _ in range(n):
        rows = con.execute(sql).fetchall()
    return (time.perf_counter() - t0) / n * 1000, rows


result = {}
for name, fill, rows_sql, now_sql in [
    ("A 모두 저장", method_a, "SELECT COUNT(*) FROM pos_all",
     "SELECT robot, x, y FROM (SELECT robot, MAX(t), x, y FROM pos_all GROUP BY robot) ORDER BY robot"),
    ("B 지금 + 1초 기록", method_b, "SELECT (SELECT COUNT(*) FROM pos_now) + (SELECT COUNT(*) FROM pos_log)",
     "SELECT robot, x, y FROM pos_now ORDER BY robot"),
]:
    db = OUT / f"pos_{name[0]}.db"
    db.unlink(missing_ok=True)
    con = sqlite3.connect(db)
    t0 = time.perf_counter()
    fill(con)
    con.commit()
    write_s = time.perf_counter() - t0
    rows = con.execute(rows_sql).fetchone()[0]
    ms, now = read_now_ms(con, now_sql)
    con.close()
    size = db.stat().st_size
    day_rows = rows * (8 * 60 / MINUTES)
    result[name] = (rows, ms, size)
    print(f"{name}: {MINUTES}분에 {rows:,}줄, 파일 {size / 1024:.0f} KB, 하루 8시간이면 약 {day_rows:,.0f}줄")
    print(f"   '지금 위치' 읽기 {ms:.2f} ms  -> {now}")

a, b = result["A 모두 저장"], result["B 지금 + 1초 기록"]
print(f"\nB는 A보다 줄 수 {a[0] / b[0]:.0f}분의 1, 지금 위치 읽기 {a[1] / b[1]:.0f}배 빠름")
print("정리: 실시간 공유는 ROS 2 토픽과 WebSocket으로, DB에는 '지금 위치 한 줄 + 1초 기록'만")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 3.5))
names = list(result)
ax1.bar(names, [result[n][0] for n in names], color=["#c0504d", "#3b6fb6"])
ax1.set_title(f"{MINUTES}분 동안 쌓인 줄 수")
ax2.bar(names, [result[n][1] for n in names], color=["#c0504d", "#3b6fb6"])
ax2.set_title("'지금 위치' 한 번 읽기(ms)")
plt.tight_layout()
plt.show()
