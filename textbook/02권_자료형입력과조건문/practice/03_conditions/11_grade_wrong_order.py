# 02권 · 1 실습 11 순서 비교: 조건의 순서만 바꾼 코드입니다. 95점을 넣으면 무엇이 나올까요?
score = int(input("점수를 입력하세요: "))

if score >= 70:
    grade = "C"
elif score >= 80:
    grade = "B"
elif score >= 90:
    grade = "A"
else:
    grade = "D"

print(score, "점의 등급은", grade, "입니다.")
