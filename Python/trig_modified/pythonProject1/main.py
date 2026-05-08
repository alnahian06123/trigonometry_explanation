import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button
from matplotlib.patches import Arc, Rectangle

R = 2

# --- Bigger figure ---
fig, ax = plt.subplots(figsize=(20, 12))  # great for presentations
plt.subplots_adjust(bottom=0.25)

# --- Expanded view ---
ax.set_xlim(-3, 5.5)
ax.set_ylim(-3, 3)
ax.set_aspect('equal')
ax.set_title("Interactive Trigonometry Visualizer")

# --- Circle ---
circle = plt.Circle((0, 0), R, fill=False, linestyle=':')
ax.add_patch(circle)

# --- Points ---
A, = ax.plot([], [], 'ro')
B, = ax.plot([], [], 'go')
O, = ax.plot([0], [0], 'yo')

# --- Triangle lines ---
line_OA, = ax.plot([], [], linewidth=3)
line_OB, = ax.plot([], [], linewidth=3)
line_AB, = ax.plot([], [], linewidth=3)

# --- Angle arc ---
angle_arc = Arc((0, 0), 1.2, 1.2, angle=0, theta1=0, theta2=0, color='black')
ax.add_patch(angle_arc)

# --- Labels ---
label_A = ax.text(0, 0, "A")
label_B = ax.text(0, 0, "B")
label_O = ax.text(0, 0, "O")

# --- Side length labels ---
label_AB = ax.text(0, 0, "")
label_OB = ax.text(0, 0, "")
label_AO = ax.text(0, 0, "")

# --- Panel (right side) ---
panel_box = Rectangle((2.6, -2.5), 2.75, 4.5, fill=False)
ax.add_patch(panel_box)

text_angle = ax.text(2.8, 1.4, "", fontsize=11)

text_values = ax.text(
    2.8, 1.1, "",
    fontsize=11,
    va='top',
    linespacing=1.6
)

# --- Slider ---
ax_slider = plt.axes([0.2, 0.15, 0.6, 0.03])
slider = Slider(ax_slider, 'θ', 0.001, np.pi/2 - 0.001, valinit=0.1)

# --- Snap buttons ---
snap_angles = [
    ("0°", 0.001),
    ("30°", np.pi/6),
    ("45°", np.pi/4),
    ("60°", np.pi/3),
    ("90°", np.pi/2 - 0.001),
]

buttons = []

for i, (label, val) in enumerate(snap_angles):
    ax_btn = plt.axes([0.1 + i*0.15, 0.05, 0.1, 0.05])
    btn = Button(ax_btn, label)

    btn.on_clicked(lambda event, v=val: slider.set_val(v))

    buttons.append(btn)

def exact_trig_latex(t):
    deg = round(np.degrees(t))

    table = {
        0: (
            "0", "1", "0", r"\infty", "1", r"\infty"
        ),
        30: (
            r"\frac{1}{2}",
            r"\frac{\sqrt{3}}{2}",
            r"\frac{1}{\sqrt{3}}",
            r"\sqrt{3}",
            r"\frac{2}{\sqrt{3}}",
            "2"
        ),
        45: (
            r"\frac{1}{\sqrt{2}}",
            r"\frac{1}{\sqrt{2}}",
            "1",
            "1",
            r"\sqrt{2}",
            r"\sqrt{2}"
        ),
        60: (
            r"\frac{\sqrt{3}}{2}",
            r"\frac{1}{2}",
            r"\sqrt{3}",
            r"\frac{1}{\sqrt{3}}",
            "2",
            r"\frac{2}{\sqrt{3}}"
        ),
        90: (
            "1", "0", r"\infty", "0", r"\infty", "1"
        ),
    }

    return table.get(deg, None)

# --- Update function ---

def update(val):
    t = slider.val

    x = R * np.cos(t)
    y = R * np.sin(t)

    # Points
    A.set_data([x], [y])
    B.set_data([x], [0])

    # Lines (color-coded)
    line_OA.set_data([0, x], [0, y])
    line_OB.set_data([0, x], [0, 0])
    line_AB.set_data([x, x], [0, y])

    line_AB.set_color("red")     # sin
    line_OB.set_color("green")   # cos
    line_OA.set_color("blue")    # hypotenuse

    # Labels (offset)
    label_A.set_position((x + 0.1, y + 0.2))
    label_B.set_position((x + 0.1, -0.18))
    label_O.set_position((-0.25, 0))

    # Side lengths
    AB = abs(y)
    OB = abs(x)
    AO = R

    label_AB.set_position((x + 0.1, y / 2))
    label_AB.set_text(f"{AB:.2f}")

    label_OB.set_position((x / 2, -0.35))
    label_OB.set_text(f"{OB:.2f}")

    label_AO.set_position((x / 2 - 0.5, y / 2 + 0.25))
    label_AO.set_text(f"{AO:.2f}")

    # Hide near edges
    label_OB.set_visible(abs(x) >= 0.0001)
    label_AB.set_visible(abs(y) >= 0.0001)

    # Angle arc
    # angle_arc.theta2 = np.degrees(t)

    # Trig values
    sin = np.sin(t)
    cos = np.cos(t)

    tan = sin / cos if abs(cos) > 1e-10 else np.inf
    cot = cos / sin if abs(sin) > 1e-10 else np.inf
    sec = 1 / cos if abs(cos) > 1e-10 else np.inf
    csc = 1 / sin if abs(sin) > 1e-10 else np.inf

    # Angle text
    text_angle.set_text(
        f"∠AOB = θ = {np.degrees(t):.1f}°\n= {t:.2f} rad"
    )

    # Panel values
    exact = exact_trig_latex(t)

    if exact:
        sin_v, cos_v, tan_v, cot_v, sec_v, csc_v = exact
    else:
        sin_v = f"{np.sin(t):.2f}"
        cos_v = f"{np.cos(t):.2f}"
        tan_v = f"{np.tan(t):.2f}" if abs(np.cos(t)) > 1e-10 else r"\infty"
        cot_v = f"{1 / np.tan(t):.2f}" if abs(np.sin(t)) > 1e-10 else r"\infty"
        sec_v = f"{1 / np.cos(t):.2f}" if abs(np.cos(t)) > 1e-10 else r"\infty"
        csc_v = f"{1 / np.sin(t):.2f}" if abs(np.sin(t)) > 1e-10 else r"\infty"

    text_values.set_text(
        rf"$\sin \theta = \frac{{AB}}{{AO}} = {sin_v}$" "\n"
        rf"$\cos \theta = \frac{{OB}}{{AO}} = {cos_v}$" "\n"
        rf"$\tan \theta = \frac{{AB}}{{OB}} = {tan_v}$" "\n"
        rf"$\cot \theta = \frac{{OB}}{{AB}} = {cot_v}$" "\n"
        rf"$\sec \theta = \frac{{AO}}{{OB}} = {sec_v}$" "\n"
        rf"$\csc \theta = \frac{{AO}}{{AB}} = {csc_v}$"
    )

    fig.canvas.draw_idle()

# --- Connect ---
slider.on_changed(update)
update(0.1)

plt.show()