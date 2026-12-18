# 13권 · 3 실습 20 DB 조회 결과를 DataFrame으로: 12권의 PyMySQL 조회에 열 이름을 붙입니다.
import pandas as pd
from db_config import connect

con = connect()
cur = con.cursor()
cur.execute("select empno, ename, job, sal, deptno from emp order by empno")
rows = cur.fetchall()
columns = [desc[0] for desc in cur.description]    # 열 이름 목록
cur.close()
con.close()

print("열 이름:", columns)
df = pd.DataFrame(rows, columns=columns)
print(df.head())
print("행 수:", len(df))
print()
print("급여 3000 이상")
print(df[df["sal"] >= 3000])
