# 12권 · 3 실습 5 문자열로 SQL을 이어 붙이면: 입력값이 SQL 문장의 일부가 됩니다. (나쁜 예)
from db_config import connect, TABLE

con = connect()
cur = con.cursor()


def search_unsafe(keyword):
    sql = f"select no, name from {TABLE} where name like '%{keyword}%' order by no"
    print("실행한 SQL:", sql)
    cur.execute(sql)
    rows = cur.fetchall()
    print(f"[{keyword}] 검색 {len(rows)}건:", rows)


search_unsafe("유")
search_unsafe("' or '1'='1")

cur.close()
con.close()
