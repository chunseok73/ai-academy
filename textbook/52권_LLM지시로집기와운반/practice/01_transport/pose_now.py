# 52권 · 10 실습 100 지금 위치 읽기 (수업 12/02 ~/team_project/soo_pose_now.py의 TF 판)
# 이름을 입력하고 Enter -> TF map -> base_footprint로 지금 위치를 읽어 position_dict 한 줄과 /nav_goal 명령을 출력
# 사용: python3 -u pose_now.py | tee -a coords.txt   (입력이 끝나면(Ctrl+D) 끝남, 수업은 Ctrl+C)
import math
import threading

import rclpy
from rclpy.executors import SingleThreadedExecutor
from rclpy.time import Time
from tf2_ros import Buffer, TransformListener

rclpy.init()
node = rclpy.create_node("pose_now")
buf = Buffer()
tl = TransformListener(buf, node)
ex = SingleThreadedExecutor()
ex.add_node(node)
spin = threading.Thread(target=ex.spin, daemon=True)
spin.start()
print("이름 입력 후 Enter = 현재 위치 측정 (예: red cube) / Ctrl+D 종료")
while True:
    try:
        name = input("\n> ").strip() or "noname"
    except (EOFError, KeyboardInterrupt):
        break
    try:
        t = buf.lookup_transform("map", "base_footprint", Time(), timeout=rclpy.duration.Duration(seconds=3))
    except Exception as e:
        print("TF 아직 없음 (Navigation 실행 + 위치 지정 확인):", type(e).__name__)
        continue
    p, q = t.transform.translation, t.transform.rotation
    yaw = math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y * q.y + q.z * q.z))
    z, w = math.sin(yaw / 2), math.cos(yaw / 2)
    print(f"# {name}")
    print(f'"{name}": [{p.x:.2f}, {p.y:.2f}, 0.0, 0.0, {math.degrees(yaw):.1f}],')
    print(f"ros2 topic pub --once /nav_goal geometry_msgs/msg/PoseStamped "
          f'"{{header: {{frame_id: map}}, pose: {{position: {{x: {p.x:.3f}, y: {p.y:.3f}}}, '
          f'orientation: {{z: {z:.4f}, w: {w:.4f}}}}}}}"')
ex.shutdown()                           # 끝낼 때 도는 스레드를 먼저 멈춤 (그냥 끝내면 terminate called... 오류)
spin.join()
node.destroy_node()
rclpy.try_shutdown()
