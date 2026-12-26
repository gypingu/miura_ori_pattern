
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Button
from matplotlib.lines import Line2D



length = float(input("Enter paper length (mm): "))
width = float(input("Enter paper width (mm): "))
angle = float(input("Enter fold angle (degrees, 20-85): "))

if length <= 0 or width <= 0:
    raise ValueError("Length and width must be positive")

if not 20 <= angle <= 85:
    raise ValueError("Fold angle has to be between 20 and 85 degrees")

rows = 6
cols = 8

dx = length / (cols + 0.5)
dy = width / rows

x = np.zeros((rows + 1, cols + 1))
y = np.zeros((rows + 1, cols + 1))

for i in range(rows + 1):
    for j in range(cols + 1):
        x[i, j] = j * dx + (i % 2) * dx / 2
        y[i, j] = i * dy


fig, ax = plt.subplots(figsize=(10, 6))
plt.subplots_adjust(bottom=0.22)


def draw_2d():

    ax.clear()

    #horizontal lines
    for i in range(rows + 1):
        for j in range(cols):
            ax.plot(
                [x[i, j], x[i, j + 1]],
                [y[i, j], y[i, j + 1]],
                color="pink",
                linewidth=1.5
            )

    #diagonal lines
    for i in range(rows):
        for j in range(cols + 1):
            ax.plot(
                [x[i, j], x[i + 1, j]],
                [y[i, j], y[i + 1, j]],
                color="blue",
                linewidth=1.5
            )

    #paper boundary
    ax.plot(
        [0, length, length, 0, 0],
        [0, 0, width, width, 0],
        color="black",
        linewidth=2
    )

    ax.set_xlim(-dx / 2, length + dx / 2)
    ax.set_ylim(0, width)
    ax.set_aspect("equal")

    ax.set_title("Miura-Ori Crease Pattern", fontsize=15)

   
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)

    
    legend = [
        Line2D([0], [0], color="pink",
               label="Horizontal Creases"),
        Line2D([0], [0], color="blue",
               label="Diagonal Creases"),
        Line2D([0], [0], color="black",
               linewidth=2, label="Paper Boundary")
    ]

    ax.legend(handles=legend, loc="upper right")


draw_2d()

#the 3d model

def create_3d(event):

    fig3 = plt.figure(figsize=(10, 7))
    ax3 = fig3.add_subplot(111, projection="3d")

    #height based off the angle you set
    fold_height = min(dx, dy) * np.sin(
        np.radians(angle)
    ) / 3

    z = np.zeros((rows + 1, cols + 1))

    #alternating mountain and valley folds
    for i in range(rows + 1):
        for j in range(cols + 1):
            z[i, j] = (
                (-1) ** (i + j)
            ) * fold_height

    #folded panels
    for i in range(rows):
        for j in range(cols):

            vertices_x = [
                x[i, j],
                x[i, j + 1],
                x[i + 1, j + 1],
                x[i + 1, j]
            ]

            vertices_y = [
                y[i, j],
                y[i, j + 1],
                y[i + 1, j + 1],
                y[i + 1, j]
            ]

            vertices_z = [
                z[i, j],
                z[i, j + 1],
                z[i + 1, j + 1],
                z[i + 1, j]
            ]

            ax3.plot(
                vertices_x,
                vertices_y,
                vertices_z,
                color="black",
                linewidth=0.8
            )

            ax3.plot_trisurf(
                vertices_x,
                vertices_y,
                vertices_z,
                color="lightpink",
                alpha=0.75,
                edgecolor="yellow",
                linewidth=0.6
            )

    ax3.set_title(
        f"3D Miura-Ori model where your fold angle is set to: {angle}°",
        fontsize=14
    )

    ax3.set_xlabel("Length (mm)")
    ax3.set_ylabel("Width (mm)")
    ax3.set_zlabel("Fold Height (mm)")

    ax3.view_init(elev=30, azim=-55)

    ax3.set_box_aspect((length, width, fold_height * 3))

    plt.tight_layout()
    plt.show()


button_ax = plt.axes([0.38, 0.06, 0.24, 0.08])

model_button = Button(
    button_ax,
    "3D Model",
    color="lightpink",
    hovercolor="darkpink"
)

model_button.on_clicked(create_3d)
plt.show()