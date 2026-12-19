# 36권 · 8 실습 29 환경 변수: Windows 파이썬과 Ubuntu bash
import os
import subprocess
import sys

from wsl_lib import show

print("[Windows 파이썬]")
print("PATH 폴더 수:", len(os.environ["PATH"].split(os.pathsep)))
print("OLLAMA_BASE:", os.environ.get("OLLAMA_BASE"))                 # 없으면 None
child = [sys.executable, "-X", "utf8", "-c",
         "import os; print('  자식 프로그램이 받은 OLLAMA_BASE:', os.environ.get('OLLAMA_BASE'))"]
for env in (None, dict(os.environ, OLLAMA_BASE="http://localhost:11434")):    # None이면 부모 것을 그대로
    print(subprocess.run(child, env=env, capture_output=True, encoding="utf-8").stdout.rstrip())
print("이 프로그램의 OLLAMA_BASE는 그대로:", os.environ.get("OLLAMA_BASE"))

print("\n[Ubuntu bash]")
show([
    "echo $HOME",
    "echo $PATH | tr ':' '\\n' | head -3",
    "MODEL=qwen2.5",
    "echo $MODEL",
    "bash -c 'echo 자식: [$MODEL]'",
    "export MODEL",
    "bash -c 'echo 자식: [$MODEL]'",
    "OLLAMA_HOST=0.0.0.0:11434 bash -c 'echo 이번만: $OLLAMA_HOST'",
    "echo 다음 줄: [$OLLAMA_HOST]",
    "unset MODEL; echo [$MODEL]",
])
