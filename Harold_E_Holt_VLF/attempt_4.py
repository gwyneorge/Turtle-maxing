import math
import turtle


def polar(cx, cy, radius, angle_deg):
    rad = math.radians(angle_deg)
    return cx + radius * math.cos(rad), cy + radius * math.sin(rad)


def draw_line(t, p1, p2):
    t.penup()
    t.goto(p1)
    t.pendown()
    t.goto(p2)


def draw_diagram(
    hex_radius=150,      # Distance from center to hexagon vertices
    tip_radius=255,      # Distance from center to outer star tips
    fan_rays=11,         # Number of fan lines per lobe (odd looks cleanest)
    hub_radius=22,       # Small inner hub offset for the center spokes
    show_dimensions=False,
):
    screen = turtle.Screen()
    screen.setup(width=900, height=850)
    screen.title("Hexagonal Star Array - Python Turtle")
    screen.tracer(0)

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.color("black")

    cx, cy = 0, 0
    tip_angles = [i * 60 for i in range(6)]          # 0, 60, 120, 180, 240, 300
    vertex_angles = [i * 60 + 30 for i in range(6)]  # 30, 90, 150, 210, 270, 330

    vertices = [polar(cx, cy, hex_radius, a) for a in vertex_angles]
    tips = [polar(cx, cy, tip_radius, a) for a in tip_angles]

    # 1. Draw the central hexagon outline
    t.pensize(2.5)
    for i in range(6):
        draw_line(t, vertices[i], vertices[(i + 1) % 6])

    # 2. Draw outer fan lines from each tip to its opposite hexagon edge
    #    and outer boundary rays to the adjacent hexagon vertices
    t.pensize(1.2)
    for i in range(6):
        tip = tips[i]
        v_left = vertices[i]
        v_right = vertices[(i + 1) % 6]

        # Outer edges of each triangular lobe
        t.pensize(1.8)
        draw_line(t, tip, v_left)
        draw_line(t, tip, v_right)

        # Fan lines across the hexagon face
        t.pensize(1.1)
        for k in range(fan_rays + 1):
            frac = k / fan_rays
            edge_pt = (
                v_left[0] + frac * (v_right[0] - v_left[0]),
                v_left[1] + frac * (v_right[1] - v_left[1]),
            )
            draw_line(t, tip, edge_pt)

        # Short tail/anchor tick at each outer tip (matching the diagram's nodes)
        tail_end = polar(cx, cy, tip_radius + 14, tip_angles[i])
        t.pensize(2.2)
        draw_line(t, tip, tail_end)

    # 3. Draw inner radial fans from each hexagon edge toward the center hub
    for i in range(6):
        v_left = vertices[i]
        v_right = vertices[(i + 1) % 6]
        hub_pt = polar(cx, cy, hub_radius, tip_angles[i])
        center_pt = (cx, cy)

        # Main spine from center through the midpoint of the edge
        mid_edge = (
            0.5 * (v_left[0] + v_right[0]),
            0.5 * (v_left[1] + v_right[1]),
        )
        t.pensize(1.8)
        draw_line(t, center_pt, mid_edge)

        # Inner fan converging near the central hub
        t.pensize(1.0)
        for k in range(1, fan_rays):
            frac = k / fan_rays
            edge_pt = (
                v_left[0] + frac * (v_right[0] - v_left[0]),
                v_left[1] + frac * (v_right[1] - v_left[1]),
            )
            draw_line(t, hub_pt, edge_pt)

    # 4. Short cross-bars near the center (resembling the diagram's hub ticks)
    t.pensize(1.8)
    for a in vertex_angles:
        p_in = polar(cx, cy, hub_radius * 0.65, a)
        p_out = polar(cx, cy, hub_radius * 2.1, a)
        draw_line(t, p_in, p_out)

    # 5. Optional reference labels from the original drawing
    if show_dimensions:
        t.pensize(1)
        left_tip = tips[3]
        left_mid = (
            0.5 * (vertices[3][0] + vertices[4][0]),
            0.5 * (vertices[3][1] + vertices[4][1]),
        )
        t.penup()
        t.goto((left_tip[0] + left_mid[0]) / 2, cy - 22)
        t.write("1300 FT", align="center", font=("Arial", 9, "normal"))

        t.penup()
        t.goto((left_mid[0] + cx) / 2, cy - 22)
        t.write("1200 FT", align="center", font=("Arial", 9, "normal"))

    screen.update()
    screen.exitonclick()


if __name__ == "__main__":
    draw_diagram(show_dimensions=False)