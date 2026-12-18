# 17권 · 4 실습 20 주소가 어느 View로 가는지 확인하기
from study_client import show
from django.urls import resolve, reverse

for path in ["/studyapp/hello/", "/studyapp/"]:
    match = resolve(path)
    print(path, "→ View:", match.func.__name__, "/ 이름:", match.url_name)
print("reverse('hello') →", reverse("hello"))
print("reverse('address_detail', args=[3]) →", reverse("address_detail", args=[3]))
show("/studyapp/hello/")
show("/studyapp/nothing/", body=False)
r = show("/studyapp/hello", body=False)              # 끝에 / 없이
print("  → Location:", r.headers["Location"])
