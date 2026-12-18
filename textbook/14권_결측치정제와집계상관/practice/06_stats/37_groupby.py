# 14권 · 3 실습 37 그룹별 집계: SQL의 group by를 Pandas로
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "data.csv")

print("운동 시간별 행 수 value_counts()")
print(df["Duration"].value_counts().head(5))
print()

print("운동 시간별 Calories 행 수·평균·최댓값")
g = df.groupby("Duration")["Calories"].agg(["count", "mean", "max"]).round(1)
print(g.loc[[30, 45, 60]])
print()

# 08권의 group by를 같은 데이터로 비교합니다 (emp는 읽기만 합니다)
from db_config import connect
con = connect()
cur = con.cursor()
cur.execute("select deptno, count(*), round(avg(sal), 1) from emp group by deptno order by deptno")
print("SQL group by:", cur.fetchall())
cur.execute("select deptno, sal from emp")
emp = pd.DataFrame(cur.fetchall(), columns=["deptno", "sal"])
con.close()
emp["sal"] = emp["sal"].astype(float)
print("Pandas groupby:")
print(emp.groupby("deptno")["sal"].agg(["count", "mean"]).round(1))
