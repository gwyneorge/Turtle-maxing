import math
import turtle

screen = turtle.Screen()
screen.setup(500, 500)
screen.title("Pyramid")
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

def project(x, y, z):
    a = math.radians(30)
    return (x - z) * math.cos(a), y + (x + z) * math.sin(a)


base = []
for k in range(4):
    a = math.radians(20 + 90 * k)
    base.append((110 * math.cos(a), -70, 110 * math.sin(a)))
apex = (0, 130, 0)

for i in range(4):
    line(project(*base[i]), project(*base[i - 1]))
    line(project(*base[i]), project(*apex))

screen.update()
turtle.done()