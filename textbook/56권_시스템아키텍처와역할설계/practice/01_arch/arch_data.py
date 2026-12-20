# 56권 · 55권 물류 시나리오의 시스템 아키텍처 예시 (구성요소, 연결, 기능의 주인)
# 모두 교재가 만든 예시입니다. 여러분 팀의 설계로 바꿔 쓰세요.

# 구성요소: 이름 -> (어디서 도는가, 기술, 맡은 일)
COMPONENTS = {
    "web": ("관제 PC", "React(또는 Django 템플릿)", "주문 목록, 로봇 위치 지도, 비상 정지 단추"),
    "api": ("관제 PC", "FastAPI", "명령 받기, 계획 검사, 작업 대기열, 상태 알림"),
    "db": ("관제 PC", "MariaDB", "주문, 작업, 위치 기록 저장"),
    "llm": ("관제 PC", "Ollama qwen2.5", "말 -> 할 일 목록(JSON)"),
    "bridge": ("로봇", "ROS 2 노드 + websockets", "API와 ROS 2 사이 통역, 비상 정지 전달"),
    "robot": ("로봇", "ROS 2(Nav2, 팔, 음성, 카메라)", "이동, 집기, 말하기, 보기"),
}

# 55권 시나리오에서 '누가'가 바뀌는 곳(주고받기) 9곳: (단계, 보내는 쪽, 받는 쪽, 넘기는 것)
HANDOFFS = [
    (2, "작업자", "로봇", "말(음성)"),
    (3, "로봇", "관제", "할 일 목록"),
    (4, "관제", "DB", "작업(대기)"),
    (5, "DB", "로봇", "다음 작업"),
    (6, "로봇", "관제", "로봇 위치"),
    (7, "관제", "로봇", "다음 동작 지시"),
    (9, "로봇", "DB", "작업 완료와 걸린 시간"),
    (10, "DB", "로봇", "결과 말하기 지시"),
    (11, "로봇", "작업자", "비상 정지(작업자가 화면 단추로 로봇을 세움)"),
]

# 연결: (ID, 보내는 쪽, 받는 쪽, 방식, 내용, 한 번 크기(byte), 초당 횟수)
LINKS = [
    ("L1", "web", "api", "REST", "GET /orders 주문 목록", 2000, 0.1),
    ("L2", "robot", "bridge", "ROS topic", "/voice_text 말을 글로", 200, 0.05),
    ("L3", "bridge", "api", "REST", "POST /commands 명령 글", 300, 0.05),
    ("L4", "api", "llm", "HTTP", "POST /v1/chat/completions", 1500, 0.05),
    ("L5", "api", "db", "SQL", "INSERT tasks 대기", 300, 0.05),
    ("L6", "api", "bridge", "WebSocket", "작업 보내기, 정지 보내기", 400, 0.1),
    ("L7", "bridge", "robot", "ROS action", "NavigateToPose, 집기, 놓기", 300, 0.1),
    ("L8", "robot", "bridge", "ROS topic", "/odom 위치", 700, 10),
    ("L9", "bridge", "api", "WebSocket", "위치 1초마다", 120, 1),
    ("L10", "api", "web", "WebSocket", "위치, 작업 상태 알림", 200, 1),
    ("L11", "bridge", "api", "REST", "PATCH /tasks/{id} 상태", 200, 0.1),
    ("L12", "api", "db", "SQL", "UPDATE tasks, INSERT positions", 200, 1.1),
    ("L13", "web", "api", "REST", "POST /estop 비상 정지", 100, 0.001),
    ("L14", "bridge", "robot", "ROS topic", "/cmd_vel 0 (정지)", 50, 0.001),
    ("L15", "robot", "robot", "ROS topic", "/detections 카메라 인식", 500, 5),
]

# 주고받기 -> 그것을 실제로 나르는 연결 ID
HANDOFF_LINKS = {
    2: ["L2"], 3: ["L3", "L4"], 4: ["L5"], 5: ["L6", "L7"], 6: ["L8", "L9", "L10"],
    7: ["L6", "L7"], 9: ["L11", "L12"], 10: ["L6"], 11: ["L13", "L6", "L14"],
}

# 한 번 건너는 데 드는 시간 가정(ms). 실제 값은 11-5에서 재서 고칩니다.
LATENCY_MS = {"REST": 50, "WebSocket": 20, "ROS topic": 10, "ROS action": 50, "SQL": 5, "HTTP": 20000}

# 55권 기능(이번에 함) -> 주인 구성요소
FEATURE_OWNER = {
    "말로 시키기(음성 -> LLM -> 할 일)": "llm",
    "계획 검사와 작업 대기열": "api",
    "작업 기록 DB와 API": "db",
    "좌표로 이동(Nav2)": "robot",
    "색 큐브 집고 놓기": "robot",
    "관제 화면: 주문 목록": "web",
    "관제 화면: 로봇 위치 지도": "web",
    "비상 정지": "bridge",
    "결과 말하기": "robot",
    "작업 통계 그래프(시간, 성공률)": "web",
    "배터리 낮으면 충전 자리로": "robot",
}
