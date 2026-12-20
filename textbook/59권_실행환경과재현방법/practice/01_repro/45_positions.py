# 11 실습 45 · 장소 좌표를 코드 밖 설정 파일(positions.json)로: 지도가 바뀌어도 코드는 그대로
# 좌표 숫자는 수업 12/01에 Nav2로 보낸 목표 일곱 개를 빌렸고, 이름은 이 교재의 장소 이름으로 바꿨습니다.
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "project"))
from mvp.checker import PLACES  # noqa: E402  (검사기가 아는 장소 이름)

# (이름, x, y, 쿼터니언 z, w)  - map 좌표계, 단위 m
RAW = [("선반 A", -0.334, 0.981, 0.715, 0.699), ("선반 B", -0.126, 0.984, 0.702, 0.712),
       ("선반 C", 0.139, 0.958, 0.700, 0.714), ("포장대", -0.594, 0.410, 0.728, 0.685),
       ("충전 자리", -0.173, -1.147, 0.709, 0.705), ("대기 1", -0.393, -0.888, 0.998, 0.061),
       ("대기 2", 0.088, 0.621, 0.024, 1.000)]


def yaw_deg(z, w):
    """바닥에서 도는 로봇의 쿼터니언(x=y=0) -> 바라보는 방향(도)"""
    return math.degrees(2 * math.atan2(z, w))


def quat(yaw):
    """방향(도) -> 쿼터니언 z, w"""
    h = math.radians(yaw) / 2
    return math.sin(h), math.cos(h)


print("[1] 쿼터니언 검사: z²+w²가 1에 가까운지, 방향으로 바꿨다 되돌려도 같은지")
positions = {}
for name, x, y, z, w in RAW:
    norm = z * z + w * w
    yaw = yaw_deg(z, w)
    z2, w2 = quat(yaw)
    ok = abs(norm - 1) < 0.01 and abs(z2 - z) < 0.01 and abs(w2 - w) < 0.01
    print(f"  {name:6} x={x:6.3f} y={y:6.3f} 방향 {yaw:6.1f}도  z²+w²={norm:.3f}  {'OK' if ok else '확인 필요'}")
    positions[name] = {"x": x, "y": y, "yaw_deg": round(yaw, 1)}

missing = sorted(PLACES - positions.keys())
extra = sorted(positions.keys() - PLACES)
print("\n[2] 검사기(mvp/checker.py)의 장소와 맞춰 보기")
print("  좌표가 없는 장소:", missing or "없음")
print("  검사기가 모르는 장소(대기용):", extra or "없음")

path = HERE / "project" / "positions.json"
path.write_text(json.dumps({"frame_id": "map", "places": positions}, ensure_ascii=False, indent=1) + "\n",
                encoding="utf-8")
print(f"\n[3] 저장: project/{path.name} ({len(positions)}곳)")

print("\n[4] 설정 파일에서 Nav2 목표 명령 만들기 (로봇에서 칠 명령, 이 PC에서는 글만 만듦)")
conf = json.loads(path.read_text(encoding="utf-8"))
for name in ["선반 A", "포장대"]:
    p = conf["places"][name]
    z, w = quat(p["yaw_deg"])
    goal = (f'{{pose: {{header: {{frame_id: {conf["frame_id"]}}}, pose: {{position: {{x: {p["x"]}, y: {p["y"]}}}, '
            f'orientation: {{z: {z:.3f}, w: {w:.3f}}}}}}}}}')
    print(f"  # {name}\n  ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose \"{goal}\"")
