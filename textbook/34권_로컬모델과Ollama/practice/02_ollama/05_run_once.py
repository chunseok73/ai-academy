# 34권 · 8 실습 5 ollama run을 프로그램에서 한 번 실행 (수업 10/08의 ollama run)
# 터미널에서 ollama run 모델 "질문"을 치면 답을 한 번 출력하고 끝납니다.
# 출력에 "기다리는 중" 회전 표시(제어 문자)가 섞이므로 지우고 보여 줍니다.
import re
import subprocess
import time

model, question = "llama3.2", "안녕하세요? 한 문장으로 답해 주세요."
print(f'> ollama run {model} "{question}"')
t = time.time()
out = subprocess.run(["ollama", "run", model, question], capture_output=True, text=True, encoding="utf-8",
                     stdin=subprocess.DEVNULL, timeout=120).stdout    # 입력을 비워 둠 (안 하면 입력을 기다릴 수 있음)
out = re.sub(r"\x1b\[[0-9;?]*[A-Za-z]|[\u2800-\u28ff]", "", out)     # 제어 문자와 점자 모양 회전 표시 지우기
print(out.strip())
print(f"({time.time() - t:.1f}초)")
