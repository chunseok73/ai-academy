# 42권 · 41권과 같음 · 40권 9 실습 46 ORM 모델: 파이썬 클래스 하나 = DB 표 하나 (수업 10/20 models.py)
from sqlalchemy import TIMESTAMP, BigInteger, Column, String, func

from .database import Base


class Reboard(Base):
    __tablename__ = "study_py_reboard"  # 수업은 reboard. 교재는 연습용 이름

    idx = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(20))
    subject = Column(String(40))
    content = Column(String(50))
    # 등록일: 만들 때 DB가 지금 시각을 넣음 (수정할 때는 그대로)
    regdate = Column(TIMESTAMP, nullable=False, server_default=func.current_timestamp())

    def __repr__(self):
        return f"<Reboard {self.idx} {self.name} {self.subject}>"
