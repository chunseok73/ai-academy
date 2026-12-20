# 52권 · 10 실습 102 고치기 전의 대답 보내기 (수업 12/03: #self.tts_text_pub.publish(vllm_result) -> publish(msg))
# 운반 노드를 old_tts:=true로 켜면 대답을 String 메시지가 아니라 글자 그대로 publish함
from importlib import import_module

from ros_lib import show

m = import_module("101_agent_result")
show([m.INIT,
      m.pub('{"action": ["pick(\'red cube\')"], "response": "집을게요"}'), "sleep 3",
      m.pub('{"action": ["place(\'red box\')"], "response": "놓을게요"}'),
      "timeout 15 ros2 topic echo /automatic_pick/action_finish --once; echo \"(15초 동안 아무 반응 없음: $?)\""],
     bg=["ros2 launch transport.launch.py old_tts:=true"], wait=6.0, bg_log=True)
