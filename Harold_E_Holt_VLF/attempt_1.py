import turtle

# object tr for turtle
tr = turtle.Turtle()

# set thickness for each ring
tr.pensize(3)

tr.color("black")
tr.penup()
tr.left(30)
tr.pendown()

#hexagon
for i in range(6):
    tr.left(60)
    tr.forward(100) 

tr.penup()
tr.left(120)
tr.forward(100) 
tr.pendown()

#cube
# positions = {
#     0:120,
#     1:0,
#     2:240
# }
# center_position = tr.position()
# center_heading = tr.heading()
# for i in range(3):
#     tr.penup()
#     tr.setposition(center_position)
#     tr.setheading(center_heading)
#     print(i)
#     tr.left(positions[i])
#     tr.pendown()
#     tr.forward(100)

positions = {
    0:120,
    1:0,
    2:240
}
center_position = tr.position()
center_heading = tr.heading()
for i in range(3):
    tr.penup()
    tr.setposition(center_position)
    tr.setheading(center_heading)
    tr.left(positions[i])
    tr.pendown()
    # tr.forward(60)
    tr.forward(60)

positions2 = {
    0:30,
    1:90,
    2:240
}

positions2 = -30
for i in range(6):
    tr.penup()
    tr.setposition(center_position)
    tr.setheading(center_heading)
    positions2 = positions2 + 60
    tr.left(positions2)
    tr.pendown()
    tr.forward(30)
    line_position,line_heading = tr.position(),tr.heading()
    tr.left(30)
    tr.forward(65)
    tr.right(-1*30)
    tr.forward(35)
    

    # tr.right(30)
    love30 = 30
    for i in range(6):
        tr.penup()
        tr.setposition(line_position)
        tr.setheading(line_heading)
        tr.pendown()
        love30 = love30-10
        tr.left(love30)
        tr.forward(65)
        # print(-1*love30)
        tr.right(-1*love30)
        tr.forward(65)

tr.hideturtle()
turtle.done()