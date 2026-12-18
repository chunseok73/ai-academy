# 4 실습 41 해답: studyapp/views.py 맨 아래에 붙이는 함수
from django.db.models import Q
from django.shortcuts import render

from studyapp.models import Address      # views.py 안에서는 from .models import Address (이미 있음)


def search(request):
    q = request.GET.get('q', '').strip()
    rows = Address.objects.none()
    if q:
        rows = Address.objects.filter(Q(name__contains=q) | Q(addr__contains=q)).order_by('id')
    return render(request, 'search.html', {'q': q, 'rows': rows})
