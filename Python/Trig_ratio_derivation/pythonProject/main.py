import tkinter as tk
import math
import time

current_angle = 45
angle_slider = None

current_action = None
root = tk.Tk()
root.title("Trigonometric Derivation Tool")
root.state('zoomed')


def on_space(event):
    global current_action
    if current_action:
        current_action()


root.bind("<space>", on_space)

# -------- LAYOUT --------
main_frame = tk.Frame(root, bg="#121212")
main_frame.pack(fill=tk.BOTH, expand=True)

canvas = tk.Canvas(main_frame, bg="#121212")  # dark background
canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)


button_frame = tk.Frame(root, bg="#121212")
button_frame.pack(side=tk.BOTTOM, fill=tk.X)

extra_frame = tk.Frame(root, bg="#121212")
extra_frame.pack(side=tk.BOTTOM, fill=tk.X)

points = {}
step_index = 0


# -------- FRACTION --------
def draw_fraction(x, y, numerator, denominator):
    canvas.create_text(x, y - 12, text=numerator,
                       font=("Arial", 15), fill="cyan", tags="math")
    canvas.create_line(x - 18, y, x + 18, y, width=2, fill="white", tags="math")
    canvas.create_text(x, y + 12, text=denominator,
                       font=("Arial", 15), fill="cyan", tags="math")


# -------- ANGLE ARC --------
def animate_angle_arc(O, r, angle):
    for i in range(1, 30):
        ext = angle * (i/30)
        canvas.delete("arc")

        canvas.create_arc(O[0]-r, O[1]-r, O[0]+r, O[1]+r,
                          start=0, extent=ext,
                          style="arc", outline="red", width=3, tags="arc")

        mid = math.radians(ext/2)
        x = O[0] + (r+15)*math.cos(mid) + 15
        y = O[1] - (r+15)*math.sin(mid)

        canvas.delete("theta")
        canvas.create_text(x, y, text=f"θ = {angle}°",
                           fill="red", font=("Arial", 13, "bold"), tags="theta")

        root.update()
        time.sleep(0.02)


def draw_angle_arc(O, r, angle):
    canvas.delete("arc")
    canvas.delete("theta")

    canvas.create_arc(
        O[0]-r, O[1]-r,
        O[0]+r, O[1]+r,
        start=0,
        extent=angle,
        style="arc",
        outline="red",
        width=3,
        tags="arc"
    )

    mid = math.radians(angle / 2)

    x = O[0] + (r + 15) * math.cos(mid) + 15
    y = O[1] - (r + 15) * math.sin(mid)

    canvas.create_text(
        x, y,
        text=f"θ = {round(angle)}°",
        fill="red",
        font=("Arial", 13, "bold"),
        tags="theta"
    )


def animate_angle_arc_BOC(O, B, C, r, angle):
    # angle of OB (starting direction)
    start_angle = math.degrees(math.atan2(-(B[1]-O[1]), (B[0]-O[0])))

    for i in range(1, 30):
        ext = -angle * (i/30)   # NEGATIVE → clockwise rotation

        canvas.delete("arc2")

        canvas.create_arc(O[0]-r, O[1]-r, O[0]+r, O[1]+r,
                          start=start_angle, extent=ext,
                          style="arc", outline="red", width=3, tags="arc2")

        mid = math.radians(start_angle + ext/2)
        x = O[0] + (r+15)*math.cos(mid) + 15
        y = O[1] - (r+15)*math.sin(mid)

        canvas.delete("theta2")
        canvas.create_text(x, y,
                           text=f"θ = {angle}°",
                           fill="red",
                           font=("Arial", 13, "bold"),
                           tags="theta2")

        root.update()
        time.sleep(0.02)


# -------- ANGLE LABEL --------
def place_angle_label(vertex, p1, p2, text, radius=40):
    a1 = math.atan2(p1[1]-vertex[1], p1[0]-vertex[0])
    a2 = math.atan2(p2[1]-vertex[1], p2[0]-vertex[0])

    mid = (a1 + a2) / 2

    x = vertex[0] + radius * math.cos(mid)
    y = vertex[1] + radius * math.sin(mid)

    canvas.create_text(x, y, text=text,
                       fill="orange", font=("Arial", 12, "bold"))


