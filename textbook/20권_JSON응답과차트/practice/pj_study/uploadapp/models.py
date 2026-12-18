from django.db import models


class Upload(models.Model):                                   # 4 실습 48 (수업 09/01)
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='uploads/%Y/%m/%d/', max_length=255)   # 파일은 media/uploads/연/월/일/ 에
    orgfile = models.CharField(max_length=255)                # 사용자가 올린 원래 파일 이름
    filesize = models.IntegerField(default=0)                 # 바이트 수
    rdate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.id} {self.title} ({self.orgfile})"
