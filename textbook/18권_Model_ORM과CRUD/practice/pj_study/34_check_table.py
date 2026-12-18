# 18권 · 4 실습 34 ORM이 만든 테이블을 SQL로 직접 보기 (Python의 sqlite3 모듈)
import sqlite3
from pathlib import Path
import orm_setup                      # 9명으로 되돌림
orm_setup.seed()

con = sqlite3.connect(Path(__file__).parent / "db.sqlite3")
sql = con.execute("SELECT sql FROM sqlite_master WHERE name = 'studyapp_address'").fetchone()[0]
print("(1) CREATE 문:", sql)
print("(2) 앞 3행:")
for row in con.execute("SELECT * FROM studyapp_address ORDER BY id LIMIT 3"):
    print("   ", row)
print("(3) 지역별 인원:", con.execute(
    "SELECT addr, COUNT(*) FROM studyapp_address GROUP BY addr ORDER BY COUNT(*) DESC, addr").fetchall())
con.close()
