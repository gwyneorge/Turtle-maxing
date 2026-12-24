import turtle

turtle.setup(800, 500)
turtle.title("Cube")
turtle.bgcolor("#0b1d3a")

tr = turtle.Turtle()
tr.color("#4fe3c1")
tr.speed(6)
tr.pensize(3)

tr.penup()
tr.left(30)
tr.pendown()

#hexagon
for _ in range(6):
    tr.left(60)
    tr.forward(100) 

#move pen to the center
tr.penup()
tr.left(120)
tr.forward(100) 
center_position = tr.position()
center_heading = tr.heading()
tr.pendown()

# internal lines
for i in range(3):
    # reset position
    tr.penup()
    tr.setposition(center_position)
    tr.setheading(center_heading)
    
    # draw line
    tr.pendown()
    tr.left(120 * i)
    tr.forward(100)

tr.hideturtle()
turtle.done()