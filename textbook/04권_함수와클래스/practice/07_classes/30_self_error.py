# 04권 · 1 실습 30 오류 읽기: 메서드에 self를 빠뜨렸습니다.
class Counter:
    def __init__(self):
        self.value = 0

    def up():
        self.value += 1

c = Counter()
c.up()
print(c.value)
