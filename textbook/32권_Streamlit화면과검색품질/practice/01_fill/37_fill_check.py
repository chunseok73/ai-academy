# 32권 · 7 실습 37 확인: 37_fill.py(또는 넘겨준 파일)를 AppTest로 실행하고 버튼을 세 번 누름
import logging
import sys

from streamlit.testing.v1 import AppTest

for name in list(logging.root.manager.loggerDict):     # 화면 없이 실행할 때 나오는 경고 줄 숨김
    if name.startswith("streamlit"):
        logging.getLogger(name).setLevel(logging.ERROR)

app = sys.argv[1] if len(sys.argv) > 1 else "37_fill.py"
at = AppTest.from_file(app).run()
got = []
for n in range(1, 4):
    at.button[0].click().run()
    got.append(at.markdown[0].value)
    print(f"{n}번 누른 뒤: {got[-1]}")
print("성공" if got == [f"누른 횟수: {n}" for n in (1, 2, 3)] else "아직: 1, 2, 3이 차례로 나와야 합니다")
