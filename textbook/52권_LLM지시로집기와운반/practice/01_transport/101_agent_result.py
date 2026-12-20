# 52권 · 10 실습 101 LLM 답 모양으로 운반 시키기 (수업 12/03 '(5) text로 테스팅': /agent_process/result에 직접 보냄)
# 1) 아무데서나: pick, place만 (그 자리 앞의 물건)   2) 지도에서: move -> pick -> move -> place   3) 막히는 답
from ros_lib import show


def pub(answer):
    """LLM 답(글자)을 ros2 topic pub --once로 보내는 명령. YAML 안의 작은따옴표는 '' 두 번 (50권 10 실습 85)"""
    inner = "{data: '" + answer.replace("'", "''") + "'}"
    quoted = '"' + inner.replace("\\", "\\\\").replace('"', '\\"').replace("$", "\\$").replace("`", "\\`") + '"'
    return f"ros2 topic pub --once /agent_process/result std_msgs/msg/String {quoted} > /dev/null"


INIT = ('ros2 topic pub -t 3 /initialpose geometry_msgs/msg/PoseWithCovarianceStamped '
        '"{header: {frame_id: map}, pose: {pose: {orientation: {w: 1.0}}}}" > /dev/null')
WAIT = "timeout 60 ros2 topic echo /automatic_pick/action_finish --once | head -1"
if __name__ == "__main__":
    show([INIT,
          "ros2 topic info /agent_process/result",
          "ros2 action list | grep navigate",
          pub('{"action": ["pick(\'red cube\')"], "response": "test"}'), WAIT,               # 수업 12/03 1) 집기
          pub('{"action": ["place(\'red box\')"], "response": "test"}'), WAIT,               # 2) 놓기
          pub('{"action": ["move(\'green cube\')", "pick(\'green cube\')", "move(\'green box\')", "place(\'green box\')"], '
              '"response": "초록 큐브 배달 출발!"}'), WAIT, WAIT,
          pub('{"action": ["pick(\'red box\')", "move(\'kitchen\')"], "response": "네"}'),
          "sleep 1"],
         bg=["ros2 launch transport.launch.py", "ros2 topic echo /tts_node/tts_text std_msgs/msg/String", "python3 status_watch.py"],
         wait=6.0, bg_log=True)
