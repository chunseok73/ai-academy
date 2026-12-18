# 12권 · 3 실습 7 빈칸 완성: 번호로 한 사람을 찾는 함수를 완성하세요.
from db_config import connect, TABLE

con = connect()
cur = con.cursor()


def find_by_no(no):
    sql = f"select no, name from {TABLE} where no = %s"
    cur.execute(sql, None)      # 빈칸 1: None 대신 %s에 넣을 값을 튜플로
    row = None                  # 빈칸 2: 결과에서 한 행을 꺼내기
    if row is None:
        print(no, "번: 없음")
    else:
        print(no, "번:", row[1])


find_by_no(40)
find_by_no(20)

cur.close()
con.close()
