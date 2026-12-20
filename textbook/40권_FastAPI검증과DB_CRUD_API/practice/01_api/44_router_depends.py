# 40권 · 9 실습 44 APIRouter와 Depends (수업 10/20 routes.py의 router, database.py의 get_db)
from fastapi import APIRouter, Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient

REAL = {1: {"idx": 1, "name": "홍길동", "subject": "제목1"}, 2: {"idx": 2, "name": "이순신", "subject": "제목2"}}


def get_store():
    """요청마다 불리는 의존성: 연결을 열어 넘겨주고(yield), 응답이 끝나면 닫는다 (수업의 get_db 모양)"""
    print("   [get_store] 저장소 열기")
    try:
        yield REAL
    finally:
        print("   [get_store] 저장소 닫기")


router = APIRouter(prefix="/reboards", tags=["Reboard"])  # 이 라우터의 주소는 모두 /reboards로 시작


@router.get("")
def list_reboards(store: dict = Depends(get_store)):  # FastAPI가 get_store()를 불러 store에 넣어 줌
    print("   [list_reboards] 실행")
    return list(store.values())


@router.get("/{idx}")
def get_reboard(idx: int, store: dict = Depends(get_store)):
    if idx not in store:
        raise HTTPException(status_code=404, detail=f"Reboard {idx} not found")
    return store[idx]


app = FastAPI(title="9 실습 44")
app.include_router(router)  # 라우터를 앱에 붙임 (파일이 여러 개여도 main.py에서 모음)


@app.get("/health", tags=["기타"])
def health():
    return {"ok": True}


def show(r, label=None):
    """응답 한 줄 요약: 목록은 번호만, 422는 (위치, 메시지)만"""
    try:
        body = r.json()
    except ValueError:
        body = r.text or "(본문 없음)"
    if isinstance(body, list):
        body = [x.get("idx", x.get("id")) for x in body]
    elif r.status_code == 422 and isinstance(body, dict):
        body = [(".".join(map(str, e["loc"])), e["msg"]) for e in body["detail"]]
    print(f"{label or r.request.method + ' ' + str(r.request.url).replace('http://testserver', '')} -> {r.status_code} {body}")


if __name__ == "__main__":
    c = TestClient(app)
    print("(1) 요청 하나의 순서")
    show(c.get("/reboards"))
    print("(2) 끝에 / 를 붙이면")
    r = c.get("/reboards/", follow_redirects=False)
    print(f"GET /reboards/ -> {r.status_code} location={r.headers.get('location')}")
    print("(3) 문서(OpenAPI)에 등록된 경로와 태그")
    for path, ops in app.openapi()["paths"].items():
        for method, op in ops.items():
            print(f"   {method.upper():4} {path:18} tags={op.get('tags')}")
    print("(4) 시험할 때 의존성 바꿔 끼우기")
    app.dependency_overrides[get_store] = lambda: {7: {"idx": 7, "name": "시험용", "subject": "가짜 저장소"}}
    show(c.get("/reboards"))
    show(c.get("/reboards/1"))
    app.dependency_overrides.clear()
