# 12권 · 3 실습 2 테이블 만들기와 행 추가: 실행할 때마다 테이블을 처음 상태로 다시 만듭니다.
from db_config import connect, TABLE

con = connect()
cur = con.cursor()

cur.execute(f"drop table if exists {TABLE}")
cur.execute(f"""create table {TABLE} (
    no int primary key,
    name varchar(10) not null,
    rdate datetime default now()
)""")
print(TABLE, "테이블을 만들었습니다.")

sql = f"insert into {TABLE} (no, name) values (%s, %s)"
for no, name in [(10, "홍길동"), (20, "이순신"), (30, "강감찬"), (40, "유관순")]:
    cur.execute(sql, (no, name))
    print(no, name, "추가 / rowcount =", cur.rowcount)
con.commit()
print("commit 완료")

cur.close()
con.close()
