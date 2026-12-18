# 17권 · 4 실습 28 해답: Django 템플릿 문법만 따로 연습하기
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
t = Template("""<h2>{{title}}</h2>
<p>모두 {{addresses|length}}명</p>
<ol>
{% for a in addresses %}<li>{{forloop.counter}}. {{a.name}}{% if a.addr == '서울시' %} (서울){% endif %}</li>
{% endfor %}</ol>""")
print(t.render(Context(context)))
