# 50권 · 10 실습 85 귀·뇌·입·다리를 나누기 (수업 11/26 "why? ROS2", 12/03 /agent_process/result로 글 시험)
# 뇌(LLM)는 Windows의 Ollama, 다리(운반 노드)와 입(TTS 토픽)은 WSL의 ROS 2. 둘 사이는 /agent_process/result 토픽 하나
import json

from prompts import TRANSPORT_PROMPT
from ros_lib import show
from voice_lib import ask_llm


def pub(answer):
    """LLM 답(글자)을 수업 12/03처럼 ros2 topic pub --once로 보내는 명령. YAML 안의 작은따옴표는 '' 두 번"""
    inner = "{data: '" + answer.replace("'", "''") + "'}"
    quoted = '"' + inner.replace("\\", "\\\\").replace('"', '\\"').replace("$", "\\$").replace("`", "\\`") + '"'
    return f"ros2 topic pub --once /agent_process/result std_msgs/msg/String {quoted} > /dev/null"


cmds = ["ros2 topic info /agent_process/result",
        pub('{"action": ["pick(\'red cube\')"], "response": "test"}'),                         # 수업 12/03 (5) 1) 그대로
        pub('{"action": ["pick(\'red cube\')", "place(\'red box\')"], "response": "test"}')]    # 수업 12/03 15:42
for say in ["빨간 큐브를 빨간 상자에 넣어", "파란 큐브랑 초록 큐브를 각자 색 상자에 넣어"]:
    answer, sec = ask_llm(TRANSPORT_PROMPT, say)
    answer = json.dumps(json.loads(answer[answer.find("{"): answer.rfind("}") + 1]), ensure_ascii=False)
    print(f"[Windows LLM {sec:.1f}초] {say} -> {answer}")
    cmds.append(pub(answer))
cmds.append(pub('{"action": ["move(\'red cube\')", "drop(\'everything\')"], "response": "다 버릴게요"}'))
show(cmds, bg=["python3 fake_transport.py", "ros2 topic echo /tts_node/tts_text"], wait=3.0, bg_log=True)
