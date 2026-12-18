from django.conf import settings
from django.shortcuts import render


def index(request):
    return render(request, "hello/index.html", {"deploy": settings.DEPLOY, "max_mb": settings.MAX_UPLOAD_MB})


def boom(request):
    return 1 / 0     # 일부러 낸 오류: 서버의 오류 기록(Error log)에 무엇이 남는지 보기
