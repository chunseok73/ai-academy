# 17권 · 4 실습 27 {% static %}이 만드는 주소
from django.template import Context, Template
from study_client import show

r = show("/studyapp/", body=False)
html = r.content.decode("utf-8")
for line in html.splitlines():
    if "static" in line:
        print("  ", line.strip())
t = Template("{% load static %}[{% static 'js/trim.js' %}] [{% static '/js/trim.js' %}]")
print("앞에 / 없이, 있게:", t.render(Context()))
