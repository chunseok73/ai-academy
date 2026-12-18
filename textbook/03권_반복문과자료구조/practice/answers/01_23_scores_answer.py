# 03권 · 1 실습 23 해답
scores = [78, 92, 85, 64, 97, 88]

total = 0
best = scores[0]
high = 0
for s in scores:
    total += s
    if s > best:
        best = s
    if s >= 90:
        high += 1

print("평균:", total / len(scores))
print("최고점:", best)
print("90점 이상:", high, "명")
