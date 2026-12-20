# 52권 · (49권 10 실습 71과 같음) 연습용 Nav2: 진짜 Nav2(경로 계획기, 경로 따라가기, AMCL 위치 추정)가 이 PC에 없어서 같은 '겉모습'만 만듦
# 받음 /map(map_server가 알림), /odom, /initialpose(RViz의 2D Pose Estimate)   알림 TF map -> odom, /cmd_vel, /plan
# 액션 서버 /navigate_to_pose (진짜 nav2_msgs/action/NavigateToPose): 결과 SUCCEEDED, ABORTED, CANCELED
# 길 찾기: 벽을 inflation(0.18 m)만큼 두껍게 한 지도에서 A*로 칸을 이어 감. 따라가기: 앞의 점을 보며 돌고 감, 마지막에 방향 맞춤
# 위치 추정: 2D Pose Estimate로 받은 자리를 믿고 바퀴 계산(odom)으로 이어 감 (진짜 AMCL처럼 라이다로 고치지는 않음)
import heapq
import math
import threading
import time

import numpy as np
import rclpy
from action_msgs.msg import GoalStatus
from geometry_msgs.msg import PoseStamped, PoseWithCovarianceStamped, TransformStamped, Twist
from nav2_msgs.action import NavigateToPose
from nav_msgs.msg import OccupancyGrid, Odometry, Path
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import ExternalShutdownException, MultiThreadedExecutor
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, QoSProfile
from tf2_ros import TransformBroadcaster

INFLATION = 0.18          # 로봇 반지름 0.13 m + 여유 0.05 m: 벽에서 이보다 가까운 곳은 지나가지 않음
XY_TOL = 0.03             # 도착 판단: 목표에서 3 cm 안 (수업 검증 기준 ±5 cm보다 작게)
YAW_TOL = math.radians(2) # 방향 2도 안 (수업 검증 기준 ±5도)
V_MAX, W_MAX = 0.15, 0.6  # 최고 속도 m/s, 회전 rad/s
TIME_LIMIT = 90.0         # 이 시간 안에 못 가면 ABORTED


def yaw_of(q):
    return math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y * q.y + q.z * q.z))


def wrap(a):
    return math.atan2(math.sin(a), math.cos(a))


