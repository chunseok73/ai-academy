from django.conf import settings
from django.shortcuts import render

API_KEY = "sk-practice-only-0000000000"   # AI가 "날씨 기능"을 넣으며 키를 코드에 바로 적음


def index(request):
    # AI가 제목을 바꾸면서 화면 글자도 바꿈
    return render(request, "hello/index.html", {"deploy": settings.DEPLOY, "max_mb": settings.MAX_UPLOAD_MB,
                                                "title": "우리팀 사이트"})


def boom(request):
    return 1 / 0
