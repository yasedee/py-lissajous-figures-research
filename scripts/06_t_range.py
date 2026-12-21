# -*- coding: utf-8 -*-
"""Рисунок 6: Влияние диапазона параметра t на прорисовку фигуры Лиссажу."""
import numpy as np
import matplotlib.pyplot as plt

ranges = [
    (np.pi / 2, "t ∈ [0, π/2]\n(25% фигуры)"),
    (np.pi, "t ∈ [0, π]\n(50% фигуры)"),
    (3 * np.pi / 2, "t ∈ [0, 3π/2]\n(75% фигуры)"),
    (2 * np.pi, "t ∈ [0, 2π]\n(замкнута!)"),
]
colors = ["#D97706", "#0D9488", "#7C3AED", "#0284C7"]

# Полный контур для фона
t_full = np.linspace(0, 2 * np.pi, 800)
fx = np.sin(3 * t_full + np.pi / 2)
fy = np.sin(2 * t_full)

fig, axes = plt.subplots(1, 4, figsize=(12.0, 3.8))
fig.suptitle("Влияние диапазона параметра t на прорисовку кривой (a = 3, b = 2, δ = π/2)",
             fontsize=13, fontweight="bold")

for ax, (t_max, title), color in zip(axes, ranges, colors):
    t = np.linspace(0, t_max, 800)
    x = np.sin(3 * t + np.pi / 2)
    y = np.sin(2 * t)

    ax.plot(fx, fy, color="#CBD5E1", linewidth=1.2, linestyle=":")
    ax.plot(x, y, color=color, linewidth=2.4)
    ax.scatter([x[-1]], [y[-1]], color="#F43F5E", s=48, zorder=5)

    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.2)
    ax.set_aspect("equal", adjustable="box")
    ax.axhline(0, color="#94A3B8", linewidth=0.8)
    ax.axvline(0, color="#94A3B8", linewidth=0.8)
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.set_title(title, fontsize=10, fontweight="bold")
    ax.set_xticks([-1, 0, 1])
    ax.set_yticks([-1, 0, 1])

fig.subplots_adjust(left=0.05, right=0.98, top=0.78, bottom=0.12, wspace=0.22)
plt.show()
