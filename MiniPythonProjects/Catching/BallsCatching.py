import turtle
from random import randint
from time import sleep

sc = turtle.Screen()
sc.setup(500, 500)
sc.bgcolor("black")
sc.tracer(0)

paddle = turtle.Turtle()
paddle.shape("square")
paddle.shapesize(stretch_len=5, stretch_wid=1)
paddle.color("blue")
paddle.penup()
paddle.goto(0, -220)

def left():
    x = paddle.xcor()
    x -= 20
    if x < -240:
        x = -240
    paddle.setx(x)

def right():
    x = paddle.xcor()
    x += 20
    if x > 240:
        x = 240
    paddle.setx(x)

sc.listen()
sc.onkeypress(left, "a")
sc.onkeypress(right, "d")

def create_ball():
    ball = turtle.Turtle()
    ball.shape("circle")
    ball.color("red")
    ball.penup()
    ball.speed(0)
    ball.goto(randint(-235, 235), 220)
    return ball

def move_balls():
    global score
    for ball in lb:
        y = ball.ycor()
        y -= 10
        ball.sety(y)
        
        if paddle.ycor() - 10 < y < paddle.ycor() + 10 and paddle.xcor() - 50 < ball.xcor() < paddle.xcor() + 50:
            score += 1
            scoring.clear()
            scoring.write(f"Score: {score}", align='center', font=('Arial', 24, 'normal'))
            ball.hideturtle()
            lb.remove(ball)
        
        if y < -250:
            ball.hideturtle()
            lb.remove(ball)

lb = []
score = 0

scoring = turtle.Turtle()
scoring.hideturtle()
scoring.penup()
scoring.goto(0, 210)
scoring.color("white")
scoring.write(f"Score: {score}", align='center', font=('Arial', 24, 'normal'))

while True:
    sc.update()
    if randint(1, 10) == 1:
        lb.append(create_ball())
    move_balls()
    sleep(0.05)

sc.mainloop()
