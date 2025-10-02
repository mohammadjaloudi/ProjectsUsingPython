import turtle
from random import randint, choice

sc = turtle.Screen()
sc.setup(500, 500)
sc.bgcolor("black")
sc.tracer(0)

paddle = turtle.Turtle()
paddle.shape('square')
paddle.color('red')
paddle.shapesize(stretch_wid=1, stretch_len=5)
paddle.penup()
paddle.goto(0, -200)

ball = turtle.Turtle()
ball.shape('circle')
ball.color('white')
ball.penup()
ball.goto(0, 0)

score = 0
scoring = turtle.Turtle()
scoring.hideturtle()
scoring.color('white')
scoring.penup()
scoring.goto(0, 200)
scoring.write(f"Score: {score}", align='center', font=('courier', 24, 'normal'))

def left():
    x = paddle.xcor()
    x -= 20
    paddle.setx(x)

def right():
    x = paddle.xcor()
    x += 20
    paddle.setx(x)

sc.listen()
sc.onkeypress(left, 'Left')
sc.onkeypress(right, 'Right')

def move_ball():
    global score, ball_dx, ball_dy, ball_speed
    
    x = ball.xcor() + ball_dx * ball_speed
    y = ball.ycor() + ball_dy * ball_speed
    ball.goto(x, y)
    
    if ball.xcor() > 240 or ball.xcor() < -240:
        ball_dx *= -1
    
    if ball.ycor() > 240:
        ball_dy *= -1
    
    if (ball.ycor() < -190 and ball.ycor() > -210) and (paddle.xcor() - 50 < ball.xcor() < paddle.xcor() + 50):
        ball_dy *= -1
        ball_dx = choice([-1, 1]) * 0.5
        ball_speed += 0.025
        score += 1
        scoring.clear()
        scoring.write(f"Score: {score}", align='center', font=('courier', 24, 'normal'))

    if ball.ycor() < -240:
        ball.goto(0, 0)
        ball_dx = randint(-1, 1) * 0.5
        ball_dy = -1 * 0.5
        ball_speed = 0.15
        score -= 1
        scoring.clear()
        scoring.write(f"Score: {score}", align='center', font=('courier', 24, 'normal'))

ball_speed = 0.15
ball_dx = randint(-1, 1) * 0.5
ball_dy = -1 * 0.5


while True:
    sc.update()
    
    if paddle.xcor() > 200:
        paddle.setx(200)
    if paddle.xcor() < -200:
        paddle.setx(-200)
    
    move_ball()
    if score >= 10:
        print("You won!")
        break
    if score <= -5:
        print("You lost!")
        break

sc.mainloop()
