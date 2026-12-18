# 19권 · 4 실습 50 목록과 삭제: 파일도 함께 지우기
from pathlib import Path
from django.core.files.uploadedfile import SimpleUploadedFile
from study_client import client, show
import orm_setup
from django.conf import settings
from uploadapp.models import Upload

orm_setup.reset_uploads()                                  # 4 실습 49와 같은 두 파일로 시작
DATA = Path(__file__).parent.parent / "data"
for title, name in [("인사말", "hello.txt"), ("주소록", "주소록.csv")]:
    client.post("/uploadapp/upload_ok/", {"title": title, "file": SimpleUploadedFile(name, (DATA / name).read_bytes())})

files = lambda: sorted(p.name for p in (settings.MEDIA_ROOT / "uploads").rglob("*") if p.is_file())
print("목록:", [str(u) for u in Upload.objects.order_by("-id")])
print("폴더:", files())
show("/uploadapp/delete/1/", body=False)
print("GET 뒤:", Upload.objects.count(), "행,", files())
show("/uploadapp/delete/1/", "post", body=False)
print("POST 뒤:", Upload.objects.count(), "행,", files())
show("/uploadapp/delete/1/", "post", body=False)
