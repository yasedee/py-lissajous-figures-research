# -*- coding: utf-8 -*-
"""Рисунок 8: Галерея сложных фигур Лиссажу с цветовым градиентом на тёмном фоне."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

DARK_BG = "#0B1120"
art_cases = [
    (5, 4, np.pi / 2, "cool", "5 : 4  (δ = π/2)"),
    (7, 5, np.pi / 2, "spring", "7 : 5  (δ = π/2)"),
    (8, 5, np.pi / 3, "plasma", "8 : 5  (δ = π/3)"),
    (9, 7, np.pi / 2, "viridis", "9 : 7  (δ = π/2)"),
]

t = np.linspace(0, 2 * np.pi, 2600)

fig, axes = plt.subplots(1, 4, figsize=(12.2, 3.8), facecolor=DARK_BG)
fig.suptitle("Галерея сложных фигур Лиссажу", fontsize=14,
             fontweight="bold", color="#F8FAFC")

for ax, (a, b, delta, cmap, title) in zip(axes, art_cases):
    ax.set_facecolor(DARK_BG)
    x = np.sin(a * t + delta)
    y = np.sin(b * t)

    points = np.array([x, y]).T.reshape(-1, 1, 2)
    segments = np.concatenate([points[:-1], points[1:]], axis=1)
    lc = LineCollection(segments, cmap=cmap, norm=plt.Normalize(0, len(x)))
    lc.set_array(np.arange(len(x)))
    lc.set_linewidth(1.8)
    ax.add_collection(lc)

    ax.set_xlim(-1.18, 1.18)
    ax.set_ylim(-1.18, 1.18)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=10.5, color="#E2E8F0", fontweight="bold")

fig.subplots_adjust(left=0.02, right=0.98, top=0.80, bottom=0.06, wspace=0.08)
plt.show()
