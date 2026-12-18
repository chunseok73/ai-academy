# 실행 환경에 따라 출력값이 달라집니다.
import sys
from pathlib import Path

print("Python 버전:", sys.version.split()[0])
print("실행기:", sys.executable)
print("현재 작업 폴더:", Path.cwd())
print("현재 파일:", Path(__file__).resolve())
