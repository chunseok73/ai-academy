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
    path('join/', views.join, name='join'),                              # 4 실습 44 회원가입 폼
    path('join/join_ok/', views.join_ok, name='join_ok'),                #           가입 처리
    path('login/', views.login, name='login'),                           # 4 실습 45 로그인 폼
    path('login/login_ok/', views.login_ok, name='login_ok'),            #           로그인 처리
    path('logout/', views.logout, name='logout'),                        # 4 실습 46 로그아웃
    path('mypage/', views.mypage, name='mypage'),                        # 4 실습 47 내 정보
    path('api/addresses/', views.api_addresses, name='api_addresses'),   # 4 실습 53 주소록 JSON
    path('address_ajax/', views.address_ajax, name='address_ajax'),      # 4 실습 54 fetch로 그리는 목록
    path('check_email/', views.check_email, name='check_email'),         # 4 실습 55 이메일 중복확인 JSON
    path('chart/', views.chart, name='chart'),                           # 4 실습 58 차트 화면
    path('chart/chart_data/', views.chart_data, name='chart_data'),      # 4 실습 57 지역별 인원 JSON
    path('chart/chart_data2/', views.chart_data2, name='chart_data2'),   # 4 실습 59 날짜별 등록 JSON
]
