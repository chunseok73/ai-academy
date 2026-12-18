# 06권 · 1 실습 46 해답: 별 받기 게임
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
    if player.xcor() < 200:
        player.setx(player.xcor() + 30)

def game_loop():
    global score, miss, speed
    star.sety(star.ycor() - speed)
    if star.ycor() < -185 and abs(star.xcor() - player.xcor()) < 50:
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
