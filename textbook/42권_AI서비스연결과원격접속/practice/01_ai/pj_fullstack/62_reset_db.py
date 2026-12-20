# 42권 · 9 실습 62 (41권 9 실습 52와 같음) 연습용 표 study_py_reboard를 처음 19개 글로 되돌리기 (40권 9 실습 45와 같은 일)
# 화면에서 글을 쓰고 지우다가 처음 상태로 돌아가고 싶을 때도 실행합니다. 다른 표는 건드리지 않습니다.
from pathlib import Path

import pymysql
from dotenv import dotenv_values

HERE = Path(__file__).parent
env = dotenv_values(HERE / "fs1_boardback" / ".env")
conn = pymysql.connect(host=env["DB_HOST"], port=int(env["DB_PORT"]), user=env["DB_USER"],
                       password=env["DB_PASS"], database=env["DB_NAME"], charset="utf8mb4")
sql = (HERE / "study_py_reboard.sql").read_text(encoding="utf-8")
sql = "\n".join(line for line in sql.splitlines() if not line.startswith("--"))
with conn:
    cur = conn.cursor()
    for body in [s.strip() for s in sql.split(";") if s.strip()]:
        cur.execute(body)
    conn.commit()
    cur.execute("SELECT idx, name, subject FROM study_py_reboard ORDER BY idx DESC LIMIT 3")
    print("study_py_reboard를 처음 상태로 되돌렸습니다.")
    cur.execute("SELECT COUNT(*) FROM study_py_reboard")
    print("글 수:", cur.fetchone()[0])
    cur.execute("SELECT idx, name, subject FROM study_py_reboard ORDER BY idx DESC LIMIT 3")
    print("최근 글 3개:", cur.fetchall())
