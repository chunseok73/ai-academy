# 04권 · 1 실습 28 클래스: 데이터(속성)와 기능(메서드)을 한 묶음으로 만듭니다.
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def total(self, count):
        return self.price * count

pen = Product("볼펜", 1500)
note = Product("노트", 3000)

print(pen.name, pen.price)
print(note.name, note.total(4))
pen.price = 1700
print(pen.name, pen.total(3))
print(type(pen))
