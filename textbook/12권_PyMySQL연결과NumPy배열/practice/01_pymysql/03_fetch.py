# 12권 · 3 실습 3 조회: fetchall, fetchone, fetchmany의 차이를 봅니다.
from db_config import connect, TABLE

con = connect()
cur = con.cursor()
sql = f"select no, name from {TABLE} order by no"

cur.execute(sql)
rows = cur.fetchall()
print("(1) fetchall:", rows)
print("    전체:", type(rows).__name__, "/ 한 행:", type(rows[0]).__name__)

cur.execute(sql)
print("(2) fetchone으로 한 행씩")
while True:
    row = cur.fetchone()
    if row is None:
        break
    no, name = row
    print("   ", no, name)

cur.execute(sql)
print("(3) fetchmany(3)으로 3행씩")
page = 1
while True:
    rows = cur.fetchmany(3)
    if not rows:
        break
    print(f"    {page}번째 묶음:", rows)
    page += 1

cur.close()
con.close()
