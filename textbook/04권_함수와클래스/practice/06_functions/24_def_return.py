# 04권 · 1 실습 24 함수 만들기: print하는 함수와 return하는 함수를 비교합니다.
def show_total(price, count):
    print("합계:", price * count)

def calc_total(price, count):
    return price * count

show_total(3000, 2)
result = calc_total(3000, 2)
print("돌려받은 값:", result)
print("두 상품 합:", calc_total(3000, 2) + calc_total(1500, 4))

r = show_total(1000, 1)
print("show_total이 돌려준 값:", r)
