import turtle

turtle.setup(500, 600)
turtle.title("Rectangle")
turtle.bgcolor("#0b1d3a")

tr = turtle.Turtle()
tr.color("#4fe3c1")
tr.speed(6)
tr.pensize(3)

tr.penup()
tr.right(30)
tr.forward(150)
tr.left(120)
tr.pendown()

for _ in range(2):
    tr.forward(100)
    tr.left(60)
    tr.forward(200)
    tr.left(60)
    tr.forward(100)
    tr.left(60) 

tr.penup()
tr.left(60) 
tr.forward(100)
center_position = tr.position()
center_heading = tr.heading()
tr.pendown()
tr.forward(200)

for i in range(1,3):
    tr.penup()
    tr.setposition(center_position)
    tr.setheading(center_heading)
    tr.pendown()
    tr.left(120 * i)
    tr.forward(100)

tr.hideturtle()
turtle.done()
# #move pen to the center
# tr.penup()
# tr.left(120)
# tr.forward(100) 
# center_position = tr.position()
# center_heading = tr.heading()
# tr.pendown()

# # eternal lines
# for i in range(3):
#     # reset position
#     tr.penup()
#     tr.setposition(center_position)
#     tr.setheading(center_heading)
    
#     # draw line
#     tr.pendown()
#     tr.left(120 * i)
#     tr.forward(100)

# tr.hideturtle()
# turtle.done()