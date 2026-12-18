"""
URL configuration for pj_study project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings                   # 추가 (4 실습 48)
from django.conf.urls.static import static         # 추가 (4 실습 48)
from django.contrib import admin
from django.urls import path
from django.urls import include   # 추가

urlpatterns = [
    path('admin/', admin.site.urls),
    path('studyapp/', include('studyapp.urls')),   # 추가: studyapp/ 로 시작하면 앱의 urls.py로
    path('uploadapp/', include('uploadapp.urls')), # 추가: 업로드 앱 (4 실습 48)
]

if settings.DEBUG:    # 개발 서버에서만: /media/... 요청에 올린 파일을 보내 줌 (4 실습 48)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
