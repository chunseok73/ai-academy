from django.db import models


class Address(models.Model):                       # 테이블 이름: studyapp_address
    name = models.CharField(max_length=200)        # varchar(200)
    addr = models.TextField()                      # text
    rdate = models.DateTimeField()                 # datetime

    def __str__(self):                             # print나 shell에서 보일 모양
        return f"{self.id} {self.name} ({self.addr})"
