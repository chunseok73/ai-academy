# 13권 · 3 실습 20 read_sql과 to_sql: SQLAlchemy 엔진으로 DB와 DataFrame을 한 줄에 주고받습니다.
import pandas as pd
import sqlalchemy
from db_config import HOST, PORT, DATABASE, USER, PASSWORD

engine = sqlalchemy.create_engine(
    f"mysql+pymysql://{USER}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}?charset=utf8mb4"
)

print("1. DB → DataFrame (read_sql)")
df = pd.read_sql("select empno, ename, job, sal from emp order by empno", engine)
print(df.head(3))
print()

print("2. DataFrame 다루기: 열 추가와 조건")
df["ename_len"] = df["ename"].apply(len)
high = df[df["sal"] >= 3000]
print(high)
print()

print("3. DataFrame → DB (to_sql): study_py_emp_high 테이블로 저장")
saved = high.to_sql(name="study_py_emp_high", con=engine, if_exists="replace", index=False)
print("저장한 행 수:", saved)
print()

print("4. 저장한 테이블 다시 읽기")
print(pd.read_sql("select * from study_py_emp_high order by empno", engine))

engine.dispose()        # 연결 정리
