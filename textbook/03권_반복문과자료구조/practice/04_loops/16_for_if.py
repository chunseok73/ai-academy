# 03권 · 1 실습 16 반복 안의 조건: 조건에 맞는 것만 셉니다.
count = 0
for n in range(1, 21):
    if n % 3 == 0:
        print(n, "은 3의 배수")
        count = count + 1
print("3의 배수 개수:", count)

word = "banana"
a_count = 0
for ch in word:
    if ch == "a":
        a_count += 1
print(word, "의 a 개수:", a_count)
