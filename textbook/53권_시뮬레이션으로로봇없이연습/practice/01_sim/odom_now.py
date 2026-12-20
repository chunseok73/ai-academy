# 53권 · /odom(로봇이 계산한 지금 위치)을 한 번 읽어 x, y, 방향을 보여 줌. 기록 파일 이름을 주면 그 동안의 위치를 CSV로 남김
# python3 odom_now.py                 지금 위치 한 줄
# python3 odom_now.py 5 _out/a.csv    5초 동안 받은 위치를 모두 a.csv에
import sys
import time
from math import atan2, degrees
from pathlib import Path

import rclpy
from nav_msgs.msg import Odometry


def yaw_of(q):
    return degrees(atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y * q.y + q.z * q.z)))


def main():
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 0
    csv = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    rclpy.init()
    node = rclpy.create_node("odom_now")
    got = []
    node.create_subscription(Odometry, "/odom", lambda m: got.append(m), 10)
    start = time.time()
    while rclpy.ok() and time.time() - start < max(seconds, 5) and (seconds or not got):
        rclpy.spin_once(node, timeout_sec=0.05)
    if not got:
        print("/odom을 받지 못했습니다. gazebo.launch.py가 켜져 있나요?")
    else:
        m = got[-1]
        p = m.pose.pose.position
        print(f"odom  x={p.x:+.3f} m, y={p.y:+.3f} m, 방향={yaw_of(m.pose.pose.orientation):+.1f}도")
        if csv:
            csv.parent.mkdir(exist_ok=True)
            t0 = got[0].header.stamp.sec + got[0].header.stamp.nanosec / 1e9
            rows = ["t,x,y,yaw"] + [f"{g.header.stamp.sec + g.header.stamp.nanosec / 1e9 - t0:.3f},{g.pose.pose.position.x:.4f},"
                                    f"{g.pose.pose.position.y:.4f},{yaw_of(g.pose.pose.orientation):.2f}" for g in got]
            csv.write_text("\n".join(rows) + "\n")
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == "__main__":
    main()
