import math
import turtle

HEX_R = 170        # inner hexagon radius (6 towers)
INNER_TIP = 38     # where the wires meet near the centre
OUTER_TIP = 272    # where the wires meet near the outer tower
HALF_WIDTH = 70    # half panel width at the hexagon edge
WIRES = 9          # wires per panel

BG_COLOR = "#0b1d3a"
LINE_COLOR = "#4fe3c1"
SPEED = 6          # 1 = slow, 10 = fast, 0 = fastest

t = turtle.Turtle()


def point(radius, angle, offset=0):
    """Point at `radius` along `angle`, shifted sideways by `offset`."""
    a = math.radians(angle)
    return (radius * math.cos(a) - offset * math.sin(a),
            radius * math.sin(a) + offset * math.cos(a))


def line(*points, width=2):
    t.width(width)
    t.penup()
    t.goto(points[0])
    t.pendown()
    for p in points[1:]:
        t.goto(p)


turtle.setup(700, 700)
turtle.title("Harold E. Holt VLF array")
turtle.bgcolor(BG_COLOR)
t.color(LINE_COLOR)
t.speed(SPEED)
t.hideturtle()

# hexagon
corners = [point(HEX_R, 30 + 60 * i) for i in range(6)]
line(*corners, corners[0], width=3)

apothem = HEX_R * math.cos(math.radians(30))

for i in range(6):
    angle = 60 * i

    # wire panel
    for w in range(WIRES):
        offset = -HALF_WIDTH + 2 * HALF_WIDTH * w / (WIRES - 1)
        line(point(INNER_TIP, angle),
             point(apothem, angle, offset),
             point(OUTER_TIP, angle))

    # feed line
    line(point(0, 0), point(INNER_TIP, angle))

# three centre lines
for angle in (30, 150, 270):
    line(point(0, 0), point(68, angle), width=3)

turtle.done()