import os

from django.conf import settings
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse

from .models import Upload

ALLOWED = ['.jpg', '.jpeg', '.png', '.gif', '.pdf', '.txt', '.csv', '.xlsx', '.zip']
MAX_SIZE = settings.MAX_UPLOAD_MB * 1024 * 1024               # 5MB를 바이트로


def upload_form(request, error=''):
    return render(request, 'upload.html', {'max_mb': settings.MAX_UPLOAD_MB, 'error': error})


def upload(request):                                          # 4 실습 49: 올리기 폼
    return upload_form(request)


def upload_ok(request):                                       # 4 실습 49: 올리기 처리
    if request.method != 'POST':
        return HttpResponseRedirect(reverse('upload'))
    title = request.POST.get('title', '').strip()
    f = request.FILES.get('file')                             # 파일은 request.POST가 아니라 FILES에
    if not title or f is None:
        return upload_form(request, '제목과 파일을 모두 넣어 주세요')
    ext = os.path.splitext(f.name)[1].lower()                 # '보고서.XLSX' → '.xlsx'
    if ext not in ALLOWED:
        return upload_form(request, '허용하지 않는 확장자입니다: ' + ext)
    if f.size > MAX_SIZE:
        return upload_form(request, f'파일이 너무 큽니다 ({settings.MAX_UPLOAD_MB}MB 이하)')
    row = Upload(title=title, file=f, orgfile=f.name, filesize=f.size)
    row.save()                                                # 이때 파일이 media 폴더에 저장됨
    return HttpResponseRedirect(reverse('upload_detail', args=[row.id]))


def upload_detail(request, id):                               # 수업의 upload_ok.html 화면
    row = get_object_or_404(Upload, id=id)
    return render(request, 'upload_detail.html', {'row': row})


def upload_list(request):                                     # 4 실습 50: 목록
    rows = Upload.objects.all().order_by('-id')
    return render(request, 'upload_list.html', {'rows': rows})


def upload_delete(request, id):                               # 4 실습 50: 삭제 (POST로만)
    row = get_object_or_404(Upload, id=id)
    if request.method == 'POST':
        row.file.delete(save=False)                           # 실제 파일 삭제
        row.delete()                                          # DB 행 삭제
    return HttpResponseRedirect(reverse('upload_list'))
