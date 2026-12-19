# 32권 · 7 실습 28 확인: 브라우저 없이 AppTest로 화면을 실행하고 버튼을 세 번 누름
import logging

from streamlit.testing.v1 import AppTest

for name in list(logging.root.manager.loggerDict):     # 화면 없이 실행할 때 나오는 경고 줄 숨김
    if name.startswith("streamlit"):
        logging.getLogger(name).setLevel(logging.ERROR)

at = AppTest.from_file("28_rerun.py").run()        # 처음 열었을 때
print("처음:", " / ".join(m.value for m in at.markdown))
for n in range(1, 4):
    at.button[0].click().run()                     # 버튼을 누르면 파일 전체가 다시 실행됨
    print(f"{n}번 누른 뒤:", " / ".join(m.value for m in at.markdown))
