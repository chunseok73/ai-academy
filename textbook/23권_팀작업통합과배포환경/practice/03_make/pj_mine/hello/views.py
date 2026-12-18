from django.conf import settings
from django.shortcuts import render


def index(request):
    return render(request, "hello/index.html", {"deploy": settings.DEPLOY, "max_mb": settings.MAX_UPLOAD_MB})


def boom(request):
    return 1 / 0     # 일부러 낸 오류: DEBUG에 따라 화면이 어떻게 다른지 보기
