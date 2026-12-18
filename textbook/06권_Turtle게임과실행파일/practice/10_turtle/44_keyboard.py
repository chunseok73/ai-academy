# 06권 · 1 실습 44 키보드 이벤트: 화살표로 움직이고 u/d로 펜을 올리고 내립니다.
import turtle as t

def go_right():
    t.setheading(0)
    t.forward(30)

def go_up():
    t.setheading(90)
    t.forward(30)

def go_left():
    t.setheading(180)
    t.forward(30)

def go_down():
    t.setheading(270)
    t.forward(30)

def pen_up():
    t.penup()

def pen_down():
    t.pendown()

def clear_all():
    t.clear()
    t.penup()
    t.home()
    t.pendown()

t.setup(500, 500)
t.shape("turtle")
t.pensize(3)
t.onkeypress(go_right, "Right")
t.onkeypress(go_up, "Up")
t.onkeypress(go_left, "Left")
t.onkeypress(go_down, "Down")
t.onkeypress(pen_up, "u")
t.onkeypress(pen_down, "d")
t.onkeypress(clear_all, "c")
t.listen()
t.mainloop()
