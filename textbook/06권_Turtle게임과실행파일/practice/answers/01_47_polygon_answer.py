# 06권 · 1 실습 47 해답
import turtle as t

t.setup(640, 300)
t.screensize(600, 260)
t.speed(0)

def polygon(n, size, color):
    t.color(color)
    t.pensize(3)
    for i in range(n):
        t.forward(size)
        t.left(360 / n)

colors = ["red", "orange", "gold", "green", "blue", "purple"]
x = -270
for n in range(3, 9):
    t.penup()
    t.goto(x, -20)
    t.pendown()
    polygon(n, 180 / n, colors[n - 3])
    x += 90

t.hideturtle()
t.mainloop()
