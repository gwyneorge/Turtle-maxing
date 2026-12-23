
import math
import turtle


def polar(cx, cy, radius, angle_deg):
    rad = math.radians(angle_deg)
    return cx + radius * math.cos(rad), cy + radius * math.sin(rad)


def draw_line(t, p1, p2, width=1.0, color="black"):
    t.color(color)
    t.pensize(width)
    t.penup()
    t.goto(p1)
    t.pendown()
    t.goto(p2)


def draw_diagram(
    hex_radius=150,      # Center to hexagon vertex
    tip_radius=295,      # Center to outer lobe tip (~1200 + 1300 scale)
    fan_rays=14,         # Rays fanning out from each tip across its hexagon face
    channel_width=14,    # Width of the clear radial bands inside the hexagon
    show_inner_fans=True,
):
    screen = turtle.Screen()
    screen.setup(width=950, height=900)
    screen.title("Hexagonal Star Array - Fixed")
    screen.tracer(0)

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)

    cx, cy = 0, 0
    # Flat-top / vertical-side hexagon: vertices at 30, 90, 150, 210, 270, 330
    vertex_angles = [30 + 60 * i for i in range(6)]
    # Tips centered on each of the 6 faces: 0, 60, 120, 180, 240, 300
    tip_angles = [60 * i for i in range(6)]

    vertices = [polar(cx, cy, hex_radius, a) for a in vertex_angles]
    tips = [polar(cx, cy, tip_radius, a) for a in tip_angles]

    # 1. Outer triangular lobes + fan lines (drawn BEFORE hexagon so edge stays crisp)
    for i in range(6):
        v_a = vertices[i]
        v_b = vertices[(i + 1) % 6]
        tip = tips[i]

        # Fan lines from tip to evenly spaced points along the hexagon face
        for k in range(fan_rays + 1):
            frac = k / fan_rays
            edge_pt = (
                v_a[0] + frac * (v_b[0] - v_a[0]),
                v_a[1] + frac * (v_b[1] - v_a[1]),
            )
            w = 2.0 if k in (0, fan_rays) else 1.0
            draw_line(t, tip, edge_pt, width=w, color="black")

        # Small bent anchor/tail at each tip (matching the scan's outer ticks)
        tail_mid = polar(cx, cy, tip_radius + 14, tip_angles[i])
        tail_end = polar(
            tail_mid[0],
            tail_mid[1],
            14,
            tip_angles[i] - 28,  # slight bend like the scan
        )
        draw_line(t, tip, tail_mid, width=2.2, color="black")
        draw_line(t, tail_mid, tail_end, width=2.0, color="black")

    # 2. Inner radial fans inside each hexagon sector (converging toward center)
    if show_inner_fans:
        for i in range(6):
            v_a = vertices[i]
            v_b = vertices[(i + 1) % 6]
            sector_angle = tip_angles[i]
            hub_pt = polar(cx, cy, 18, sector_angle)

            for k in range(1, fan_rays):
                frac = k / fan_rays
                edge_pt = (
                    v_a[0] + frac * (v_b[0] - v_a[0]),
                    v_a[1] + frac * (v_b[1] - v_a[1]),
                )
                draw_line(t, hub_pt, edge_pt, width=0.9, color="black")

    # 3. White radial channels from center to each face midpoint (like the scan)
    for a in tip_angles:
        edge_mid = polar(cx, cy, hex_radius * math.cos(math.radians(30)), a)
        draw_line(t, (cx, cy), edge_mid, width=channel_width, color="white")
        # Thin border lines along the channel edges
        perp = math.radians(a + 90)
        offset = channel_width * 0.5
        for sign in (-1, 1):
            dx = offset * sign * math.cos(perp)
            dy = offset * sign * math.sin(perp)
            draw_line(
                t,
                (cx + dx, cy + dy),
                (edge_mid[0] + dx, edge_mid[1] + dy),
                width=1.2,
                color="black",
            )

    # 4. Crisp central hexagon outline
    for i in range(6):
        draw_line(t, vertices[i], vertices[(i + 1) % 6], width=2.6, color="black")

    # 5. Small hub cross at center
    for a in tip_angles:
        p_end = polar(cx, cy, 26, a)
        draw_line(t, (cx, cy), p_end, width=1.6, color="black")

    screen.update()
    screen.exitonclick()


if __name__ == "__main__":
    draw_diagram()