# 04권 · 1 실습 29 상태를 가진 객체: 장바구니 객체가 담은 상품을 기억합니다.
class Cart:
    def __init__(self, owner):
        self.owner = owner
        self.items = {}

    def add(self, name, count=1):
        self.items[name] = self.items.get(name, 0) + count

    def subtotal(self, price_of):
        total = 0
        for name, count in self.items.items():
            total += price_of[name] * count
        return total

price_of = {"볼펜": 1500, "노트": 3000}
a = Cart("민수")
b = Cart("지영")
a.add("노트", 2)
a.add("볼펜")
a.add("노트")
b.add("볼펜", 5)
print(a.owner, a.items, a.subtotal(price_of))
print(b.owner, b.items, b.subtotal(price_of))
