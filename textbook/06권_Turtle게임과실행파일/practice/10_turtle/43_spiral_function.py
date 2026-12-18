# 06권 · 1 실습 43 반복과 함수로 무늬 그리기 (7/24 수업 예제를 정리)
import turtle as t

t.setup(500, 500)
t.bgcolor("black")
t.speed(0)

def flower(n, radius, col):
    t.color(col)
    for i in range(n):
        t.circle(radius)
        t.left(360 / n)

flower(36, 100, "yellow")
flower(24, 60, "red")
flower(12, 30, "green")
t.hideturtle()
t.mainloop()
