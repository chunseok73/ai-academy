# 19권 · 4 실습 51 해답: 올릴 수 있는 파일인지 검사하기 (Django 없이)
import os

ALLOWED = ['.jpg', '.jpeg', '.png', '.gif', '.pdf', '.txt', '.csv', '.xlsx', '.zip']
MAX_MB = 5


def check_upload(name, size):
    ext = os.path.splitext(name)[1].lower()
    if ext not in ALLOWED:
        return '허용하지 않는 확장자: ' + ext
    if size > MAX_MB * 1024 * 1024:
        return '너무 큼'
    return '올릴 수 있음'


for name, size in [('보고서.XLSX', 20_000), ('사진.jpeg', 6_000_000), ('run.exe', 100), ('메모.txt', 5 * 1024 * 1024)]:
    print(f"{name} ({size:,}바이트) → {check_upload(name, size)}")
