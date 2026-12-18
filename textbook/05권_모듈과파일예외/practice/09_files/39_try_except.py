# 05권 · 1 실습 39 예외 처리: 오류가 나도 프로그램을 멈추지 않고 대처합니다.
def to_int(text):
    try:
        return int(text)
    except ValueError:
        print("  숫자가 아님:", repr(text))
        return None

for t in ["12", " 7 ", "3.5", "abc"]:
    print(t, "→", to_int(t))

try:
    print(10 / 0)
except ZeroDivisionError as e:
    print("0으로 나눔:", e)

try:
    open("없는파일.txt", encoding="utf-8")
except FileNotFoundError as e:
    print("파일 없음:", e.filename)
finally:
    print("finally는 항상 실행됩니다.")
