# 03권 · 1 실습 18 중첩 반복: 바깥 반복 1번마다 안쪽 반복이 끝까지 돕니다.
for dan in range(2, 4):
    print("--", dan, "단 --")
    for k in range(1, 4):
        print(dan, "x", k, "=", dan * k)

for row in range(1, 5):
    print("*" * row)
