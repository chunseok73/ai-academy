# 20권 · 4 실습 61 내가 만든 지역 상세 JSON 확인하기
# views.py·urls.py를 고친 뒤 이 파일을 실행합니다.
from study_client import show

want = {
    "서울시": {"addr": "서울시", "count": 4, "names": ["홍길동", "김유신", "강감찬", "안중근"]},
    "제주시": {"addr": "제주시", "count": 0, "names": []},
}
ok = True
for addr, expect in want.items():
    r = show("/studyapp/api/region/?addr=" + addr, body=False)
    got = r.json() if r.status_code == 200 and r.headers["Content-Type"] == "application/json" else None
    print("   ", got)
    ok = ok and got == expect
print("성공" if ok else "아직: 상태 코드 200, JSON이 {'addr': ..., 'count': ..., 'names': [...]} 모양이어야 합니다")
