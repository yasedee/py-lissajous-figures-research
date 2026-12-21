# -*- coding: utf-8 -*-
"""Анимация 5: Плавное изменение частоты b от 1 до 5 (при a = 2, δ = π/2)."""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.collections import LineCollection

DARK_BG = "#0B1120"
a = 2
delta = np.pi / 2

t = np.linspace(0, 4 * np.pi, 1200)
b_values = np.concatenate([np.linspace(1, 5, 60), np.linspace(5, 1, 40)])

fig, ax = plt.subplots(figsize=(5.6, 5.6), facecolor=DARK_BG)

def animate(b):
    ax.clear()
    ax.set_facecolor(DARK_BG)
    x = np.sin(a * t + delta)
    y = np.sin(b * t)

    ax.plot(x, y, color="#F43F5E", linewidth=4.8, alpha=0.16)
    points = np.array([x, y]).T.reshape(-1, 1, 2)
    segments = np.concatenate([points[:-1], points[1:]], axis=1)
    lc = LineCollection(segments, cmap="spring", norm=plt.Normalize(0, len(x)))
    lc.set_array(np.arange(len(x)))
    lc.set_linewidth(2.2)
    ax.add_collection(lc)

    ax.set_xlim(-1.22, 1.22)
    ax.set_ylim(-1.22, 1.22)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"Плавное изменение частоты: b = {b:.2f}\n(a = {a}, δ = π/2)",
                 color="#F1F5F9", fontsize=12, fontweight="bold", pad=10)

ani = animation.FuncAnimation(fig, animate, frames=b_values, interval=55)
# ani.save("anim_05_freq_b.gif", writer="pillow", fps=16)
plt.show()
