# 03권 · 1 실습 20 튜플: 바꾸면 안 되는 묶음입니다.
point = (3, 7)
x, y = point
print("x:", x, "y:", y)

size = ("A4", 210, 297)
print(size[0], size[1] * size[2])
size[1] = 200
