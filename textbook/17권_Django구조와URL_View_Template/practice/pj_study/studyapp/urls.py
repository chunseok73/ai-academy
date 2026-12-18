from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),                          # 4 실습 21
    path('hello/', views.hello, name='hello'),                    # 4 실습 19
    path('template1/', views.template1, name='template1'),        # 4 실습 22
    path('template2/', views.template2, name='template2'),        # 4 실습 23
    path('template3/', views.template3, name='template3'),        # 4 실습 24
    path('address/<int:id>/', views.address_detail, name='address_detail'),   # 4 실습 25
    path('search/', views.search, name='search'),                 # 4 실습 26
    path('write/', views.write, name='write'),                    # 4 실습 26
    path('write/write_ok/', views.write_ok, name='write_ok'),     # 4 실습 26
]
