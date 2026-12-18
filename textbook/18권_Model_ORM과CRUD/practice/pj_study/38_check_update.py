# 18권 · 4 실습 38 수정: 폼에 원래 값 → POST → 저장
import re
from study_client import client, names, show

html = client.get("/studyapp/update/2/").content.decode("utf-8")
print("수정 폼의 원래 값:", re.findall(r'name="(name|addr)" size="20" value="([^"]*)"', html))
show("/studyapp/update/update_ok/2/", "post", {"name": "김유신", "addr": "경주시"}, body=False)
print("수정 후 2번:", names()[1])
