# 57권 · .env를 읽어 MariaDB에 접속 (40권 45_setup_db.py와 같은 방법)
from pathlib import Path

import pymysql
from dotenv import dotenv_values

ENV = Path(__file__).with_name(".env")


def connect():
    if not ENV.exists():
        raise SystemExit("먼저 .env.example을 복사해 .env를 만드세요 (copy .env.example .env)")
    env = dotenv_values(ENV)  # 환경 변수에 넣지 않고 dict로만 읽기
    return pymysql.connect(host=env["DB_HOST"], port=int(env["DB_PORT"]), user=env["DB_USER"],
                           password=env["DB_PASS"], database=env["DB_NAME"], charset="utf8mb4", autocommit=False)
