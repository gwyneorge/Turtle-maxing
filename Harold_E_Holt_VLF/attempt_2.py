import math
import turtle

screen = turtle.Screen()
screen.setup(820, 820)
screen.tracer(2, 5)  # Smooth visible drawing without dragging to a crawl

HEX_R = 165       # Hexagon circumradius
TIP_R = 305       # Outer star-tip radius
HUB_R = 72        # Radius of the 6 inner focal points (controls center void)
FAN_N = 11        # Rays per fan side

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
hub_v = [polar(cx, cy, HUB_R, 60 * i) for i in range(6)]

turtles = []
for _ in range(6):
    t = turtle.Turtle()
    t.shape("arrow")
    t.pensize(1.5)
    t.speed(0)
    t.color("black")
    turtles.append(t)

def sector_steps(t, i):
    v0 = hex_v[i]
    v_next = hex_v[(i + 1) % 6]
    v_prev = hex_v[(i - 1) % 6]
    v_next2 = hex_v[(i + 2) % 6]
    v_prev2 = hex_v[(i - 2) % 6]

    tip = tip_v[i]
    hub = hub_v[i]

    # 1. Hexagon edge + outer anchor tail
    draw_seg(t, v0, v_next)
    draw_seg(t, tip, polar(cx, cy, TIP_R + 28, 60 * i))
    yield

    # 2. Outer fan to both adjacent hexagon edges (forms the sharp star points)
    for k in range(FAN_N + 1):
        f = k / FAN_N
        draw_seg(t, tip, lerp(v0, v_next, f))
        draw_seg(t, tip, lerp(v0, v_prev, f))
        if k % 2 == 0:
            yield

    # 3. Crossing weave: extend rays from each tip across the next-door edges
    for k in range(1, FAN_N):
        f = k / FAN_N
        draw_seg(t, tip, lerp(v_next, v_next2, f))
        draw_seg(t, tip, lerp(v_prev, v_prev2, f))
        if k % 2 == 0:
            yield

    # 4. Inner V-fans from the 6 focal points out to the two adjacent edges
    for k in range(FAN_N + 1):
        f = k / FAN_N
        draw_seg(t, hub, lerp(v0, v_next, f))
        draw_seg(t, hub, lerp(v0, v_prev, f))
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