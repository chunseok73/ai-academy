from django.contrib import admin
from .models import Address

admin.site.register(Address)        # 관리자 화면(/admin/)에서 Address를 다룰 수 있게 등록
