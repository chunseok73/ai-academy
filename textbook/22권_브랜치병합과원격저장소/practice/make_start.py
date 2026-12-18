# 22권 · 연습 저장소로 쓸 폴더 만들기 (21권과 같은 파일)
# 사용법: 저장소를 만들 곳에서  py (이 파일 경로) test-repo
import shutil
import sys
from pathlib import Path

src = Path(__file__).parent / "00_start"
dst = Path(sys.argv[1] if len(sys.argv) > 1 else "test-repo").resolve()
if dst.exists():
    print("이미 있는 폴더입니다:", dst.name)
    sys.exit(1)
shutil.copytree(src, dst)
print(f"{dst.name} 폴더를 만들었습니다:", ", ".join(sorted(p.name for p in dst.iterdir())))
