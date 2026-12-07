from turtle import *
import random
length = 1
length2 = 90
speed(0)
pensize(5)
colormode(255)
import turtle
t = turtle.Turtle()
length = 10
r = random.randint(90,270)

import time

# Set up the screen
screen = turtle.Screen()
screen.title("Bouncing Ball Animation")
screen.bgcolor("black")
screen.setup(width=600, height=500)
screen.tracer(0)  # Turns off automatic screen updates for smooth animation

# Draw the boundary box
box = turtle.Turtle()
box.hideturtle()
box.speed(0)
box.color("white")
box.pensize(3)
box.penup()
box.goto(-250, -200)
box.pendown()
for _ in range(2):
    box.forward(500)
    box.left(90)
    box.forward(400)
    box.left(90)


ball = turtle.Turtle()
ball.shape("circle")
ball.color("red")
ball.penup()
ball.speed(0)


ball.dx = 3
ball.dy = -3


right_limit = 240
left_limit = -240
top_limit = 190
bottom_limit = -190
                                                                        

right(r)
for x in range(1,90):
  right(r)
  for x in range(1,100):
    for x in range(1,2):
      for x in range(1,3):
        screen.update()
      

      ball.setx(ball.xcor() + ball.dx)
      ball.sety(ball.ycor() + ball.dy)

      if ball.xcor() > right_limit:
          ball.setx(right_limit)
          ball.dx *= -1
      elif ball.xcor() < left_limit:
          ball.setx(left_limit)
          ball.dx *= -1

      if ball.ycor() > top_limit:
          ball.sety(top_limit)
          ball.dy *= -1
      elif ball.ycor() < bottom_limit:
          ball.sety(bottom_limit)
          ball.dy *= -1
          
      time.sleep(0.01)
turtle.done()



