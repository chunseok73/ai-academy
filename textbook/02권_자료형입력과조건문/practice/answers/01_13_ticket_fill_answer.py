# 02권 · 1 실습 13 해답
age = int(input("나이를 입력하세요: "))

if age < 8:
    fee = 0
elif age < 20:
    fee = 5000
elif age >= 65:
    fee = 3000
else:
    fee = 10000

print("입장료:", fee, "원")