# -------- IMPROVED LENGTH LABEL --------
def label_length(p1, p2, text, offset=20, shift_x=0, shift_y=0):
    mid_x = (p1[0] + p2[0]) / 2
    mid_y = (p1[1] + p2[1]) / 2

    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]

    length = math.hypot(dx, dy)
    if length == 0:
        return

    # Perpendicular direction
    nx = -dy / length
    ny = dx / length

    # -------- FIND TRIANGLE CENTER --------
    if len(points) >= 3:
        cx = sum(p[0] for p in points.values()) / len(points)
        cy = sum(p[1] for p in points.values()) / len(points)

        # Vector from midpoint → center
        vx = cx - mid_x
        vy = cy - mid_y

        # Dot product to check direction
        dot = nx * vx + ny * vy

        # If pointing inside → flip direction
        if dot > 0:
            nx *= -1
            ny *= -1

    # Final position
    x = mid_x + nx * offset + shift_x
    y = mid_y + ny * offset + shift_y

    canvas.create_text(x, y,
                       text=text,
                       fill="yellow",
                       font=("Arial", 12, "bold"),
                       tags="length")


def place_text_near_line(p1, p2, text, dx=0, dy=0):
    mid_x = (p1[0] + p2[0]) / 2
    mid_y = (p1[1] + p2[1]) / 2

    canvas.create_text(
        mid_x + dx,
        mid_y + dy,
        text=text,
        fill="cyan",
        font=("Arial", 12, "bold"),
        tags="length"
    )


def draw_dynamic_triangle(angle):
    canvas.delete("dynamic")
    canvas.delete("angle_text")
    canvas.delete("length")

    origin = (250, 350)

    scale = 220   # ← ADD THIS

    rad = math.radians(angle)

    hyp = scale

    base = hyp * math.cos(rad)
    height = hyp * math.sin(rad)

    O = origin
    B = (origin[0] + base, origin[1])
    A = (origin[0] + base, origin[1] - height)

    # triangle
    canvas.create_line(O, B, width=4,
                       fill="white",
                       tags="dynamic")

    canvas.create_line(B, A, width=4,
                       fill="#00e5ff",
                       tags="dynamic")

    canvas.create_line(O, A, width=4,
                       fill="yellow",
                       tags="dynamic")

    # labels
    canvas.create_text(O[0]-15, O[1]+15,
                       text="O",
                       fill="white",
                       font=("Arial", 14, "bold"),
                       tags="dynamic")

    canvas.create_text(B[0]+15, B[1]+10,
                       text="B",
                       fill="white",
                       font=("Arial", 14, "bold"),
                       tags="dynamic")

    canvas.create_text(A[0], A[1]-15,
                       text="A",
                       fill="white",
                       font=("Arial", 14, "bold"),
                       tags="dynamic")

    # angle arc
    # Show angle arc only above 15°
    if angle > 15:
        draw_angle_arc(O, 40, angle)
    else:
        canvas.delete("arc")
        canvas.delete("theta")

    # angle display
    canvas.create_text(250, 60,
                       text=f"θ = {round(angle)}°",
                       fill="orange",
                       font=("Arial", 22, "bold"),
                       tags="angle_text")

    # side labels
    sin_val = math.sin(rad)
    cos_val = math.cos(rad)

    # Rounded values
    sin_text = f"{sin_val:.2f}"
    cos_text = f"{cos_val:.2f}"

    # Hypotenuse
    label_length(O, A, "1", offset=-15)

    # Base (move slightly right near 0°)
    shift = 25 if angle < 8 else 0

    label_length(
        O, B,
        cos_text,
        shift_x=shift
    )

    # Perpendicular
    if angle > 0:
        label_length(B, A, sin_text)


def update_angle(val):
    angle = float(val)

    draw_dynamic_triangle(angle)

    # Remove old collapse text
    canvas.delete("collapse_text")

    # When angle reaches 0°
    if angle <= 0.5:
        canvas.create_text(
            350, 400,
            text="AB = 0",
            fill="yellow",
            font=("Arial", 24, "bold"),
            tags="collapse_text"
        )

        # Enable next button
        for widget in extra_frame.winfo_children():
            if isinstance(widget, tk.Button):
                widget.config(state="normal")

    else:
        # Disable next button
        for widget in extra_frame.winfo_children():
            if isinstance(widget, tk.Button):
                widget.config(state="disabled")


