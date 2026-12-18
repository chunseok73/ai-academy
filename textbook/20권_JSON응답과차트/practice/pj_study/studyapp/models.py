from django.db import models


class Address(models.Model):                       # 테이블 이름: studyapp_address (18권)
    name = models.CharField(max_length=200)        # varchar(200)
    addr = models.TextField()                      # text
    rdate = models.DateTimeField()                 # datetime

    def __str__(self):                             # print나 shell에서 보일 모양
        return f"{self.id} {self.name} ({self.addr})"


class Member(models.Model):                        # 4 실습 42: 회원 (수업 08/28)
    email = models.EmailField(max_length=254, primary_key=True)   # 이메일이 곧 아이디(기본 키)
    name = models.CharField(max_length=30)
    pwd = models.CharField(max_length=128)         # 암호화한 비밀번호가 들어갈 만큼 넉넉하게
    phone = models.CharField(max_length=20)
    rdate = models.DateTimeField(auto_now_add=True)    # 처음 저장할 때 지금 시각이 자동으로
    udate = models.DateTimeField(auto_now=True)        # 저장할 때마다 지금 시각이 자동으로

    def __str__(self):
        return f"{self.name} ({self.email})"
