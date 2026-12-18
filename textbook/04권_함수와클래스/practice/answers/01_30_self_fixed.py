# 04권 · 1 실습 30 해답: 메서드의 첫 매개변수는 self입니다.
class Counter:
    def __init__(self):
        self.value = 0

    def up(self):
        self.value += 1

c = Counter()
c.up()
c.up()
print(c.value)