def animate_to_zero():
    global angle_slider

    for ang in range(45, -1, -1):
        draw_dynamic_triangle(ang)

        if angle_slider:
            angle_slider.set(ang)

        root.update()
        time.sleep(0.03)


def start_zero_animation():
    global angle_slider, current_action

    canvas.delete("dynamic")
    canvas.delete("arc")
    canvas.delete("theta")

    for w in extra_frame.winfo_children():
        w.destroy()

    # Start from 45°
    draw_dynamic_triangle(45)

    # -------- SLIDER --------
    angle_slider = tk.Scale(
        extra_frame,
        from_=45,
        to=0,
        orient=tk.HORIZONTAL,
        length=400,
        bg="#121212",
        fg="white",
        troughcolor="#333333",
        highlightthickness=0,
        command=update_angle
    )

    angle_slider.set(45)
    angle_slider.pack(pady=10)

    # -------- NEXT STEP --------
    current_action = show_zero_ratios

    tk.Button(
        extra_frame,
        text="Next →",
        command=show_zero_ratios,
        bg="#1f1f1f",
        fg="white"
    ).pack(pady=5)


def show_zero_ratios():
    canvas.delete("math")

    x = 650
    gap = 90

    # sin0
    y = 120
    canvas.create_text(x, y,
                       text="sin0° =",
                       fill="white",
                       font=("Arial", 16),
                       tags="math")
    draw_fraction(x + gap, y, "AB", "AO")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x+gap+70, y, "0", "1")

    canvas.create_text(x+gap+140, y,
                       text="= 0",
                       fill="cyan",
                       font=("Arial", 16, "bold"),
                       tags="math")

    # cos0
    y = 180
    canvas.create_text(x, y,
                       text="cos0° =",
                       fill="white",
                       font=("Arial", 16),
                       tags="math")
    draw_fraction(x + gap, y, "OB", "AO")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x+gap+70, y, "1", "1")

    canvas.create_text(x+gap+140, y,
                       text="= 1",
                       fill="cyan",
                       font=("Arial", 16, "bold"),
                       tags="math")

    # tan0
    y = 240
    canvas.create_text(x, y,
                       text="tan0° =",
                       fill="white",
                       font=("Arial", 16),
                       tags="math")
    draw_fraction(x + gap, y, "AB", "OB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))

    draw_fraction(x+gap+70, y, "0", "1")

    canvas.create_text(x+gap+140, y,
                       text="= 0",
                       fill="cyan",
                       font=("Arial", 16, "bold"),
                       tags="math")

    # cot0
    y = 300
    canvas.create_text(x, y,
                       text="cot0° =",
                       fill="white",
                       font=("Arial", 16),
                       tags="math")
    draw_fraction(x + gap, y, "OB", "AB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x + gap + 70, y, "1", "0")

    canvas.create_text(x + gap + 195, y,
                       text="= ∞ (Undefined)",
                       fill="cyan",
                       font=("Arial", 16, "bold"),
                       tags="math")

    # sec0
    y = 360
    canvas.create_text(x, y,
                       text="sec0° =",
                       fill="white",
                       font=("Arial", 16),
                       tags="math")
    draw_fraction(x + gap, y, "AO", "OB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))

    draw_fraction(x + gap + 70, y, "1", "1")

    canvas.create_text(x + gap + 140, y,
                       text="= 1",
                       fill="cyan",
                       font=("Arial", 16, "bold"),
                       tags="math")

    # cosec0
    y = 420
    canvas.create_text(x, y,
                       text="cosec0° =",
                       fill="white",
                       font=("Arial", 16),
                       tags="math")
    draw_fraction(x + gap, y, "AO", "AB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))

    draw_fraction(x + gap + 70, y, "1", "0")

    canvas.create_text(x + gap + 195, y,
                       text="= ∞ (Undefined)",
                       fill="cyan",
                       font=("Arial", 16, "bold"),
                       tags="math")


def draw_dynamic_triangle_90(angle):
    canvas.delete("dynamic")
    canvas.delete("angle_text")
    canvas.delete("length")
    canvas.delete("collapse_text")

    origin = (250, 350)
    scale = 220

    rad = math.radians(angle)

    hyp = scale

    base = hyp * math.cos(rad)
    height = hyp * math.sin(rad)

    O = origin
    B = (origin[0] + base, origin[1])
    A = (origin[0] + base, origin[1] - height)

    # triangle
    canvas.create_line(O, B,
                       width=4,
                       fill="white",
                       tags="dynamic")

    canvas.create_line(B, A,
                       width=4,
                       fill="#00e5ff",
                       tags="dynamic")

    canvas.create_line(O, A,
                       width=4,
                       fill="yellow",
                       tags="dynamic")

    # labels
    canvas.create_text(O[0]-15, O[1]+15,
                       text="O",
                       fill="white",
                       font=("Arial", 14, "bold"),
                       tags="dynamic")

    canvas.create_text(B[0]+15, B[1]+10,
                       text="B",
                       fill="white",
                       font=("Arial", 14, "bold"),
                       tags="dynamic")

    canvas.create_text(A[0], A[1]-15,
                       text="A",
                       fill="white",
                       font=("Arial", 14, "bold"),
                       tags="dynamic")

    # STATIC ARC
    if angle < 78:
        draw_angle_arc(O, 40, angle)
    else:
        canvas.delete("arc")
        canvas.delete("theta")

    canvas.create_text(
        250, 60,
        text=f"θ = ∠AOB = {round(angle)}°",
        fill="orange",
        font=("Arial", 22, "bold"),
        tags="theta"
    )

    # live values
    sin_val = math.sin(rad)
    cos_val = math.cos(rad)

    sin_text = f"{sin_val:.2f}"
    cos_text = f"{cos_val:.2f}"

    # Hypotenuse label
    # AO label ALWAYS LEFT
    place_text_near_line(
        O, A,
        "1",
        dx=-35
    )

    # AB label ALWAYS RIGHT
    place_text_near_line(
        B, A,
        sin_text,
        dx=35
    )

    # base
    if angle < 89.5:
        label_length(O, B, cos_text)

    # when approaching 90°
    if angle >= 89.5:
        canvas.create_text(
            250, 400,
            text="OB = 0",
            fill="yellow",
            font=("Arial", 24, "bold"),
            tags="collapse_text"
        )


def update_angle_90(val):
    angle = float(val)

    draw_dynamic_triangle_90(angle)

    # Enable next only at 90°
    for widget in extra_frame.winfo_children():
        if isinstance(widget, tk.Button):

            if angle >= 89.5:
                widget.config(state="normal")
            else:
                widget.config(state="disabled")


def start_ninety_animation():
    global angle_slider, current_action

    canvas.delete("all")

    for w in extra_frame.winfo_children():
        w.destroy()

    draw_dynamic_triangle_90(45)

    angle_slider = tk.Scale(
        extra_frame,
        from_=45,
        to=90,
        orient=tk.HORIZONTAL,
        length=400,
        bg="#121212",
        fg="white",
        troughcolor="#333333",
        highlightthickness=0,
        command=update_angle_90
    )

    angle_slider.set(45)
    angle_slider.pack(pady=10)

    current_action = show_ninety_ratios

    next_btn = tk.Button(
        extra_frame,
        text="Next →",
        command=show_ninety_ratios,
        bg="#1f1f1f",
        fg="white",
        state="disabled"
    )

    next_btn.pack(pady=5)


def show_ninety_ratios():
    canvas.delete("math")

    x = 650
    gap = 90

    # sin90
    y = 120
    canvas.create_text(x, y,
                       text="sin90° =",
                       fill="white",
                       font=("Arial", 16),
                       tags="math")

    draw_fraction(x + gap, y, "AB", "AO")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x+gap+70, y, "1", "1")

    canvas.create_text(x+gap+140, y,
                       text="= 1",
                       fill="cyan",
                       font=("Arial", 16, "bold"),
                       tags="math")

    # cos90
    y = 180
    canvas.create_text(x, y,
                       text="cos90° =",
                       fill="white",
                       font=("Arial", 16),
                       tags="math")

    draw_fraction(x + gap, y, "OB", "AO")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))

    draw_fraction(x+gap+70, y, "0", "1")

    canvas.create_text(x+gap+140, y,
                       text="= 0",
                       fill="cyan",
                       font=("Arial", 16, "bold"),
                       tags="math")

    # tan90
    y = 240
    canvas.create_text(x, y,
                       text="tan90° =",
                       fill="white",
                       font=("Arial", 16),
                       tags="math")

    draw_fraction(x + gap, y, "AB", "OB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x+gap+70, y, "1", "0")

    canvas.create_text(x+gap+195, y,
                       text="= ∞ (Undefined)",
                       fill="orange",
                       font=("Arial", 16, "bold"),
                       tags="math")

    # cot90
    y = 300
    canvas.create_text(x, y,
                       text="cot90° =",
                       fill="white",
                       font=("Arial", 16),
                       tags="math")
    draw_fraction(x + gap, y, "OB", "AB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x+gap+70, y, "0", "1")

    canvas.create_text(x+gap+140, y,
                       text="= 0",
                       fill="cyan",
                       font=("Arial", 16, "bold"),
                       tags="math")

    # sec90
    y = 360
    canvas.create_text(x, y,
                       text="sec90° =",
                       fill="white",
                       font=("Arial", 16),
                       tags="math")
    draw_fraction(x + gap, y, "AO", "OB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x + gap + 70, y, "1", "0")

    canvas.create_text(x + gap + 195, y,
                       text="= ∞ (Undefined)",
                       fill="orange",
                       font=("Arial", 16, "bold"),
                       tags="math")

    # cosec90
    y = 420
    canvas.create_text(x, y,
                       text="cosec90° =",
                       fill="white",
                       font=("Arial", 16),
                       tags="math")
    draw_fraction(x + gap, y, "AO", "AB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))

    draw_fraction(x + gap + 70, y, "1", "1")

    canvas.create_text(x + gap + 140, y,
                       text="= 1",
                       fill="orange",
                       font=("Arial", 16, "bold"),
                       tags="math")


# -------- DRAW TRIANGLE --------
def draw_triangle(angle):
    global current_action

    global points
    canvas.delete("all")

    for w in extra_frame.winfo_children():
        w.destroy()

    origin = (250, 260)
    scale = 140

    if angle == 0:
        draw_dynamic_triangle(45)

        # global current_action
        current_action = start_zero_animation

        tk.Button(extra_frame,
                  text="Next →",
                  command=start_zero_animation,
                  bg="#1f1f1f",
                  fg="white").pack(pady=5)

        return

    if angle == 90:
        draw_dynamic_triangle_90(45)

        # global current_action
        current_action = start_ninety_animation

        tk.Button(
            extra_frame,
            text="Next →",
            command=start_ninety_animation,
            bg="#1f1f1f",
            fg="white"
        ).pack(pady=5)

        return

    hyp = 2 * scale
    rad = math.radians(angle)

    base = hyp * math.cos(rad)
    height = hyp * math.sin(rad)

    O = origin
    B = (origin[0] + base, origin[1])
    A = (origin[0] + base, origin[1] - height)

    points = {"A": A, "B": B, "O": O}

    canvas.create_line(O, A, width=3, fill="white")
    canvas.create_line(O, B, width=3, fill="white")
    canvas.create_line(A, B, width=3, fill="white")

    canvas.create_text(A[0], A[1]-10, text="A", fill="white", font=("Arial", 16))
    canvas.create_text(B[0]+15, B[1]+10, text="B", fill="white", font=("Arial", 16))
    canvas.create_text(O[0]-10, O[1]+10, text="O", fill="white", font=("Arial", 16))

    animate_angle_arc(O, 40, angle)

    if angle == 30:
        current_action = step1
        label_length(O, A, "2")

        tk.Button(extra_frame, text="Start Proof →",
                  command=step1).pack(pady=5)
    elif angle == 45:
        current_action = step1_45
        # Label equal sides
        label_length(O, B, "1")
        label_length(B, A, "1")

        tk.Button(extra_frame, text="Start Proof →",
                  command=step1_45).pack(pady=5)


def show_45_ratios():
    canvas.delete("math")

    A, B, O = points["A"], points["B"], points["O"]

    # Keep hypotenuse visible
    label_length(O, A, "√2")

    x = 600
    gap = 90

    # ---- sin45 ----
    y = 120
    canvas.create_text(x, y, text="sin45° =", fill="white", font=("Arial", 16))
    draw_fraction(x+gap, y, "AB", "AO")
    canvas.create_text(x+gap+40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x+gap+80, y, "1", "√2")

    # ---- cos45 ----
    y = 180
    canvas.create_text(x, y, text="cos45° =", fill="white", font=("Arial", 16))
    draw_fraction(x+gap, y, "OB", "AO")
    canvas.create_text(x+gap+40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x+gap+80, y, "1", "√2")

    # ---- tan45 ----
    y = 240
    canvas.create_text(x, y, text="tan45° =", fill="white", font=("Arial", 16))
    draw_fraction(x+gap, y, "AB", "OB")
    canvas.create_text(x+gap+40, y, text="=", fill="white", font=("Arial", 16))
    canvas.create_text(x+gap+80, y, text="1", fill="cyan", font=("Arial", 16), tags="math")

    # ---- cot45 ----
    y = 300
    canvas.create_text(x, y, text="cot45° =", fill="white", font=("Arial", 16))
    draw_fraction(x+gap, y, "OB", "AB")
    canvas.create_text(x+gap+40, y, text="=", fill="white", font=("Arial", 16))
    canvas.create_text(x+gap+80, y, text="1", fill="cyan", font=("Arial", 16), tags="math")

    # ---- sec45 ----
    y = 360
    canvas.create_text(x, y, text="sec45° =", fill="white", font=("Arial", 16))
    draw_fraction(x+gap, y, "AO", "OB")
    canvas.create_text(x+gap+40, y, text="=", fill="white", font=("Arial", 16))
    canvas.create_text(x + gap + 80, y, text="√2", fill="cyan", font=("Arial", 16), tags="math")

    # ---- cosec45 ----
    y = 420
    canvas.create_text(x, y, text="cosec45° =", fill="white", font=("Arial", 16))
    draw_fraction(x+gap, y, "AO", "AB")
    canvas.create_text(x+gap+40, y, text="=", fill="white", font=("Arial", 16))
    canvas.create_text(x + gap + 80, y, text="√2", fill="cyan", font=("Arial", 16), tags="math")


# -------- STEP 1 --------
def step1():
    global current_action
    current_action = step2
    animate_congruent()

    O = points["O"]
    B = points["B"]
    C = points["C"]

    # Draw ONLY the new angle (BOC)
    animate_angle_arc_BOC(O, B, C, 40, 30)

    # info_label.config(text="Step 1: Construct equal angle at BOC")
    canvas.delete("length")

    A, B, O, C = points["A"], points["B"], points["O"], points["C"]

    label_length(O, A, "2")
    label_length(O, C, "2")
    label_length(A, B, "1")
    label_length(B, C, "1")

    A, B, O, C = points["A"], points["B"], points["O"], points["C"]

    # Angle BAO (vertex at A)
    place_angle_label(A, B, O, "60°")

    # Angle BCO (vertex at C)
    place_angle_label(C, B, O, "60°")

    current_action = step2

    tk.Button(extra_frame, text="Next →",
              command=step2).pack(pady=5)


# -------- STEP 2 --------
def step2():
    global current_action
    current_action = step3
    canvas.delete("length")

    A, B, O, C = points["A"], points["B"], points["O"], points["C"]

    label_length(O, A, "2")
    label_length(O, C, "2")
    label_length(A, B, "1")
    label_length(B, C, "1")

    # OB calculation placed UNDER OB
    mid_x = (O[0] + B[0]) / 2 + 20
    mid_y = (O[1] + B[1]) / 2 + 15

    steps = [
        ("√(2² - 1²)", "cyan"),
        ("= √3", "yellow")
    ]

    for i, (t, color) in enumerate(steps):
        canvas.create_text(mid_x, mid_y + i * 28,
                           text=t,
                           fill=color,
                           font=("Arial", 16, "bold"),
                           tags="math")
        root.update()
        time.sleep(0.5)

    # info_label.config(text="Step 2: Find OB using Pythagoras")
    # -------- ADD ANGLE LABELS --------
    A, B, O, C = points["A"], points["B"], points["O"], points["C"]

    # Angle BAO (vertex at A)
    place_angle_label(A, B, O, "60°")

    # Angle BCO (vertex at C)
    place_angle_label(C, B, O, "60°")

    tk.Button(extra_frame, text="Next →",
              command=step3).pack(pady=5)


def step1_45():
    global current_action
    current_action = show_45_ratios
    canvas.delete("length")

    A, B, O = points["A"], points["B"], points["O"]

    label_length(A, B, "1")
    label_length(B, O, "1")

    # Hypotenuse calculation display
    mid_x = (O[0] + A[0]) / 2 - 65
    mid_y = (O[1] + A[1]) / 2

    steps = [
        "√(1² + 1²)",
        "= √2"
    ]

    for i, t in enumerate(steps):
        canvas.create_text(mid_x, mid_y + i * 28,
                           text=t,
                           fill="cyan",
                           font=("Arial", 16, "bold"),
                           tags="math")
        root.update()
        time.sleep(0.5)

    # Button to go to ratios
    tk.Button(extra_frame, text="Show Ratios →",
              command=show_45_ratios,
              bg="#1f1f1f", fg="white").pack(pady=5)


# -------- STEP 3 --------
def step3():
    global current_action
    current_action = step4
    canvas.delete("math")

    A, B, O = points["A"], points["B"], points["O"]

    # keep OB = √3 visible
    label_length(O, B, "√3")

    x = 600
    gap = 90   # small horizontal spacing

    # ---- sin30 ----
    y = 120
    canvas.create_text(x, y, text="sin30° =", fill="white", font=("Arial", 16))
    draw_fraction(x+gap, y, "AB", "AO")
    canvas.create_text(x+gap+40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x+gap+80, y, "1", "2")

    # ---- cos30 ----
    y = 180
    canvas.create_text(x, y, text="cos30° =", fill="white", font=("Arial", 16))
    draw_fraction(x+gap, y, "OB", "AO")
    canvas.create_text(x+gap+40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x+gap+80, y, "√3", "2")

    # ---- tan30 ----
    y = 240
    canvas.create_text(x, y, text="tan30° =", fill="white", font=("Arial", 16))
    draw_fraction(x+gap, y, "AB", "OB")
    canvas.create_text(x+gap+40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x+gap+80, y, "1", "√3")

    y = 300
    canvas.create_text(x, y, text="cot30° =", fill="white", font=("Arial", 16))
    draw_fraction(x + gap, y, "OB", "AB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    canvas.create_text(x+gap+80, y, text="√3", fill="white", font=("Arial", 16), tags="math")

    y = 360
    canvas.create_text(x, y, text="sec30° =", fill="white", font=("Arial", 16))
    draw_fraction(x + gap, y, "AO", "OB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x + gap + 80, y, "2", "√3")

    y = 420
    canvas.create_text(x, y, text="cosec30° =", fill="white", font=("Arial", 16))
    draw_fraction(x + gap, y, "AO", "AB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    canvas.create_text(x+gap+80, y, text="2", fill="white", font=("Arial", 16), tags="math")

    tk.Button(extra_frame, text="Next →",
              command=step4).pack(pady=5)


def step4():

    canvas.delete("math")

    A, B, O = points["A"], points["B"], points["O"]

    # keep OB = √3 visible
    label_length(O, B, "√3")

    x = 600
    gap = 90  # small horizontal spacing

    # ---- sin30 ----
    y = 120
    canvas.create_text(x, y, text="sin30° =", fill="white", font=("Arial", 16))
    draw_fraction(x + gap, y, "AB", "AO")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x + gap + 80, y, "1", "2")

    # ---- cos30 ----
    y = 180
    canvas.create_text(x, y, text="cos30° =", fill="white", font=("Arial", 16))
    draw_fraction(x + gap, y, "OB", "AO")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x + gap + 80, y, "√3", "2")

    # ---- tan30 ----
    y = 240
    canvas.create_text(x, y, text="tan30° =", fill="white", font=("Arial", 16))
    draw_fraction(x + gap, y, "AB", "OB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x + gap + 80, y, "1", "√3")

    y = 300
    canvas.create_text(x, y, text="cot30° =", fill="white", font=("Arial", 16))
    draw_fraction(x + gap, y, "OB", "AB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    canvas.create_text(x + gap + 80, y, text="√3", fill="white", font=("Arial", 16), tags="math")

    y = 360
    canvas.create_text(x, y, text="sec30° =", fill="white", font=("Arial", 16))
    draw_fraction(x + gap, y, "AO", "OB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x + gap + 80, y, "2", "√3")

    y = 420
    canvas.create_text(x, y, text="cosec30° =", fill="white", font=("Arial", 16))
    draw_fraction(x + gap, y, "AO", "AB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    canvas.create_text(x + gap + 80, y, text="2", fill="white", font=("Arial", 16), tags="math")

    x = 900
    gap = 90  # small horizontal spacing

    # ---- sin60 ----
    y = 120
    canvas.create_text(x, y, text="sin60° =", fill="white", font=("Arial", 16))
    draw_fraction(x + gap, y, "OB", "AO")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x + gap + 80, y, "√3", "2")

    # ---- cos60 ----
    y = 180
    canvas.create_text(x, y, text="cos60° =", fill="white", font=("Arial", 16))
    draw_fraction(x + gap, y, "AB", "AO")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x + gap + 80, y, "1", "2")

    # ---- tan60 ----
    y = 240

    canvas.create_text(x, y, text="tan60° =", fill="white", font=("Arial", 16))
    draw_fraction(x + gap, y, "OB", "AB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    canvas.create_text(x + gap + 80, y, text="√3", fill="white", font=("Arial", 16), tags="math")

    y = 300

    canvas.create_text(x, y, text="cot60° =", fill="white", font=("Arial", 16))
    draw_fraction(x + gap, y, "AB", "OB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x + gap + 80, y, "1", "√3")

    y = 360

    canvas.create_text(x, y, text="sec60° =", fill="white", font=("Arial", 16))
    draw_fraction(x + gap, y, "AO", "AB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    canvas.create_text(x + gap + 80, y, text="2", fill="white", font=("Arial", 16), tags="math")

    y = 420

    canvas.create_text(x, y, text="cosec60° =", fill="white", font=("Arial", 16))
    draw_fraction(x + gap, y, "AO", "OB")
    canvas.create_text(x + gap + 40, y, text="=", fill="white", font=("Arial", 16))
    draw_fraction(x + gap + 80, y, "2", "√3")

    # info_label.config(text="Step 3: Trigonometric ratios (ratio → values)")


# -------- CONGRUENT --------
def animate_congruent():
    A, O, B = points["A"], points["O"], points["B"]
    target = (A[0], O[1] + (O[1] - A[1]))

    for i in range(30):
        t = i / 30
        x = O[0] + (target[0] - O[0]) * t
        y = O[1] + (target[1] - O[1]) * t

        canvas.delete("temp")
        canvas.create_line(O, (x, y), fill="white", width=2, tags="temp")
        canvas.create_line(B, (x, y), fill="white", width=2, tags="temp")

        root.update()
        time.sleep(0.02)

    canvas.delete("temp")

    points["C"] = target

    canvas.create_line(O, target, width=3, fill="#00e5ff")
    canvas.create_line(B, target, width=3, fill="#00e5ff")
    canvas.create_text(target[0], target[1] + 10, text="C", fill="#00e5ff", font=("Arial", 16))


# -------- BUTTONS --------
for a in [0, 30, 45, 60, 90]:
    tk.Button(button_frame, text=f"{a}°",
              command=lambda x=a: draw_triangle(x),
              width=10,bg="#1f1f1f", fg="white", activebackground="#333333",
              activeforeground="white").pack(side=tk.LEFT, padx=5, pady=5)

root.mainloop()
