# -*- coding: utf-8 -*-
"""Анимация 2: Пошаговая прорисовка фигуры Лиссажу с движущейся точкой и проекциями."""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

a, b = 3, 2
delta = np.pi / 2

t_full = np.linspace(0, 2 * np.pi, 600)
x_full = np.sin(a * t_full + delta)
y_full = np.sin(b * t_full)
frames = np.linspace(4, len(t_full), 80, dtype=int)

fig, ax = plt.subplots(figsize=(5.8, 5.8))

def animate(k):
    ax.clear()
    ax.set_xlim(-1.28, 1.28)
    ax.set_ylim(-1.28, 1.28)
    ax.set_aspect("equal", adjustable="box")
    ax.axhline(0, color="#94A3B8", linewidth=0.8)
    ax.axvline(0, color="#94A3B8", linewidth=0.8)
    ax.grid(True, linestyle="--", alpha=0.6)

    # Бледный контур всей кривой
    ax.plot(x_full, y_full, color="#CBD5E1", linewidth=1.3, linestyle=":")
    # Уже нарисованная часть
    ax.plot(x_full[:k], y_full[:k], color="#0284C7", linewidth=2.6)

    # Текущая точка и её проекции на оси X и Y
    cx, cy = x_full[k - 1], y_full[k - 1]
    ax.plot([cx, cx], [0, cy], color="#F43F5E", linestyle="--", linewidth=1.2)
    ax.plot([0, cx], [cy, cy], color="#0D9488", linestyle="--", linewidth=1.2)
    ax.scatter([cx], [0], color="#F43F5E", s=55, zorder=5)
    ax.scatter([0], [cy], color="#0D9488", s=55, zorder=5)
    ax.scatter([cx], [cy], color="#0F172A", s=65, zorder=6)

    ax.set_title(f"Построение фигуры во времени: t = {t_full[k - 1]:.2f} рад\n(a = {a}, b = {b}, δ = π/2)",
                 fontsize=11.5, fontweight="bold", pad=10)

ani = animation.FuncAnimation(fig, animate, frames=frames, interval=50)
# ani.save("anim_02_draw.gif", writer="pillow", fps=18)
plt.show()
