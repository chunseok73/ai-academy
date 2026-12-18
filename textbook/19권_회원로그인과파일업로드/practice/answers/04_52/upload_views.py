# 4 실습 52 해답: uploadapp/views.py의 upload와 upload_ok를 이렇게 바꿉니다.
# 바뀐 곳은 "# 추가" 줄뿐입니다. 아래 import 두 줄은 해답 확인용이고, views.py에는 이미 있는 내용입니다.
from uploadapp.views import *                              # os, settings, render, reverse, Upload, ALLOWED ...
from uploadapp.views import upload_form


def upload(request):
    if not request.session.get('login_ok_user'):           # 추가: 로그인하지 않았으면
        return HttpResponseRedirect(reverse('login'))       # 추가: 로그인 화면으로
    return upload_form(request)


def upload_ok(request):
    if not request.session.get('login_ok_user'):           # 추가
        return HttpResponseRedirect(reverse('login'))       # 추가
    if request.method != 'POST':
        return HttpResponseRedirect(reverse('upload'))
    title = request.POST.get('title', '').strip()
    f = request.FILES.get('file')
    if not title or f is None:
        return upload_form(request, '제목과 파일을 모두 넣어 주세요')
    ext = os.path.splitext(f.name)[1].lower()
    if ext not in ALLOWED:
        return upload_form(request, '허용하지 않는 확장자입니다: ' + ext)
    if f.size > MAX_SIZE:
        return upload_form(request, f'파일이 너무 큽니다 ({settings.MAX_UPLOAD_MB}MB 이하)')
    row = Upload(title=title, file=f, orgfile=f.name, filesize=f.size)
    row.save()
    return HttpResponseRedirect(reverse('upload_detail', args=[row.id]))