class FakeNav(Node):
    def __init__(self):
        super().__init__("fake_nav")
        self.grid = None                       # 칸마다 벽까지 거리 (m)
        self.info = None
        self.odom = None                       # 바퀴 계산 위치 (x, y, yaw)
        self.map_odom = None                   # map -> odom 관계 (x, y, yaw). 2D Pose Estimate 전에는 없음
        self.active = None                     # 지금 실행 중인 목표
        self.lock = threading.Lock()
        self.tf = TransformBroadcaster(self)
        self.cmd_pub = self.create_publisher(Twist, "/cmd_vel", 10)
        self.plan_pub = self.create_publisher(Path, "/plan", 10)
        qos = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL)
        self.create_subscription(OccupancyGrid, "/map", self.on_map, qos)
        self.create_subscription(Odometry, "/odom", self.on_odom, 10)
        self.create_subscription(PoseWithCovarianceStamped, "/initialpose", self.on_initialpose, 10)
        self.create_timer(0.05, self.publish_tf)
        cb = ReentrantCallbackGroup()
        ActionServer(self, NavigateToPose, "/navigate_to_pose", self.execute, goal_callback=self.on_goal,
                     cancel_callback=lambda g: CancelResponse.ACCEPT, callback_group=cb)
        self.get_logger().info("연습용 Nav2 준비: /map과 2D Pose Estimate(/initialpose)를 기다림")

    # ---------------- 지도와 위치
    def on_map(self, m):
        h, w = m.info.height, m.info.width
        occ = (np.array(m.data, np.int8).reshape(h, w) == 100)[::-1]      # /map은 아래 줄부터 -> 그림처럼 위 줄부터
        res = m.info.resolution
        dist = np.full((h, w), 9.9)
        r = int(0.4 / res)
        rows, cols = np.nonzero(occ)
        for dr in range(-r, r + 1):                                        # 벽에서 0.4 m 안의 거리만 계산
            for dc in range(-r, r + 1):
                d = math.hypot(dr, dc) * res
                if d > 0.4:
                    continue
                rr, cc = rows + dr, cols + dc
                ok = (rr >= 0) & (rr < h) & (cc >= 0) & (cc < w)
                np.minimum.at(dist, (rr[ok], cc[ok]), d)
        self.grid, self.info = dist, m.info
        self.get_logger().info(f"지도 받음: {w}×{h}칸, 칸 {res:.2f} m")

    def on_odom(self, m):
        p = m.pose.pose
        self.odom = (p.position.x, p.position.y, yaw_of(p.orientation))

    def on_initialpose(self, m):
        if self.odom is None:
            return
        p = m.pose.pose
        x, y, yaw = p.position.x, p.position.y, yaw_of(p.orientation)
        ox, oy, oyaw = self.odom
        tyaw = wrap(yaw - oyaw)                                            # map -> odom = 받은 자리 · (odom 위치)의 반대
        tx = x - (ox * math.cos(tyaw) - oy * math.sin(tyaw))
        ty = y - (ox * math.sin(tyaw) + oy * math.cos(tyaw))
        self.map_odom = (tx, ty, tyaw)
        self.get_logger().info(f"2D Pose Estimate 받음: ({x:.2f}, {y:.2f}), {math.degrees(yaw):.1f}도")

    def publish_tf(self):
        if self.map_odom is None:
            return
        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id, t.child_frame_id = "map", "odom"
        t.transform.translation.x, t.transform.translation.y = self.map_odom[0], self.map_odom[1]
        t.transform.rotation.z, t.transform.rotation.w = math.sin(self.map_odom[2] / 2), math.cos(self.map_odom[2] / 2)
        self.tf.sendTransform(t)

    def pose(self):
        """지금 위치 (map 기준) = map -> odom 다음 odom -> base_footprint"""
        tx, ty, tyaw = self.map_odom
        ox, oy, oyaw = self.odom
        return (tx + ox * math.cos(tyaw) - oy * math.sin(tyaw), ty + ox * math.sin(tyaw) + oy * math.cos(tyaw), wrap(tyaw + oyaw))

    # ---------------- 길 찾기 (A*)
    def cell(self, x, y):
        i = self.info
        h = i.height
        return h - 1 - int(math.floor((y - i.origin.position.y) / i.resolution)), int(math.floor((x - i.origin.position.x) / i.resolution))

    def world(self, r, c):
        i = self.info
        return i.origin.position.x + (c + 0.5) * i.resolution, i.origin.position.y + (i.height - 1 - r + 0.5) * i.resolution

    def plan(self, start, goal):
        h, w = self.grid.shape
        s, g = self.cell(*start), self.cell(*goal[:2])
        if not (0 <= g[0] < h and 0 <= g[1] < w):
            return None, "목표가 지도 밖"
        if self.grid[g] < INFLATION:
            return None, f"목표가 벽·물체에 너무 가까움 ({self.grid[g]:.2f} m < {INFLATION} m)"
        cost = 1.0 + 4.0 * np.clip((0.35 - self.grid) / 0.17, 0, 1)        # 벽 가까이는 비싸게: 가운데로 다니게
        openq = [(0.0, s)]
        came, best = {s: None}, {s: 0.0}
        steps = [(-1, 0, 1), (1, 0, 1), (0, -1, 1), (0, 1, 1), (-1, -1, 1.414), (-1, 1, 1.414), (1, -1, 1.414), (1, 1, 1.414)]
        while openq:
            _, cur = heapq.heappop(openq)
            if cur == g:
                break
            for dr, dc, k in steps:
                n = (cur[0] + dr, cur[1] + dc)
                if not (0 <= n[0] < h and 0 <= n[1] < w) or (self.grid[n] < INFLATION and n != s):
                    continue
                nb = best[cur] + k * cost[n]
                if nb < best.get(n, 1e18):
                    best[n], came[n] = nb, cur
                    heapq.heappush(openq, (nb + math.hypot(n[0] - g[0], n[1] - g[1]), n))
        if g not in came:
            return None, "갈 수 있는 길이 없음"
        cells, cur = [], g
        while cur is not None:
            cells.append(cur)
            cur = came[cur]
        pts = [self.world(r, c) for r, c in cells[::-1]]
        pts[-1] = goal[:2]
        return pts, ""

    # ---------------- 액션
    def on_goal(self, req):
        return GoalResponse.ACCEPT

    def stop(self):
        self.cmd_pub.publish(Twist())

    def execute(self, gh):
        with self.lock:
            self.active = gh                                               # 새 목표가 오면 앞 목표는 그만 (Nav2와 같음)
        p = gh.request.pose.pose
        goal = (p.position.x, p.position.y, yaw_of(p.orientation))
        self.get_logger().info(f"목표 받음: ({goal[0]:.3f}, {goal[1]:.3f}), {math.degrees(goal[2]):.1f}도")
        if self.grid is None or self.odom is None or self.map_odom is None:
            self.get_logger().error("위치를 모름: 2D Pose Estimate(/initialpose)를 먼저 하세요")
            gh.abort()
            return NavigateToPose.Result()
        path, why = self.plan(self.pose()[:2], goal)
        if path is None:
            self.get_logger().error(f"길 찾기 실패: {why}")
            gh.abort()
            return NavigateToPose.Result()
        msg = Path()
        msg.header.frame_id = "map"
        for x, y in path:
            ps = PoseStamped()
            ps.header.frame_id = "map"
            ps.pose.position.x, ps.pose.position.y = x, y
            msg.poses.append(ps)
        self.plan_pub.publish(msg)
        length = sum(math.dist(a, b) for a, b in zip(path, path[1:]))
        self.get_logger().info(f"길 찾음: {len(path)}칸, {length:.2f} m")
        t0, last_fb, i, near = time.monotonic(), 0.0, 0, False
        while True:
            if self.active is not gh:
                self.get_logger().warn("새 목표가 와서 이 목표는 그만둠")
                gh.abort()
                return NavigateToPose.Result()
            if gh.is_cancel_requested:
                self.stop()
                gh.canceled()
                self.get_logger().warn("취소됨")
                return NavigateToPose.Result()
            if time.monotonic() - t0 > TIME_LIMIT:
                self.stop()
                gh.abort()
                self.get_logger().error("시간 초과")
                return NavigateToPose.Result()
            x, y, yaw = self.pose()
            while i < len(path) - 1 and math.dist((x, y), path[i]) < 0.2:   # 0.2 m 앞의 점을 봄
                i += 1
            dgoal = math.dist((x, y), goal[:2])
            remain = dgoal if i >= len(path) - 1 else math.dist((x, y), path[i]) + sum(math.dist(a, b) for a, b in zip(path[i:], path[i + 1:]))
            cmd = Twist()
            if near and dgoal > 2 * XY_TOL:                                     # 방향 맞추다 밀렸으면 다시 가기
                near = False
            if not near and dgoal > XY_TOL:
                tx, ty = path[i] if dgoal > 0.2 else goal[:2]
                err = wrap(math.atan2(ty - y, tx - x) - yaw)
                if abs(err) > 0.5:
                    cmd.angular.z = math.copysign(min(W_MAX, 1.5 * abs(err)), err)
                else:
                    cmd.linear.x = min(V_MAX, 0.8 * dgoal + 0.02)
                    cmd.angular.z = max(-W_MAX, min(W_MAX, 2.0 * err))
            else:
                near = True                                                     # 자리에 왔으면 방향 맞추기
                e = wrap(goal[2] - yaw)
                if abs(e) < YAW_TOL:
                    self.stop()
                    gh.succeed()
                    self.get_logger().info(f"도착: ({x:.3f}, {y:.3f}), {math.degrees(yaw):.1f}도, {time.monotonic() - t0:.1f}초")
                    return NavigateToPose.Result()
                cmd.angular.z = math.copysign(min(W_MAX, max(0.15, 1.5 * abs(e))), e)
            self.cmd_pub.publish(cmd)
            if time.monotonic() - last_fb > 0.5:                                # 0.5초마다 중간 소식(feedback)
                last_fb = time.monotonic()
                fb = NavigateToPose.Feedback()
                fb.current_pose.header.frame_id = "map"
                fb.current_pose.pose.position.x, fb.current_pose.pose.position.y = x, y
                fb.current_pose.pose.orientation.z, fb.current_pose.pose.orientation.w = math.sin(yaw / 2), math.cos(yaw / 2)
                el = time.monotonic() - t0
                fb.navigation_time.sec, fb.navigation_time.nanosec = int(el), int((el % 1) * 1e9)
                fb.estimated_time_remaining.sec = int(remain / V_MAX)
                fb.distance_remaining = float(remain)
                gh.publish_feedback(fb)
            time.sleep(0.05)


def main():
    rclpy.init()
    node = FakeNav()
    ex = MultiThreadedExecutor(num_threads=4)
    ex.add_node(node)
    try:
        ex.spin()
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == "__main__":
    main()
