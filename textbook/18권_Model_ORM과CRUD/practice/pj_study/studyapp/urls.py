from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('list/', views.list, name='list'),                              # 4 실습 35 목록
    path('detail/<int:id>/', views.detail, name='detail'),               # 4 실습 36 상세
    path('write/', views.write, name='write'),                           # 4 실습 37 등록 폼
    path('write/write_ok/', views.write_ok, name='write_ok'),            #           등록 처리
    path('update/<int:id>/', views.update, name='update'),               # 4 실습 38 수정 폼
    path('update/update_ok/<int:id>/', views.update_ok, name='update_ok'),  #        수정 처리
    path('delete/<int:id>/', views.delete, name='delete'),               # 4 실습 39 삭제
]
