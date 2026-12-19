# 36권 · Windows와 Ubuntu에서 같은 파일을 실행해 보기
import os
import platform
import sys

print("운영체제:", platform.system(), "| 파이썬", sys.version.split()[0])
print("경로 구분 문자:", os.sep, "| 줄 끝 문자:", repr(os.linesep), "| CPU:", os.cpu_count())
