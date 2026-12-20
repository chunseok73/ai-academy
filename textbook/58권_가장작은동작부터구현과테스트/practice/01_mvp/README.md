# 11 실습 41 · 작업 대기열 시험(test_queue_mine.py) 직접 쓰기

이번에는 프로그램이 아니라 **시험**을 만듭니다. mvp/task_queue.py의 TaskQueue를 시험하는 **test_queue_mine.py**를 01_mvp 폴더에 unittest로 씁니다.

## TaskQueue의 약속

```python
from mvp.task_queue import TaskQueue

q = TaskQueue()
q.push(1)              # 작업 1 넣기 (priority 기본 0)
q.push(2, priority=5)  # 급한 작업
q.pop()                # -> 2 : priority가 큰 것부터, 같으면 먼저 넣은 것부터
q.pop()                # -> 1
q.pop()                # -> None : 비었으면 None
q.push(3); q.push(3)   # 같은 작업을 두 번 넣으면 ValueError
q.cancel(3)            # -> True : 지웠음
q.cancel(9)            # -> False : 없던 작업
len(q)                 # 남은 작업 수
```

## 만들 것

1. `import unittest`와 `from mvp.task_queue import TaskQueue`로 시작합니다.
2. `unittest.TestCase`를 이어받은 클래스에 `test_`로 시작하는 시험 메서드를 **5개 이상** 씁니다.
3. 위 약속을 모두 확인하도록 씁니다. 진짜 TaskQueue에서는 모두 통과해야 합니다.

## 확인 방법

```
py 41_make_it_check.py                    (01_mvp 폴더의 test_queue_mine.py를 확인)
```

확인 스크립트는 TaskQueue를 일부러 한 군데씩 망가뜨린 **돌연변이** 여섯 개를 만들고, 여러분의 시험을 각각에 돌립니다. 망가진 TaskQueue에서 시험이 하나라도 실패하면 "돌연변이를 잡았다"입니다. 시험이 약하면 망가진 코드도 통과시켜 버립니다.

## 힌트

- `setUp(self)`에서 `self.q = TaskQueue()`를 만들면 시험마다 새 대기열을 씁니다.
- 오류를 기대할 때: `with self.assertRaises(ValueError): ...`
- 순서를 볼 때는 여러 개를 넣고 꺼낸 목록 전체를 `assertEqual`로 비교합니다.
- 돌연변이 이름(확인 스크립트가 보여 줌)을 보고 어떤 약속을 아직 확인하지 않았는지 찾습니다.
