from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.template import loader

# 4-5(Model)에서 DB로 바꿀 주소록. 지금은 Python 리스트로 둡니다.
ADDRESSES = [
    {'id': 1, 'name': '홍길동', 'addr': '서울시'},
    {'id': 2, 'name': '이순신', 'addr': '부산시'},
    {'id': 3, 'name': '유관순', 'addr': '광주시'},
    {'id': 4, 'name': '세종대왕', 'addr': '대전시'},
]


def hello(request):                                   # 4 실습 19: 글자를 바로 응답
    return HttpResponse("<center><h2>안녕 장고^^</h2></center>")


def index(request):                                   # 4 실습 21: 템플릿 파일로 응답
    template = loader.get_template('index.html')
    return HttpResponse(template.render({}, request))


def template1(request):                               # 4 실습 22: 변수와 for
    template = loader.get_template('template1.html')
    context = {
        'yourname': '길동',
        'addresses': ADDRESSES,
    }
    return HttpResponse(template.render(context, request))


def template2(request):                               # 4 실습 23: if
    context = {
        'x': 1,
        'y': 'tiger',
        'fruits': ['apple', 'orange'],
        'fruits2': ['apple', 'orange'],
    }
    return render(request, 'template2.html', context)  # loader + HttpResponse를 한 줄로


def template3(request):                               # 4 실습 24: for 더 보기
    context = {
        'fruits': ['apple', 'orange', 'melon'],
        'cars': [
            {'brand': '현대', 'model': '그랜저', 'year': '2026'},
            {'brand': '테슬라', 'model': '모델Y', 'year': '2025'},
        ],
        'addresses': ADDRESSES,
        'empty_list': [],
    }
    return render(request, 'template3.html', context)


def address_detail(request, id):                      # 4 실습 25: 주소의 <int:id>가 id로 들어옴
    for address in ADDRESSES:
        if address['id'] == id:
            return render(request, 'address_detail.html', {'address': address})
    raise Http404(f'{id}번 주소가 없습니다')


def search(request):                                  # 4 실습 26: GET 값 읽기
    q = request.GET.get('q', '')
    rows = [a for a in ADDRESSES if q and (q in a['name'] or q in a['addr'])]
    return render(request, 'search.html', {'q': q, 'rows': rows})


def write(request):                                   # 4 실습 26: 입력 폼
    return render(request, 'write.html')


def write_ok(request):                                # 4 실습 26: POST 값 읽기 (아직 저장은 안 함)
    if request.method != 'POST':
        return HttpResponse('POST로만 보낼 수 있습니다', status=405)
    name = request.POST.get('name', '')
    addr = request.POST.get('addr', '')
    return render(request, 'write_ok.html', {'name': name, 'addr': addr})
