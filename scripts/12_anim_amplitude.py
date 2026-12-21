# -*- coding: utf-8 -*-
"""Анимация 3: Плавное изменение амплитуды A (растяжение и сжатие по X)."""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

B = 1.2
a, b = 3, 2
delta = np.pi / 2

t = np.linspace(0, 2 * np.pi, 600)
A_values = np.concatenate([np.linspace(0.4, 2.4, 40), np.linspace(2.4, 0.4, 40)])

fig, ax = plt.subplots(figsize=(6.0, 5.0))

def animate(A):
    ax.clear()
    ax.set_xlim(-2.8, 2.8)
    ax.set_ylim(-1.7, 1.7)
    ax.set_aspect("equal", adjustable="box")
    ax.axhline(0, color="#94A3B8", linewidth=0.8)
    ax.axvline(0, color="#94A3B8", linewidth=0.8)
    ax.grid(True, linestyle="--", alpha=0.6)

    # Пунктирный ограничивающий прямоугольник
    rect = plt.Rectangle((-A, -B), 2 * A, 2 * B, fill=False,
                         edgecolor="#64748B", linestyle="--", linewidth=1.1)
    ax.add_patch(rect)

    x = A * np.sin(a * t + delta)
    y = B * np.sin(b * t)
    ax.plot(x, y, color="#0D9488", linewidth=2.5)
    ax.set_title(f"Изменение амплитуды A = {A:.2f} (B = {B:.1f})",
                 fontsize=12, fontweight="bold", pad=10)

ani = animation.FuncAnimation(fig, animate, frames=A_values, interval=50)
# ani.save("anim_03_amplitude.gif", writer="pillow", fps=18)
plt.show()
