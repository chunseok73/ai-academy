-- 57권 11 실습 28 · 물리 모델(PERD): MariaDB python_schema에 study_py_ 표 일곱 개 만들기
-- 수업 DB의 다른 표는 건드리지 않습니다. 다시 실행하면 이 일곱 표만 지우고 새로 만듭니다.
-- 지울 때는 참조하는 표(자식)부터, 만들 때는 참조받는 표(부모)부터.
DROP TABLE IF EXISTS study_py_pos_log, study_py_robot_now, study_py_task, study_py_orders, study_py_robot, study_py_item, study_py_place;

CREATE TABLE study_py_place (
  place_id VARCHAR(10) PRIMARY KEY,
  name     VARCHAR(20) NOT NULL,
  x        DECIMAL(5,2) NOT NULL,
  y        DECIMAL(5,2) NOT NULL
);

CREATE TABLE study_py_item (
  item_id  INT AUTO_INCREMENT PRIMARY KEY,
  name     VARCHAR(20) NOT NULL UNIQUE,
  color    VARCHAR(10) NOT NULL,
  place_id VARCHAR(10) NOT NULL,
  FOREIGN KEY (place_id) REFERENCES study_py_place(place_id)
);

CREATE TABLE study_py_robot (
  robot_id VARCHAR(10) PRIMARY KEY,
  name     VARCHAR(20) NOT NULL
);

CREATE TABLE study_py_orders (
  order_id   INT AUTO_INCREMENT PRIMARY KEY,
  item_id    INT NOT NULL,
  qty        TINYINT NOT NULL DEFAULT 1 CHECK (qty BETWEEN 1 AND 5),
  ordered_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (item_id) REFERENCES study_py_item(item_id)
);

CREATE TABLE study_py_task (
  task_id    INT AUTO_INCREMENT PRIMARY KEY,
  order_id   INT NOT NULL,
  robot_id   VARCHAR(10) NULL,
  command    VARCHAR(100) NOT NULL,
  status     ENUM('대기', '진행', '완료', '실패') NOT NULL DEFAULT '대기',
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  seconds    DECIMAL(6,1) NULL,
  FOREIGN KEY (order_id) REFERENCES study_py_orders(order_id),
  FOREIGN KEY (robot_id) REFERENCES study_py_robot(robot_id)
);

CREATE TABLE study_py_robot_now (
  robot_id   VARCHAR(10) PRIMARY KEY,
  x          DECIMAL(5,2) NOT NULL,
  y          DECIMAL(5,2) NOT NULL,
  updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  FOREIGN KEY (robot_id) REFERENCES study_py_robot(robot_id)
);

CREATE TABLE study_py_pos_log (
  log_id    BIGINT AUTO_INCREMENT PRIMARY KEY,
  robot_id  VARCHAR(10) NOT NULL,
  x         DECIMAL(5,2) NOT NULL,
  y         DECIMAL(5,2) NOT NULL,
  logged_at DATETIME NOT NULL,
  INDEX idx_robot_time (robot_id, logged_at),
  FOREIGN KEY (robot_id) REFERENCES study_py_robot(robot_id)
);

INSERT INTO study_py_place VALUES ('A', '선반 A', 1.20, 0.50), ('B', '선반 B', 1.20, -0.50),
  ('C', '선반 C', 1.20, -1.50), ('PACK', '포장대', -0.80, 0.00), ('HOME', '충전 자리', 0.00, 0.00);
INSERT INTO study_py_item (name, color, place_id) VALUES ('물', '빨강', 'A'), ('라면', '초록', 'B'), ('휴지', '파랑', 'C');
INSERT INTO study_py_robot VALUES ('amr1', '1호'), ('amr2', '2호');

SELECT TABLE_NAME, TABLE_ROWS FROM information_schema.TABLES
 WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME IN ('study_py_place', 'study_py_item', 'study_py_robot',
   'study_py_orders', 'study_py_task', 'study_py_robot_now', 'study_py_pos_log') ORDER BY TABLE_NAME;
SELECT i.name, i.color, p.name AS place, p.x, p.y FROM study_py_item i JOIN study_py_place p USING (place_id);
INSERT INTO study_py_item (name, color, place_id) VALUES ('콜라', '노랑', 'Z');
INSERT INTO study_py_orders (item_id, qty) VALUES (1, 9);
