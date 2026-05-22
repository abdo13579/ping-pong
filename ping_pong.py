#import modules
import turtle

#window
window = turtle.Screen()
window.setup(width = 800 ,height = 600)
window.title("ping pong game")
window.bgcolor("black")
window.tracer(0)

#objects
madrab_1 = turtle.Turtle()
madrab_1.speed(0)
madrab_1.color("green")
madrab_1.shape("square")
madrab_1.shapesize(stretch_len = 1 ,stretch_wid = 5)
madrab_1.penup()
madrab_1.goto(-350 ,0)

madrab_2 = turtle.Turtle()
madrab_2.speed(0)
madrab_2.color("blue")
madrab_2.shape("square")
madrab_2.shapesize(stretch_len = 1 ,stretch_wid = 5)
madrab_2.penup()
madrab_2.goto(350 ,0)

ball = turtle.Turtle()
ball.speed(0)
ball.color("white")
ball.shape("square")
ball.penup()
ball.goto(0 ,0)
ball_dx = 3
ball_dy = 3

#score
score_green = 0
score_orange = 0
score = turtle.Turtle()
score.speed(0)
score.color("white")
score.penup()
score.hideturtle()
score.goto(0, 260)
score.write("green :0 blue :0", align = "center", font = ("Courier", 24, "normal"))

#controls
def madrab_1_up():
    y = madrab_1.ycor()
    y += 30
    madrab_1.sety(y)

def madrab_1_down():
    y = madrab_1.ycor()
    y -= 30
    madrab_1.sety(y)

def madrab_2_up():
    y = madrab_2.ycor()
    y += 30
    madrab_2.sety(y)

def madrab_2_down():
    y = madrab_2.ycor()
    y -= 30
    madrab_2.sety(y)
    
window.listen()
window.onkeypress(madrab_1_up, "w")
window.onkeypress(madrab_1_down, "s")
window.onkeypress(madrab_2_up, "Up")
window.onkeypress(madrab_2_down, "Down")
#main loop
while True:
    window.update()
    ball.setx(ball.xcor() + ball_dx)
    ball.sety(ball.ycor() + ball_dy)

    if ball.ycor() > 290:
        ball.sety(290)
        ball_dy *= -1

    if ball.ycor() < -290:
        ball.sety(-290)
        ball_dy *= -1

    if ball.xcor() > 390:
        ball.goto(0, 0)
        ball_dx *= -1
        score_green += 1
        score.clear()
        score.write("green :{} blue :{}".format(score_green, score_orange), align = "center", font = ("courier", 24, "normal"))

    if ball.xcor() < -390:
        ball.goto(0, 0)
        ball_dx *= -1
        score_orange += 1
        score.clear()
        score.write("green :{} blue :{}".format(score_green, score_orange), align = "center", font = ("courier", 24, "normal"))

    if (ball.xcor() > 340 and ball.xcor() < 350) and (ball.ycor() < madrab_2.ycor() + 40 and ball.ycor() > madrab_2.ycor() -40):
        ball.setx(340)
        ball_dx *= -1

    if (ball.xcor() < -340 and ball.xcor() > -350) and (ball.ycor() < madrab_1.ycor() + 40 and ball.ycor() > madrab_1.ycor() -40):
        ball.setx(-340)
        ball_dx *= -1
    