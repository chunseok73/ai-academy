# 17권 · 4 실습 28 빈칸 완성: Django 템플릿 문법만 따로 연습하기
# 프로젝트 없이 Django의 템플릿 엔진만 켜서 실행합니다.
import django
from django.conf import settings

settings.configure(TEMPLATES=[{"BACKEND": "django.template.backends.django.DjangoTemplates"}])
django.setup()
from django.template import Context, Template

context = {
    "title": "주소록",
    "addresses": [
        {"name": "홍길동", "addr": "서울시"},
        {"name": "이순신", "addr": "부산시"},
        {"name": "유관순", "addr": "광주시"},
    ],
}
t = Template("""<h2>title</h2>
<p>모두 ?명</p>
<ol>
{% for a in addresses %}<li>{{a.name}}{% if a.addr == '서울시' %} (서울){% endif %}</li>
{% endfor %}</ol>""")
# 빈칸 1: 첫 줄의 title이 context의 title 값(주소록)으로 바뀌게
# 빈칸 2: ?가 addresses의 개수(length 필터)로 바뀌게
# 빈칸 3: li 앞에 번호(forloop.counter)와 ". "이 붙게 → 1. 홍길동 (서울)
print(t.render(Context(context)))
