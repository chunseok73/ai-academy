# 02권 · 1 실습 8 input: 키보드로 받은 값은 항상 문자열입니다.
age = input("나이를 입력하세요: ")
print("입력한 값:", age, type(age))
next_age = int(age) + 1
print("내년 나이:", next_age, type(next_age))
