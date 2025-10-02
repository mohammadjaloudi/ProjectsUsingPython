import turtle
from random import choice

def paddle1_up():
    y = paddle1.ycor()
    if y < 250:
        y += 20
    paddle1.sety(y)

def paddle1_down():
    y = paddle1.ycor()
    if y > -240:
        y -= 20
    paddle1.sety(y)

def paddle2_up():
    y = paddle2.ycor()
    if y < 250:
        y += 20
    paddle2.sety(y)

def paddle2_down():
    y = paddle2.ycor()
    if y > -240:
        y -= 20
    paddle2.sety(y)

def normalize_speed():
    global ball_speed
    magnitude = (ball.dx ** 2 + ball.dy ** 2) ** 0.5
    ball.dx = (ball.dx / magnitude) * ball_speed
    ball.dy = (ball.dy / magnitude) * ball_speed

def goal(a, b):
    global player1, player2, ball_speed
    player1 += a
    player2 += b
    scoring.clear()
    scoring.write(f"Player1 {player1} : Player2 {player2}", align="center", font=("Courier", 24, "normal"))
    ball_speed = 0.2
    ball.dx = choice([-1, 1])
    ball.dy = choice([-1, 1])
    normalize_speed()
    ball.goto(0, 0)

def ball_move():
    global ball_speed

    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    if ball.ycor() > 290:
        ball.sety(290)
        ball.dy *= -1

    if ball.ycor() < -290:
        ball.sety(-290)
        ball.dy *= -1

    if ball.xcor() > 290:
        goal(0, 1)

    if ball.xcor() < -290:
        goal(1, 0)

    if (240 < ball.xcor() < 250) and (paddle2.ycor() + 50 > ball.ycor() > paddle2.ycor() - 50):
        ball.setx(240)
        ball.dx *= -1
        ball_speed += 0.02
        normalize_speed()

    if (-250 < ball.xcor() < -240) and (paddle1.ycor() + 50 > ball.ycor() > paddle1.ycor() - 50):
        ball.setx(-240)
        ball.dx *= -1
        ball_speed += 0.02
        normalize_speed()

sc = turtle.Screen()
sc.setup(600, 600)
sc.bgcolor("black")
sc.tracer(0)

paddle1 = turtle.Turtle()
paddle1.shape("square")
paddle1.shapesize(stretch_wid=5, stretch_len=1)
paddle1.color("red")
paddle1.speed(0)
paddle1.penup()
paddle1.goto(-250, 0)

paddle2 = turtle.Turtle()
paddle2.shape("square")
paddle2.shapesize(stretch_wid=5, stretch_len=1)
paddle2.color("blue")
paddle2.speed(0)
paddle2.penup()
paddle2.goto(250, 0)

ball = turtle.Turtle()
ball.shape("circle")
ball.color("white")
ball.speed(0)
ball.penup()
ball.goto(0, 0)

ball_speed = 0.2
ball.dx = choice([-1, 1])
ball.dy = choice([-1, 1])

sc.listen()
sc.onkeypress(paddle1_up, "w")
sc.onkeypress(paddle1_down, "s")
sc.onkeypress(paddle2_up, "Up")
sc.onkeypress(paddle2_down, "Down")

player1 = 0
player2 = 0
scoring = turtle.Turtle()
scoring.color("white")
scoring.hideturtle()
scoring.penup()
scoring.goto(0, 260)
scoring.write(f"Player1 {player1} : Player2 {player2}", align="center", font=("Courier", 24, "normal"))

while True:
    sc.update()
    ball_move()

sc.mainloop()
