from django.contrib.auth.hashers import check_password, make_password
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.utils import timezone

from .models import Address, Member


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


# ---------------- 4-7 회원가입·로그인·세션 ----------------
def join(request):                                          # 4 실습 44: 가입 폼
    return render(request, 'join.html', {'form': {}})


def join_ok(request):                                       # 4 실습 44: 가입 처리
    if request.method != 'POST':
        return HttpResponseRedirect(reverse('join'))
    form = {k: request.POST.get(k, '').strip() for k in ('email', 'name', 'pwd', 'phone')}
    error = ''
    if not (form['email'] and form['name'] and form['pwd']):
        error = '이메일, 이름, 비밀번호는 꼭 넣어야 합니다'
    elif Member.objects.filter(email=form['email']).exists():
        error = '이미 가입한 이메일입니다'
    if error:                                               # 폼을 다시 보여 주며 입력값을 채워 둠
        form['pwd'] = ''                                    # 비밀번호는 다시 보여 주지 않음
        return render(request, 'join.html', {'form': form, 'error': error})
    Member(email=form['email'], name=form['name'], phone=form['phone'],
           pwd=make_password(form['pwd'])).save()           # 비밀번호는 암호화해서 저장
    return HttpResponseRedirect(reverse('login'))           # 가입 뒤 로그인 화면으로


def login(request):                                         # 4 실습 45: 로그인 폼
    return render(request, 'login.html')


def login_ok(request):                                      # 4 실습 45: 로그인 처리
    if request.method != 'POST':
        return HttpResponseRedirect(reverse('login'))
    email = request.POST.get('email', '').strip()
    pwd = request.POST.get('pwd', '')
    member = Member.objects.filter(email=email).first()     # 없으면 None
    if member is None:
        result = 0                                          # 수업과 같은 번호: 0 아이디 없음
    elif not check_password(pwd, member.pwd):
        result = 1                                          # 1 비밀번호 틀림
    else:
        result = 2                                          # 2 로그인 성공
        request.session['login_ok_user'] = member.email     # 세션에 "로그인했음"을 적어 둠
        request.session['login_name'] = member.name
    return render(request, 'login_ok.html', {'result': result})


def logout(request):                                        # 4 실습 46: 로그아웃
    request.session.flush()                                 # 서버의 세션을 지우고 쿠키도 새로
    return HttpResponseRedirect(reverse('index'))


def mypage(request):                                        # 4 실습 47: 로그인한 사람만
    email = request.session.get('login_ok_user')
    if not email:                                           # 로그인 안 했으면 로그인 화면으로
        return HttpResponseRedirect(reverse('login'))
    member = get_object_or_404(Member, email=email)
    return render(request, 'mypage.html', {'member': member})
