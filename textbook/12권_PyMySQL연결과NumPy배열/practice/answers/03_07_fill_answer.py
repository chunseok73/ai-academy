# 12권 · 3 실습 7 해답
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "01_pymysql"))   # db_config.py가 있는 폴더
from db_config import connect, TABLE

con = connect()
cur = con.cursor()


def find_by_no(no):
    sql = f"select no, name from {TABLE} where no = %s"
    cur.execute(sql, (no,))     # 값이 하나여도 튜플: (no,)
    row = cur.fetchone()        # 없으면 None
    if row is None:
        print(no, "번: 없음")
    else:
        print(no, "번:", row[1])


find_by_no(40)
find_by_no(20)

cur.close()
con.close()
