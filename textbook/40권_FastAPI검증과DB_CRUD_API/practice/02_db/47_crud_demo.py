# 40권 · 9 실습 47 crud.py의 함수를 직접 불러 보기 (서버 없이)
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from fs1_boardback.app import crud, schemas  # noqa: E402
from fs1_boardback.app.database import SessionLocal  # noqa: E402

db = SessionLocal()
try:
    new = crud.insert_reboard(db, schemas.ReboardCreate(name="홍길동", subject="첫 번째 글", content="테스트 글입니다."))
    print("(1) insert ->", new.idx, new.name, new.subject, "/ regdate 있음:", new.regdate is not None)
    idx = new.idx

    print("(2) get    ->", crud.get_reboard(db, idx))
    up = crud.update_reboard(db, idx, schemas.ReboardUpdate(name="이순신", subject="수정된 제목", content="수정된 내용"))
    print("(3) update ->", up, up.content)
    print("(4) 없는 번호 update ->", crud.update_reboard(db, 999, schemas.ReboardUpdate(name="a", subject="b", content="c")))
    print("(5) 이름 검색 이순신 ->", [r.idx for r in crud.get_by_name(db, "이순신")])
    print("(6) 제목 검색 수정 ->", crud.get_by_subject(db, "수정"))
    print("(7) delete ->", crud.delete_reboard(db, idx), "/ 다시 delete ->", crud.delete_reboard(db, idx))
    print("(8) 지운 뒤 get ->", crud.get_reboard(db, idx), "/ 전체", len(crud.get_all_reboards(db)), "개")
finally:
    db.close()
