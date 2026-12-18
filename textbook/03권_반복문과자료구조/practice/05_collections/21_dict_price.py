# 03권 · 1 실습 21 딕셔너리: 이름(키)으로 값을 찾습니다.
price_of = {"볼펜": 1500, "노트": 3000, "지우개": 800}

print(price_of["노트"])
price_of["자"] = 1200
price_of["볼펜"] = 1700
print(price_of)
print(len(price_of), "노트" in price_of, "가위" in price_of)

for name, price in price_of.items():
    print(name, price)

print(price_of.get("가위", 0))
print(price_of["가위"])
