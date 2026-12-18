# 12권 · 3 실습 5 이름으로 찾기: 값은 %s 자리표시자로 넘깁니다.
from db_config import connect, TABLE

con = connect()
cur = con.cursor()
sql = f"select no, name from {TABLE} where name like %s order by no"


def search(keyword):
    cur.execute(sql, (f"%{keyword}%",))
    rows = cur.fetchall()
    print(f"[{keyword}] 검색 {len(rows)}건:", rows)


search("유")
search("홍길")
search("' or '1'='1")

cur.close()
con.close()
