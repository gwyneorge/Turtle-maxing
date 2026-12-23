import math
import turtle

screen = turtle.Screen()
screen.setup(820, 820)
screen.tracer(2, 5)

HEX_R = 165       # Hexagon circumradius
TIP_R = 305       # Outer anchor tip radius
FAN_N = 9         # Rays per fan side
HUB_GAP = 22      # Small clearance around the center

def polar(cx, cy, r, deg):
    rad = math.radians(deg)
    return cx + r * math.cos(rad), cy + r * math.sin(rad)

def lerp(p1, p2, t):
    return (p1[0] + (p2[0] - p1[0]) * t, p1[1] + (p2[1] - p1[1]) * t)

def draw_seg(t, a, b):
    t.penup()
    t.goto(a)
    t.pendown()
    t.goto(b)

cx, cy = 0.0, 0.0
hex_v = [polar(cx, cy, HEX_R, 60 * i) for i in range(6)]
tip_v = [polar(cx, cy, TIP_R, 60 * i) for i in range(6)]

turtles = []
for _ in range(6):
    t = turtle.Turtle()
    t.shape("arrow")
    t.pensize(1.6)
    t.speed(0)
    t.color("black")
    turtles.append(t)

def sector_steps(t, i):
    v0 = hex_v[i]
    v_next = hex_v[(i + 1) % 6]
    v_prev = hex_v[(i - 1) % 6]
    tip = tip_v[i]
    angle = 60 * i

    # 1. Hexagon edge, radial spoke, and outer anchor stub
    draw_seg(t, v0, v_next)
    draw_seg(t, polar(cx, cy, HUB_GAP, angle), v0)
    draw_seg(t, tip, polar(cx, cy, TIP_R + 24, angle))
    yield

    # 2. Outer fan: ONLY to the two edges adjacent to v0
    for k in range(1, FAN_N):
        f = k / FAN_N
        draw_seg(t, tip, lerp(v0, v_next, f))
        draw_seg(t, tip, lerp(v0, v_prev, f))
        if k % 2 == 0:
            yield

    # 3. Inner fan: from a point along the spoke out to the adjacent edge
    spoke_anchor = lerp(polar(cx, cy, HUB_GAP, angle), v0, 0.35)
    for k in range(1, FAN_N):
        f = k / FAN_N
        draw_seg(t, spoke_anchor, lerp(v0, v_next, f))
        if k % 2 == 0:
            yield

routines = [sector_steps(t, i) for i, t in enumerate(turtles)]

active = True
while active:
    active = False
    for r in routines:
        try:
            next(r)
            active = True
        except StopIteration:
            pass
    screen.update()

for t in turtles:
    t.hideturtle()
screen.update()
turtle.done()