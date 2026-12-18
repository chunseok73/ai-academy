# 12권 · 3 실습 1 일부러 만든 오류: 비밀번호 철자가 틀렸습니다.
import pymysql

try:
    con = pymysql.connect(host="127.0.0.1", port=3306, database="python_schema",
                          user="scott", password="tigre", charset="utf8mb4")
    print("연결 성공")
    con.close()
except pymysql.Error as e:
    print("연결 실패:", e)
    print("오류 종류:", type(e).__name__)
