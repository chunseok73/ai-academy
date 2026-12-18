# 12권 · 3 실습 4 수정과 삭제: 바꾼 뒤 commit해야 저장됩니다.
from db_config import connect, TABLE


def show(cur, title):
    cur.execute(f"select no, name from {TABLE} order by no")
    print(title, cur.fetchall())


con = connect()
cur = con.cursor()
show(cur, "처음   :")

cur.execute(f"update {TABLE} set name = %s where no = %s", ("을지문덕", 30))
print("30번 수정 rowcount =", cur.rowcount)
cur.execute(f"delete from {TABLE} where no = %s", (20,))
print("20번 삭제 rowcount =", cur.rowcount)
cur.execute(f"delete from {TABLE} where no = %s", (99,))
print("99번 삭제 rowcount =", cur.rowcount)
con.commit()
show(cur, "commit 뒤:")

cur.close()
con.close()
