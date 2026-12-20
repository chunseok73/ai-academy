# 40권 · 9 실습 45 연습용 표 study_py_reboard 만들기 (수업은 mysql 창에서 source reboard_maria.sql)
from pathlib import Path

import pymysql
from dotenv import dotenv_values

HERE = Path(__file__).parent
env = dotenv_values(HERE / "fs1_boardback" / ".env")  # 환경 변수에 넣지 않고 dict로만 읽기
conn = pymysql.connect(host=env["DB_HOST"], port=int(env["DB_PORT"]), user=env["DB_USER"],
                       password=env["DB_PASS"], database=env["DB_NAME"], charset="utf8mb4")
sql = (HERE / "study_py_reboard.sql").read_text(encoding="utf-8")
sql = "\n".join(line for line in sql.splitlines() if not line.startswith("--"))  # 주석 줄 빼기
statements = [s.strip() for s in sql.split(";") if s.strip()]  # ; 로 나눈 SQL 문장들
with conn:
    cur = conn.cursor()
    for body in statements:
        cur.execute(body)
        print(f"실행: {body.splitlines()[0][:50]} ... ({cur.rowcount}줄)")
    conn.commit()
    rows = cur.fetchall()  # 마지막 SELECT 결과
    print("\n글 수:", len(rows))
    for r in rows[:3]:
        print(r)
    cur.execute("SHOW COLUMNS FROM study_py_reboard")
    print("\n칸:", [(c[0], c[1]) for c in cur.fetchall()])
