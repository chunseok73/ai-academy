# 03권 · 1 실습 20 해답: 튜플은 바꿀 수 없으므로 새 튜플을 만들거나 리스트를 씁니다.
size = ("A4", 210, 297)
size = (size[0], 200, size[2])
print(size)

size_list = ["A4", 210, 297]
size_list[1] = 200
print(size_list)
