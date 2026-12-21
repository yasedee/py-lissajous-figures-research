# -*- coding: utf-8 -*-
"""Рисунок 2: Влияние амплитуд A и B на размер фигуры Лиссажу."""
import numpy as np
import matplotlib.pyplot as plt

# Разные пары амплитуд (A, B)
cases = [
    (1, 1, "A = 1, B = 1\n(квадрат 2×2)"),
    (2, 1, "A = 2, B = 1\n(растяжение по X)"),
    (1, 2, "A = 1, B = 2\n(растяжение по Y)"),
    (2.5, 1.5, "A = 2.5, B = 1.5\n(прямоугольник 5×3)"),
]
colors = ["#0284C7", "#F43F5E", "#7C3AED", "#0D9488"]

t = np.linspace(0, 2 * np.pi, 800)

fig, axes = plt.subplots(1, 4, figsize=(12.2, 3.8))
fig.suptitle("Влияние амплитуд A и B на размер фигуры (a = 3, b = 2, δ = π/2)",
             fontsize=13, fontweight="bold")

for ax, (A, B, title), color in zip(axes, cases, colors):
    x = A * np.sin(3 * t + np.pi / 2)
    y = B * np.sin(2 * t)

    # Пунктирный ограничивающий прямоугольник [-A, A] x [-B, B]
    rect = plt.Rectangle((-A, -B), 2 * A, 2 * B, fill=False,
                         edgecolor="#64748B", linestyle="--", linewidth=1.1)
    ax.add_patch(rect)
    ax.plot(x, y, color=color, linewidth=2.3)

    ax.set_xlim(-3.0, 3.0)
    ax.set_ylim(-2.4, 2.4)
    ax.set_aspect("equal", adjustable="box")
    ax.axhline(0, color="#94A3B8", linewidth=0.8)
    ax.axvline(0, color="#94A3B8", linewidth=0.8)
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.set_title(title, fontsize=10, fontweight="bold")
    ax.set_xlabel("x")
    if ax is axes[0]:
        ax.set_ylabel("y")

fig.subplots_adjust(left=0.05, right=0.98, top=0.79, bottom=0.14, wspace=0.22)
plt.show()
