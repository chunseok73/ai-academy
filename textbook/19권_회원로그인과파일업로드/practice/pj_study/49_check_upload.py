# 19권 · 4 실습 49 파일 올리기: 저장 → 결과 화면으로, 잘못된 파일은 폼을 다시
from pathlib import Path
from django.conf import settings
from django.core.files.uploadedfile import SimpleUploadedFile
from study_client import pick, show
import orm_setup
from uploadapp.models import Upload

orm_setup.reset_uploads()                                  # 업로드 0개에서 시작
DATA = Path(__file__).parent.parent / "data"


def up(title, name, content):
    r = show("/uploadapp/upload_ok/", "post", {"title": title, "file": SimpleUploadedFile(name, content)}, body=False)
    if pick(r, "error"):
        print("    안내:", pick(r, "error"))
    return r


up("인사말", "hello.txt", (DATA / "hello.txt").read_bytes())
row = Upload.objects.get(id=1)
print("  DB:", row, "/", row.filesize, "바이트")
print("  저장된 파일:", Path(row.file.path).relative_to(settings.BASE_DIR).as_posix(), "/ 있음:", Path(row.file.path).exists())
print("  주소(url):", row.file.url)
up("실행 파일", "run.exe", b"MZ")
up("큰 파일", "big.txt", b"0" * (5 * 1024 * 1024 + 1))
up("", "a.txt", b"a")
up("주소록", "주소록.csv", (DATA / "주소록.csv").read_bytes())
print("업로드 행 수:", Upload.objects.count())
r = show(row.file.url, body=False)                      # 개발 서버가 /media/ 주소로 파일을 보내 줌
print("  내용:", b"".join(r.streaming_content).decode("utf-8").splitlines()[0], "/ 종류:", r.headers["Content-Type"])
