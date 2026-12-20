# 42권 · 41권과 같음 · 40권 9 실습 47 요청과 응답의 모양 (수업 10/20 schemas.py, 9 실습 42, 43)
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


# 칸 길이를 표(VARCHAR)와 맞춤 -> 너무 길면 DB 오류(500) 대신 422
class ReboardBase(BaseModel):
    name: str = Field(..., max_length=20)
    subject: str = Field(..., max_length=40)
    content: str = Field(..., max_length=50)


class ReboardCreate(ReboardBase):
    pass


class ReboardUpdate(ReboardBase):
    pass


class ReboardResponse(ReboardBase):
    model_config = ConfigDict(from_attributes=True)  # dict가 아닌 ORM 객체의 속성(row.name)에서도 읽기

    idx: int
    regdate: Optional[datetime] = None
