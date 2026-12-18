from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.utils import timezone

from .models import Address


def index(request):
    return render(request, 'index.html')


def list(request):                                          # 4 실습 35: 목록 (R)
    addresses = Address.objects.all().order_by('-id')       # 최근에 넣은 것부터
    return render(request, 'list.html', {'addresses': addresses})


def detail(request, id):                                    # 4 실습 36: 상세 (R)
    address = get_object_or_404(Address, id=id)             # 없으면 404
    return render(request, 'detail.html', {'address': address})


def write(request):                                         # 4 실습 37: 등록 폼
    return render(request, 'write.html')


def write_ok(request):                                      # 4 실습 37: 등록 처리 (C)
    if request.method != 'POST':
        return HttpResponseRedirect(reverse('write'))
    name = request.POST.get('name', '').strip()
    addr = request.POST.get('addr', '').strip()
    if name and addr:
        Address(name=name, addr=addr, rdate=timezone.now()).save()
    return HttpResponseRedirect(reverse('list'))            # 저장 후 목록으로 (302)


def update(request, id):                                    # 4 실습 38: 수정 폼
    address = get_object_or_404(Address, id=id)
    return render(request, 'update.html', {'address': address})


def update_ok(request, id):                                 # 4 실습 38: 수정 처리 (U)
    address = get_object_or_404(Address, id=id)
    if request.method == 'POST':
        address.name = request.POST.get('name', address.name).strip()
        address.addr = request.POST.get('addr', address.addr).strip()
        address.rdate = timezone.now()
        address.save()
    return HttpResponseRedirect(reverse('list'))


def delete(request, id):                                    # 4 실습 39: 삭제 (D)
    address = get_object_or_404(Address, id=id)
    if request.method == 'POST':                            # 버튼(POST)으로만 지움
        address.delete()
    return HttpResponseRedirect(reverse('list'))
