# 4 실습 61 해답: studyapp/views.py 맨 아래에 붙이는 함수
from django.http import JsonResponse

from studyapp.models import Address      # views.py 안에서는 이미 있는 import


def api_region(request):
    addr = request.GET.get('addr', '').strip()
    names = [a.name for a in Address.objects.filter(addr=addr).order_by('id')]
    return JsonResponse({'addr': addr, 'count': len(names), 'names': names})
