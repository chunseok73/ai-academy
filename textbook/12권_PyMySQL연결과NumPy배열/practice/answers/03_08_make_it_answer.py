# 12권 · 3 실습 8 해답
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "01_pymysql"))
from db_config import connect

con = connect()
cur = con.cursor()

cur.execute("drop table if exists study_py_score")
cur.execute("""create table study_py_score (
    name varchar(10) primary key,
    score int not null
)""")
for name, score in [("민수", 88), ("철수", 95), ("영희", 72), ("지영", 64)]:
    cur.execute("insert into study_py_score values (%s, %s)", (name, score))
con.commit()

cur.execute("select name, score from study_py_score where score >= %s order by score desc", (80,))
for name, score in cur.fetchall():
    print(name, score)

cur.close()
con.close()
