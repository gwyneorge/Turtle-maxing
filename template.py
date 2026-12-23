import math
import turtle

screen = turtle.Screen()
screen.setup(500, 500)
screen.title("Title")
screen.bgcolor("#0b1d3a")
tr = turtle.Turtle()
tr.hideturtle()
tr.color("#4fe3c1")
tr.width(2)

def line(p, q):
    tr.penup()
    tr.goto(p)
    tr.pendown()
    tr.goto(q)

# start drawing here

screen.update()
turtle.done()