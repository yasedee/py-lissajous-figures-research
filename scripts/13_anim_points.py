# -*- coding: utf-8 -*-
"""Анимация 4: Увеличение количества точек N от ломаной к гладкой кривой."""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

a, b = 3, 2
delta = np.pi / 2
counts = np.concatenate([np.arange(6, 50, 2), np.arange(50, 201, 6)])

fig, ax = plt.subplots(figsize=(5.6, 5.6))

def animate(n):
    ax.clear()
    ax.set_xlim(-1.22, 1.22)
    ax.set_ylim(-1.22, 1.22)
    ax.set_aspect("equal", adjustable="box")
    ax.axhline(0, color="#94A3B8", linewidth=0.8)
    ax.axvline(0, color="#94A3B8", linewidth=0.8)
    ax.grid(True, linestyle="--", alpha=0.6)

    t = np.linspace(0, 2 * np.pi, int(n))
    x = np.sin(a * t + delta)
    y = np.sin(b * t)
    ax.plot(x, y, color="#7C3AED", linewidth=2.2,
            marker="o" if n <= 45 else None, markersize=3.8)
    ax.set_title(f"Количество точек: N = {int(n)}\n(a = {a}, b = {b}, δ = π/2)",
                 fontsize=12, fontweight="bold", pad=10)

ani = animation.FuncAnimation(fig, animate, frames=counts, interval=80)
# ani.save("anim_04_points.gif", writer="pillow", fps=14)
plt.show()
