# 4 실습 29 해답: studyapp/views.py 맨 아래에 붙이는 함수
from django.shortcuts import render

CARS = [
    {'brand': '현대', 'model': '그랜저', 'year': 2026},
    {'brand': '테슬라', 'model': '모델Y', 'year': 2025},
]


def cars(request):
    return render(request, 'cars.html', {'cars': CARS})
