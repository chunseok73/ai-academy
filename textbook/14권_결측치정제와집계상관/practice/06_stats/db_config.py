# 12권과 같은 연결 설정입니다. 14권에서는 3 실습 37이 import해서 씁니다.
import pymysql

HOST = "127.0.0.1"
PORT = 3306
DATABASE = "python_schema"
USER = "scott"
PASSWORD = "tiger"
TABLE = "study_py_member"   # 이 권의 실습 테이블 (수업의 jdbct와 같은 모양)


def connect():
    """MariaDB 연결을 만들어 돌려줍니다."""
    return pymysql.connect(host=HOST, port=PORT, database=DATABASE,
                           user=USER, password=PASSWORD, charset="utf8mb4")
