# Import turtle module
from turtle import Turtle, Screen
import random

turtle = Turtle()

turtle.shape("turtle")
turtle.color("green")
turtle.showturtle()

def draw_square():
    for i in range(4):
        turtle.forward(100)
        turtle.right(90)

def draw_dashed_line():
    for i in range(15):
        turtle.forward(10)
        turtle.penup()
        turtle.forward(10)
        turtle.pendown()

def draw_multi_shape():
    for i in range(3, 11):
        angle = 360 / i

        r = random.random()
        g = random.random()
        b = random.random()

        turtle.pencolor(r, g, b)

        for j in range(i):
            turtle.forward(100)
            turtle.right(angle)

draw_multi_shape()

screen = Screen()
screen.exitonclick()