# 59권(58권에서 가져옴) · 작업 저장소. 걷는 뼈대에서는 SQLite(파일 하나, 시험 때는 메모리)로 시작하고 나중에 MariaDB(57권 study_py_task)로 바꿈
import json
import sqlite3

STATUSES = ("대기", "진행", "완료", "실패")


class TaskStore:
    def __init__(self, path=":memory:"):
        self.con = sqlite3.connect(path, check_same_thread=False)
        self.con.execute("""CREATE TABLE IF NOT EXISTS task (
            task_id INTEGER PRIMARY KEY AUTOINCREMENT, command TEXT NOT NULL, steps TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT '대기', seconds REAL)""")

    def add(self, command, steps):
        cur = self.con.execute("INSERT INTO task (command, steps) VALUES (?, ?)",
                               (command, json.dumps(steps, ensure_ascii=False)))
        self.con.commit()
        return cur.lastrowid

    def set_status(self, task_id, status, seconds=None):
        if status not in STATUSES:
            raise ValueError(f"모르는 상태 {status}")
        cur = self.con.execute("UPDATE task SET status = ?, seconds = ? WHERE task_id = ?", (status, seconds, task_id))
        self.con.commit()
        if cur.rowcount == 0:
            raise KeyError(task_id)

    def get(self, task_id):
        row = self.con.execute("SELECT task_id, command, steps, status, seconds FROM task WHERE task_id = ?",
                               (task_id,)).fetchone()
        if row is None:
            raise KeyError(task_id)
        return {"id": row[0], "command": row[1], "steps": json.loads(row[2]), "status": row[3], "seconds": row[4]}

    def next_waiting(self):
        row = self.con.execute("SELECT task_id FROM task WHERE status = '대기' ORDER BY task_id LIMIT 1").fetchone()
        return row[0] if row else None
