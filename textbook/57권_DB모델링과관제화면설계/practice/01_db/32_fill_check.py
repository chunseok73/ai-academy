# 11 실습 32 확인: 채운 파일의 네 함수를 시험   사용: py 32_fill_check.py [파일]
import importlib.util
import sys
from pathlib import Path

from db_model import MODEL

path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("32_fill_model.py"))
try:
    spec = importlib.util.spec_from_file_location("filled", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
except SyntaxError as e:
    sys.exit(f"아직 채우지 않은 빈칸이 있습니다 (SyntaxError, {e.lineno}번째 줄 근처)")

LOOP = {"a": [("id", "INT", "PK"), ("b_id", "INT", "FK>b.id")], "b": [("id", "INT", "PK"), ("a_id", "INT", "FK>a.id")]}


def raises(f):
    try:
        f()
    except ValueError:
        return True
    return False


def position(order, t):
    return order.index(t)


checks = [
    ("physical('task') == 'study_py_task'", lambda: m.physical("task") == "study_py_task"),
    ("이미 붙은 이름은 그대로", lambda: m.physical("study_py_task") == "study_py_task"),
    ("task의 부모는 orders, robot", lambda: m.parents(MODEL["task"]) == {"orders", "robot"}),
    ("robot_now의 부모는 robot (PK,FK 같이 적은 칸)", lambda: m.parents(MODEL["robot_now"]) == {"robot"}),
    ("만드는 순서: 일곱 표 모두, place가 item보다, orders가 task보다 먼저",
     lambda: (lambda o: len(o) == 7 and position(o, "place") < position(o, "item") < position(o, "orders") < position(o, "task"))(m.create_order(MODEL))),
    ("서로 참조하면 ValueError", lambda: raises(lambda: m.create_order(LOOP))),
    ("CREATE 문에 FOREIGN KEY (item_id) REFERENCES study_py_item(item_id)",
     lambda: "FOREIGN KEY (item_id) REFERENCES study_py_item(item_id)" in m.create_sql("orders", MODEL["orders"])),
    ("CREATE 문의 줄은 쉼표로 이어짐", lambda: m.create_sql("robot", MODEL["robot"]) ==
     "CREATE TABLE study_py_robot (\n  robot_id VARCHAR(10) PRIMARY KEY,\n  name VARCHAR(20)\n)"),
]
ok = 0
for name, f in checks:
    try:
        good = bool(f())
    except Exception as e:  # 계산 중 오류도 틀린 것으로
        good, name = False, f"{name} ({type(e).__name__})"
    ok += good
    print(("통과 " if good else "다시 ") + name)
print(f"{ok}/{len(checks)} 통과")
