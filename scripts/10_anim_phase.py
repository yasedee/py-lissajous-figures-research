# -*- coding: utf-8 -*-
"""Анимация 1: Плавное изменение сдвига фаз δ (эффект 3D-вращения)."""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.collections import LineCollection

DARK_BG = "#0B1120"
a, b = 3, 2

fig, ax = plt.subplots(figsize=(5.6, 5.6), facecolor=DARK_BG)
deltas = np.linspace(0, 2 * np.pi, 100, endpoint=False)
t = np.linspace(0, 2 * np.pi, 700)

def animate(delta):
    ax.clear()
    ax.set_facecolor(DARK_BG)
    x = np.sin(a * t + delta)
    y = np.sin(b * t)

    ax.plot(x, y, color="#38BDF8", linewidth=5.5, alpha=0.18)
    points = np.array([x, y]).T.reshape(-1, 1, 2)
    segments = np.concatenate([points[:-1], points[1:]], axis=1)
    lc = LineCollection(segments, cmap="cool", norm=plt.Normalize(0, len(x)))
    lc.set_array(np.arange(len(x)))
    lc.set_linewidth(2.5)
    ax.add_collection(lc)

    ax.set_xlim(-1.22, 1.22)
    ax.set_ylim(-1.22, 1.22)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"Сдвиг фаз: δ = {delta:.2f} рад ({np.degrees(delta):.0f}°)\n(a = {a}, b = {b})",
                 color="#F1F5F9", fontsize=12, fontweight="bold", pad=10)

ani = animation.FuncAnimation(fig, animate, frames=deltas, interval=50)
# Если нужно сохранить в GIF, раскомментируйте строку ниже:
# ani.save("anim_01_phase.gif", writer="pillow", fps=18)
plt.show()
