# 05권 · 1 실습 36 해답: 모듈 이름은 파일 이름(shop_utils.py)에서 .py를 뺀 것입니다.
# 이 파일은 answers 폴더에 있으므로 08_modules 폴더를 import 경로에 추가합니다.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "08_modules"))
import shop_utils

print(shop_utils.shipping_fee(28000))
