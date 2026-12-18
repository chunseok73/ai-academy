# 12권 · 3 실습 4 commit을 빠뜨리면: 다른 연결에서는 바뀐 값이 보이지 않습니다.
from db_config import connect, TABLE

con1 = connect()
cur1 = con1.cursor()
cur1.execute(f"update {TABLE} set name = %s where no = %s", ("김유신", 10))
cur1.execute(f"select name from {TABLE} where no = 10")
print("연결1에서 본 10번:", cur1.fetchone()[0])

con2 = connect()
cur2 = con2.cursor()
cur2.execute(f"select name from {TABLE} where no = 10")
print("연결2에서 본 10번:", cur2.fetchone()[0])
con2.close()

con1.close()                  # commit 없이 닫으면 바꾼 내용은 취소됩니다

con3 = connect()
cur3 = con3.cursor()
cur3.execute(f"select name from {TABLE} where no = 10")
print("연결1을 닫은 뒤 10번:", cur3.fetchone()[0])
con3.close()
