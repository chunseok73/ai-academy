from django.contrib import admin
from .models import Address, Member

admin.site.register(Address)        # 관리자 화면(/admin/)에서 다룰 수 있게 등록
admin.site.register(Member)
