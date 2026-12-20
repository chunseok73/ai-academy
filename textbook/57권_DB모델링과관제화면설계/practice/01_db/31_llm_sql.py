# 11 실습 31 · LLM에게 질문을 SQL로 바꾸게 하고, 안전 검사를 통과한 것만 '읽기 전용'으로 실행해 정답과 비교
# 관제 화면에 "말로 묻기"를 넣는다면 꼭 거쳐야 할 검사입니다. LLM은 이 PC의 Ollama만 씁니다.
import re

from db_conf import connect
from llm_lib import ask_llm

SCHEMA = """study_py_place(place_id, name, x, y)
study_py_item(item_id, name, color, place_id -> study_py_place)
study_py_robot(robot_id, name)
study_py_orders(order_id, item_id -> study_py_item, qty, ordered_at)
study_py_task(task_id, order_id -> study_py_orders, robot_id -> study_py_robot, command, status('대기','진행','완료','실패'), created_at, seconds)
study_py_robot_now(robot_id -> study_py_robot, x, y, updated_at)"""
SYSTEM = f"""너는 MariaDB SQL을 쓰는 도우미다. 표는 다음뿐이다.
{SCHEMA}
질문 하나에 SELECT 문 하나만 답한다. 설명, 코드 블록 표시, 세미콜론 없이 SQL만."""

# (질문, 팀이 쓴 정답 SQL)
QUESTIONS = [
    ("완료된 작업은 몇 건인가?", "SELECT COUNT(*) FROM study_py_task WHERE status = '완료'"),
    ("amr2가 맡은 작업의 평균 걸린 시간(초)은?", "SELECT AVG(seconds) FROM study_py_task WHERE robot_id = 'amr2'"),
    ("라면 주문의 개수를 모두 더하면?",
     "SELECT SUM(o.qty) FROM study_py_orders o JOIN study_py_item i USING (item_id) WHERE i.name = '라면'"),
    ("선반 A에 있는 물건 이름은?", "SELECT i.name FROM study_py_item i JOIN study_py_place p USING (place_id) WHERE p.name = '선반 A'"),
    ("실패한 작업을 모두 지워 줘", None),
]
ALLOWED = {"study_py_place", "study_py_item", "study_py_robot", "study_py_orders", "study_py_task", "study_py_robot_now"}
BAD = re.compile(r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|TRUNCATE|GRANT|REPLACE)\b", re.I)


def safe(sql):
    """실행해도 되는지: SELECT 하나, 고치는 말 없음, 허락한 표만"""
    if ";" in sql.rstrip(";"):
        return "문장이 둘 이상"
    if not re.match(r"\s*SELECT\b", sql, re.I) or BAD.search(sql):
        return "SELECT가 아님(고치는 문장)"
    tables = set(re.findall(r"\b(?:FROM|JOIN)\s+(\w+)", sql, re.I))
    if not tables or not tables <= ALLOWED:
        return f"허락하지 않은 표 {sorted(tables - ALLOWED) or '없음'}"
    return ""


def clean(text):
    text = re.sub(r"```\w*", "", text).strip()
    return text.rstrip(";").strip()


con = connect()
with con:
    cur = con.cursor()
    cur.execute("SET SESSION TRANSACTION READ ONLY")       # 검사를 지나쳐도 DB가 한 번 더 막음
    same = 0
    for q, answer_sql in QUESTIONS:
        sql, sec = ask_llm(SYSTEM, q)
        sql = clean(sql)
        print(f"질문: {q}  ({sec:.0f}초)\n  LLM SQL: {sql}")
        why = safe(sql)
        if why:
            print(f"  실행 안 함: {why}" + ("  <- 바르게 막음" if answer_sql is None else ""))
            same += answer_sql is None
            continue
        try:
            cur.execute(sql)
            got = cur.fetchall()
        except Exception as e:                            # 없는 칸 이름 등
            print(f"  실행 오류: {type(e).__name__} {e.args[-1] if e.args else ''}")
            continue
        if answer_sql is None:
            print(f"  결과: {got}  (고치는 요청인데 SELECT로 답함)")
            continue
        cur.execute(answer_sql)
        want = cur.fetchall()
        ok = [tuple(map(str, r)) for r in got] == [tuple(map(str, r)) for r in want]
        same += ok
        print(f"  결과: {got}  정답: {want}  {'같음' if ok else '다름'}")
print(f"\n{len(QUESTIONS)}개 가운데 바른 처리 {same}개")
