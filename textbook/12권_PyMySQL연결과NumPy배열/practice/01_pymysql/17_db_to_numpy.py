# 12권 · 미리보기 DB 결과를 NumPy 배열로: 실습 8 해답을 먼저 실행해 study_py_score를 만들어 두세요.
import numpy as np
import pymysql
from db_config import connect

con = connect()
cur = con.cursor()
try:
    cur.execute("select name, score from study_py_score order by score desc")
except pymysql.Error as e:
    print("study_py_score 테이블이 없습니다. 실습 8 해답을 먼저 실행하세요.", e)
else:
    rows = cur.fetchall()
    names = np.array([row[0] for row in rows])
    scores = np.array([row[1] for row in rows])
    print("이름:", names)
    print("점수:", scores, scores.dtype)
    print("평균:", scores.mean(), "/ 최고:", scores.max())
    print("평균 이상:", names[scores >= scores.mean()])
finally:
    cur.close()
    con.close()
