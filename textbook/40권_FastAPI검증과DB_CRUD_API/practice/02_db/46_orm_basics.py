# 40권 · 9 실습 46 SQLAlchemy ORM으로 표 읽기: 파이썬 식이 SQL로 바뀐다
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))  # 02_db 폴더 (fs1_boardback 패키지를 찾게)
from sqlalchemy import desc, func, select  # noqa: E402

from fs1_boardback.app.database import SessionLocal, engine  # noqa: E402
from fs1_boardback.app.models import Reboard  # noqa: E402


def sql_of(query):
    """세션이 보낼 SQL을 값까지 넣은 글자로 (공부용)"""
    stmt = query.statement if hasattr(query, "statement") else query
    sql = str(stmt.compile(engine, compile_kwargs={"literal_binds": True}))
    return " ".join(sql.split()).replace("%%", "%")  # 줄바꿈과 겹친 칸을 하나로, %% 는 pymysql용 표기


print("(1) 접속 주소:", engine.url.render_as_string(hide_password=True))
db = SessionLocal()
try:
    q = db.query(Reboard).order_by(desc(Reboard.idx))
    print("(2) SQL:", sql_of(q))
    for row in q.limit(3).all():
        print("    ", row, "/ regdate:", type(row.regdate).__name__)

    q = db.query(Reboard).filter(Reboard.name == "이순신")
    print("(3) SQL:", sql_of(q))
    print("     결과:", q.all())

    q = db.query(Reboard).filter(Reboard.subject.like("%제목1%"))
    print("(4) SQL:", sql_of(q))
    print("     결과:", [r.idx for r in q.all()])

    print("(5) 개수:", db.query(func.count(Reboard.idx)).scalar())
    print("(6) 하나:", db.query(Reboard).filter(Reboard.idx == 3).first(), "/ 없는 번호:",
          db.query(Reboard).filter(Reboard.idx == 999).first())

    stmt = select(Reboard).where(Reboard.name == "이순신").order_by(Reboard.idx)  # SQLAlchemy 2 모양
    print("(7) SQL:", sql_of(stmt))
    print("     결과:", db.execute(stmt).scalars().all())
finally:
    db.close()
