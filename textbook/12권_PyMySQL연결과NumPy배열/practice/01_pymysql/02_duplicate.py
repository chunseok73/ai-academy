# 12권 · 3 실습 2 같은 번호를 또 넣으면: 기본키(no)는 중복될 수 없습니다.
import pymysql
from db_config import connect, TABLE

con = connect()
cur = con.cursor()
try:
    cur.execute(f"insert into {TABLE} (no, name) values (%s, %s)", (10, "홍길동"))
    con.commit()
    print("추가 성공")
except pymysql.Error as e:
    con.rollback()
    print("추가 실패:", type(e).__name__, e)
cur.close()
con.close()
