# 57권 · 논리 모델(LERD): 표마다 칸 (이름, 형식, 키)  키: PK 기본 키, FK>표.칸 참조, UQ 겹치면 안 됨, '' 일반
# 물리 모델(PERD)에서는 표 이름 앞에 study_py_를 붙여 MariaDB에 만듭니다(28_physical.sql).
MODEL = {
    "place": [("place_id", "VARCHAR(10)", "PK"), ("name", "VARCHAR(20)", ""),
              ("x", "DECIMAL(5,2)", ""), ("y", "DECIMAL(5,2)", "")],
    "item": [("item_id", "INT", "PK"), ("name", "VARCHAR(20)", "UQ"), ("color", "VARCHAR(10)", ""),
             ("place_id", "VARCHAR(10)", "FK>place.place_id")],
    "robot": [("robot_id", "VARCHAR(10)", "PK"), ("name", "VARCHAR(20)", "")],
    "orders": [("order_id", "INT", "PK"), ("item_id", "INT", "FK>item.item_id"), ("qty", "TINYINT", ""),
               ("ordered_at", "DATETIME", "")],
    "task": [("task_id", "INT", "PK"), ("order_id", "INT", "FK>orders.order_id"),
             ("robot_id", "VARCHAR(10)", "FK>robot.robot_id"), ("command", "VARCHAR(100)", ""),
             ("status", "ENUM", ""), ("created_at", "DATETIME", ""), ("seconds", "DECIMAL(6,1)", "")],
    "robot_now": [("robot_id", "VARCHAR(10)", "PK,FK>robot.robot_id"), ("x", "DECIMAL(5,2)", ""),
                  ("y", "DECIMAL(5,2)", ""), ("updated_at", "DATETIME", "")],
    "pos_log": [("log_id", "BIGINT", "PK"), ("robot_id", "VARCHAR(10)", "FK>robot.robot_id"),
                ("x", "DECIMAL(5,2)", ""), ("y", "DECIMAL(5,2)", ""), ("logged_at", "DATETIME", "")],
}
