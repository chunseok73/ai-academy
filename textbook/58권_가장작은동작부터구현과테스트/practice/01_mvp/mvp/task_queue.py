# 58권 · 작업 대기열: 급한 것(priority가 큰 것)부터, 같으면 먼저 들어온 것부터 꺼냄
class TaskQueue:
    def __init__(self):
        self._items = []                      # (priority, 들어온 차례, task_id)
        self._count = 0

    def push(self, task_id, priority=0):
        if any(t == task_id for _, _, t in self._items):
            raise ValueError(f"이미 있는 작업 {task_id}")
        self._items.append((priority, self._count, task_id))
        self._count += 1

    def pop(self):
        """꺼낼 것이 없으면 None"""
        if not self._items:
            return None
        best = min(self._items, key=lambda x: (-x[0], x[1]))
        self._items.remove(best)
        return best[2]

    def cancel(self, task_id):
        """지웠으면 True, 없던 작업이면 False"""
        for item in self._items:
            if item[2] == task_id:
                self._items.remove(item)
                return True
        return False

    def __len__(self):
        return len(self._items)
