import numpy as np
import matplotlib.pyplot as plt


def calculate_line_segments(x1, y1, x2, y2, dash_length=0.4, gap=0.2):
    """Return x and y lists (with None separators) for a dashed line."""
    dx, dy = x2 - x1, y2 - y1
    length = np.hypot(dx, dy)
    if length == 0:
        return [], []

    ux, uy = dx / length, dy / length   # unit direction vector
    step = dash_length + gap

    segmentsx, segmentsy = [], []
    pos = 0.0
    while pos < length:
        end = min(pos + dash_length, length)
        segmentsx.extend([x1 + ux * pos, x1 + ux * end, None])
        segmentsy.extend([y1 + uy * pos, y1 + uy * end, None])
        pos += step

    return segmentsx, segmentsy


x = [1, 8]
y = [0, 0]

plt.scatter(x, y, color="red", zorder=3)

sx, sy = calculate_line_segments(x[0], y[0], x[1], y[1], dash_length=0.4, gap=0.2)

plt.plot(
    sx, sy,
    color="blue",
    linewidth=2,
    solid_capstyle="butt",   # stops the caps from filling the gaps
)

plt.ylim(-1, 1)
plt.show()