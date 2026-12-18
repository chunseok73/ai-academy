# 06권 · 1 실습 42 Turtle 그리기: 거북이를 움직여 사각형과 별을 그립니다.
import turtle as t

t.setup(500, 500)
t.shape("turtle")
t.pensize(3)

for i in range(4):
    t.forward(120)
    t.right(90)

t.penup()
t.goto(-150, 120)
t.pendown()
t.color("red", "yellow")
t.begin_fill()
for i in range(5):
    t.forward(150)
    t.right(144)
t.end_fill()

t.mainloop()
