# 06권 · 1 실습 46 빈칸 완성: 별 받기 게임. None 두 개를 채우면 게임이 완성됩니다.
# 왼쪽/오른쪽 화살표로 파란 막대를 움직여 떨어지는 별을 받습니다. 3번 놓치면 끝납니다.
import random
import turtle as t

random.seed(7)
screen = t.Screen()
screen.setup(500, 500)
screen.title("별 받기")
screen.tracer(0)

player = t.Turtle("square")
player.shapesize(1, 4)
player.color("royalblue")
player.penup()
player.goto(0, -200)

star = t.Turtle("circle")
star.color("orange")
star.penup()

pen = t.Turtle()
pen.hideturtle()
pen.penup()

score = 0
miss = 0
speed = 6

def reset_star():
    star.goto(random.randint(-220, 220), 230)

def show():
    pen.clear()
    pen.goto(-230, 210)
    pen.write(f"점수 {score}   놓침 {miss}/3", font=("Malgun Gothic", 14, "bold"))

def move_left():
    if player.xcor() > -200:
        player.setx(player.xcor() - 30)

def move_right():
    if None:                         # 빈칸 1: 오른쪽 끝(200)보다 왼쪽에 있을 때만
        player.setx(player.xcor() + 30)

def game_loop():
    global score, miss, speed
    star.sety(star.ycor() - speed)
    if None:                         # 빈칸 2: 별이 막대 높이(-185)보다 내려왔고, 가로 거리가 50보다 가까우면
        score += 1
        speed += 0.5
        reset_star()
    elif star.ycor() < -240:
        miss += 1
        reset_star()
    show()
    if miss >= 3:
        pen.goto(-90, 0)
        pen.write("GAME OVER", font=("Malgun Gothic", 24, "bold"))
        screen.update()
        return
    screen.update()
    screen.ontimer(game_loop, 30)

screen.onkeypress(move_left, "Left")
screen.onkeypress(move_right, "Right")
screen.listen()
reset_star()
game_loop()
t.mainloop()
