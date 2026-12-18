# 20권 · 4 실습 53 JsonResponse: 파이썬 값 → JSON 글자
from study_client import show                    # Django 설정과 주소록 9명 준비
from django.http import JsonResponse

print("(1)", JsonResponse({'name': '홍길동', 'ok': True, 'memo': None}).content.decode())
print("(2)", JsonResponse({'name': '홍길동'}, json_dumps_params={'ensure_ascii': False}).content.decode())
try:
    JsonResponse(['apple', 'orange'])
except TypeError as e:
    print("(3) 리스트를 그냥 넣으면:", e)
print("(4)", JsonResponse(['apple', 'orange'], safe=False).content.decode())
r = show("/studyapp/api/addresses/?q=부산")
print("(5) Content-Type:", r.headers["Content-Type"])
data = r.json()                                  # JSON 글자 → 파이썬 딕셔너리
print("(6) 파이썬으로 풀면:", type(data).__name__, data["count"], [x["name"] for x in data["rows"]],
      type(data["rows"][0]["rdate"]).__name__)
