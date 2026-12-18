# 06권 · 1 실습 45 ontimer: 일정 시간마다 함수를 다시 불러 움직임을 만듭니다.
import turtle as t

screen = t.Screen()
screen.setup(500, 500)
screen.tracer(0)

ball = t.Turtle("circle")
ball.color("tomato")
ball.pensize(2)
dx, dy = 7, 5

def move():
    global dx, dy
    x = ball.xcor() + dx
    y = ball.ycor() + dy
    if x > 230 or x < -230:
        dx = -dx
    if y > 230 or y < -230:
        dy = -dy
    ball.goto(x, y)
    screen.update()
    screen.ontimer(move, 20)

move()
t.mainloop()
