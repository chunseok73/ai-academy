# 11 실습 29 · DML(넣기, 고치기)로 시나리오를 흉내 내고, DQL(읽기)로 관제 화면에 필요한 값을 꺼내기
# 28_physical.sql로 만든 study_py_ 표만 씁니다. 다시 실행하면 주문, 작업, 위치를 비우고 처음부터 넣습니다.
from datetime import datetime, timedelta

from db_conf import connect

T0 = datetime(2027, 1, 25, 9, 0, 0)          # 결과 발표 날 아침이라고 가정
ORDERS = [(1, 1, 10), (2, 1, 12), (1, 2, 15), (3, 1, 20), (2, 2, 31)]   # (물건, 개수, 몇 분)
# (주문 번호, 로봇, 명령, 결과, 걸린 초)
TASKS = [(1, "amr1", "물 하나 가져와", "완료", 96.5), (2, "amr2", "라면 하나 가져와", "완료", 104.0),
         (3, "amr1", "물 두 개 가져와", "실패", 131.0), (4, "amr2", "휴지 가져와", "완료", 118.2),
         (5, "amr1", "라면 두 개", "진행", None)]

con = connect()
with con:
    cur = con.cursor()
    for t in ("study_py_pos_log", "study_py_robot_now", "study_py_task", "study_py_orders"):
        cur.execute(f"DELETE FROM {t}")
    cur.execute("ALTER TABLE study_py_orders AUTO_INCREMENT = 1")
    cur.execute("ALTER TABLE study_py_task AUTO_INCREMENT = 1")

    # DML: 넣기
    cur.executemany("INSERT INTO study_py_orders (item_id, qty, ordered_at) VALUES (%s, %s, %s)",
                    [(i, q, T0 + timedelta(minutes=m)) for i, q, m in ORDERS])
    for order_id, robot, cmd, status, sec in TASKS:
        cur.execute("INSERT INTO study_py_task (order_id, robot_id, command, created_at) VALUES (%s, %s, %s, %s)",
                    (order_id, robot, cmd, T0 + timedelta(minutes=10 + order_id * 5)))
        # DML: 고치기 (다리 노드가 PATCH /tasks/{id}로 알려 온 상태)
        cur.execute("UPDATE study_py_task SET status = %s, seconds = %s WHERE task_id = %s",
                    (status, sec, cur.lastrowid))
    # 지금 위치: 있으면 고치고 없으면 넣기 (56권 11 실습 20의 B 방법, MariaDB 문법)
    for robot, x, y in [("amr1", 0.10, 0.20), ("amr2", 1.10, -0.45), ("amr1", 1.15, 0.48)]:
        cur.execute("INSERT INTO study_py_robot_now (robot_id, x, y) VALUES (%s, %s, %s) "
                    "ON DUPLICATE KEY UPDATE x = VALUES(x), y = VALUES(y)", (robot, x, y))
        cur.execute("INSERT INTO study_py_pos_log (robot_id, x, y, logged_at) VALUES (%s, %s, %s, NOW())", (robot, x, y))
    con.commit()

    def show(title, sql):
        cur.execute(sql)
        names = [d[0] for d in cur.description]
        print(f"\n[{title}]\n  " + " | ".join(names))
        for row in cur.fetchall():
            print("  " + " | ".join("-" if v is None else str(v) for v in row))

    # DQL: 관제 화면이 부를 질문들
    show("주문 목록(F-01: 주문 시각 순)", """
        SELECT o.order_id, TIME_FORMAT(o.ordered_at, '%H:%i') AS 시각, i.name AS 물건, o.qty AS 개수,
               COALESCE(t.status, '배정 전') AS 상태
          FROM study_py_orders o JOIN study_py_item i USING (item_id)
          LEFT JOIN study_py_task t USING (order_id)
         ORDER BY o.ordered_at""")
    show("로봇별 작업 통계(N-03: 2분 안, N-04: 성공률)", """
        SELECT robot_id AS 로봇, COUNT(*) AS 작업, SUM(status = '완료') AS 완료,
               ROUND(AVG(CASE WHEN status = '완료' THEN seconds END), 1) AS 평균초,
               ROUND(100 * SUM(status = '완료') / SUM(status IN ('완료', '실패')), 0) AS 성공률,
               SUM(seconds > 120) AS 2분넘음
          FROM study_py_task GROUP BY robot_id ORDER BY robot_id""")
    show("지금 위치와 가장 가까운 장소(F-07)", """
        SELECT n.robot_id AS 로봇, n.x, n.y,
               (SELECT p.name FROM study_py_place p
                 ORDER BY POW(p.x - n.x, 2) + POW(p.y - n.y, 2) LIMIT 1) AS 가까운곳
          FROM study_py_robot_now n ORDER BY n.robot_id""")
    show("위치 기록 줄 수와 지금 위치 줄 수", """
        SELECT (SELECT COUNT(*) FROM study_py_pos_log) AS 기록, (SELECT COUNT(*) FROM study_py_robot_now) AS 지금""")
    cur.execute("EXPLAIN SELECT * FROM study_py_pos_log WHERE robot_id = 'amr1' ORDER BY logged_at DESC LIMIT 10")
    plan = cur.fetchone()
    print(f"\n[위치 기록 읽기 계획] 쓰는 색인(key): {plan[5]}  (28_physical.sql의 INDEX idx_robot_time)")
