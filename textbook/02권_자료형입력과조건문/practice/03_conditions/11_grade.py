# 02권 · 1 실습 11 elif: 점수에 따라 등급을 하나만 고릅니다.
score = int(input("점수를 입력하세요: "))

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "D"

print(score, "점의 등급은", grade, "입니다.")
