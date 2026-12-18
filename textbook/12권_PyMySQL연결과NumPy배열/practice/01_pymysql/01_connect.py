# 12권 · 3 실습 1 PyMySQL 연결: MariaDB에 연결했다가 닫습니다.
import pymysql

HOST = "127.0.0.1"          # 내 PC
PORT = 3306                 # MariaDB 기본 포트
DATABASE = "python_schema"
USER = "scott"
PASSWORD = "tiger"

try:
    con = pymysql.connect(host=HOST, port=PORT, database=DATABASE,
                          user=USER, password=PASSWORD, charset="utf8mb4")
    print("(1) 연결 성공")
    print("    서버 버전:", con.get_server_info())
    con.close()
    print("(2) 연결 닫기 성공")
except pymysql.Error as e:
    print("연결 실패:", e)
