from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload, name='upload'),                                   # 4 실습 49 올리기 폼
    path('upload_ok/', views.upload_ok, name='upload_ok'),                   #           올리기 처리
    path('detail/<int:id>/', views.upload_detail, name='upload_detail'),     #           올린 결과
    path('list/', views.upload_list, name='upload_list'),                    # 4 실습 50 목록
    path('delete/<int:id>/', views.upload_delete, name='upload_delete'),     #           삭제
]
