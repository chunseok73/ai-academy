# 52권 · 10 실습 104 말(글)로 시켜서 운반까지 (수업 12/03 오후: "빨간 큐브를 빨간 상자에 넣어"를 말로)
# Windows의 LLM(지도용 역할 글)이 답을 만들고 -> 검사 -> ros2 topic pub으로 운반 노드에 보냄 (50권 10 실습 85와 같은 길)
# 두 번째 답은 10 실습 103에서 LLM이 "초록 큐브를 부엌에 갖다 놔"에 실제로 만든 답을 그대로 보냄 (단어 검사는 통과함)
import json
from importlib import import_module

from llm_lib import ask_llm
from plan_lib import read_json, why_bad
from prompts import MAP
from ros_lib import show

m = import_module("101_agent_result")
say = "빨간 큐브를 빨간 상자에 넣어"
text, sec = ask_llm(MAP, say)
data = read_json(text)
print(f"[Windows LLM {sec:.1f}초] {say} -> {json.dumps(data, ensure_ascii=False)}")
print("검사:", [why_bad(str(c)) for c in data["action"]])
kitchen = {"action": ["move('green cube')", "pick('green cube')", "move('origin')", "place('green box')"],
           "response": "초록 큐브를 부엌으로 가져갑니다."}
show([m.INIT,
      m.pub(json.dumps(data, ensure_ascii=False)), m.WAIT, m.WAIT,
      m.pub(json.dumps(kitchen, ensure_ascii=False)), m.WAIT,
      "timeout 40 ros2 topic echo /automatic_pick/action_finish --once; echo \"(놓기 끝 신호 없음: $?)\""],
     bg=["ros2 launch transport.launch.py", "ros2 topic echo /tts_node/tts_text std_msgs/msg/String"], wait=6.0, bg_log=True)
