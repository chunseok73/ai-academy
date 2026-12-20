# 11 실습 30 · 관제 화면이 받을 JSON 만들기: DB를 읽어 screen_data.json으로 저장
# 진짜 프로젝트에서는 FastAPI가 이 JSON을 GET /screen 같은 주소로 돌려주고, 화면(control.html)이 받아 그립니다.
import json
from decimal import Decimal
from pathlib import Path

from db_conf import connect

SQL = {
    "orders": """SELECT o.order_id AS id, TIME_FORMAT(o.ordered_at, '%H:%i') AS at, i.name AS item, o.qty,
                        COALESCE(t.status, '배정 전') AS status
                   FROM study_py_orders o JOIN study_py_item i USING (item_id)
                   LEFT JOIN study_py_task t USING (order_id) ORDER BY o.ordered_at""",
    "places": "SELECT place_id AS id, name, x, y FROM study_py_place ORDER BY place_id",
    "robots": "SELECT robot_id AS id, x, y FROM study_py_robot_now ORDER BY robot_id",
    "stats": """SELECT COUNT(*) AS tasks, SUM(status = '완료') AS done,
                       ROUND(AVG(CASE WHEN status = '완료' THEN seconds END), 1) AS avg_sec,
                       ROUND(100 * SUM(status = '완료') / SUM(status IN ('완료', '실패')), 0) AS success
                  FROM study_py_task""",
}


def plain(v):
    if isinstance(v, Decimal):                      # DB의 DECIMAL -> JSON에 쓸 수 있는 수
        return int(v) if v == v.to_integral_value() else float(v)
    return v


con = connect()
data = {}
with con:
    cur = con.cursor()
    for key, sql in SQL.items():
        cur.execute(sql)
        names = [d[0] for d in cur.description]
        data[key] = [{n: plain(v) for n, v in zip(names, row)} for row in cur.fetchall()]
data["stats"] = data["stats"][0]
out = Path(__file__).with_name("screen_data.json")
out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{out.name} 저장: 주문 {len(data['orders'])}건, 장소 {len(data['places'])}곳, 로봇 {len(data['robots'])}대")
print("통계:", data["stats"])
print("화면 부분 -> 데이터 -> 표")
for part, key, tables in [("주문 목록", "orders", "orders, item, task"), ("위치 지도", "places + robots", "place, robot_now"),
                          ("작업 통계", "stats", "task"), ("비상 정지", "(POST /estop, DB 아님)", "-")]:
    print(f"  {part:6} <- {key:22} <- {tables}")
