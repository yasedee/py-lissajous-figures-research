# -*- coding: utf-8 -*-
"""Рисунок 5: Влияние количества точек N (шага параметра t) на плавность кривой."""
import numpy as np
import matplotlib.pyplot as plt

points_list = [15, 30, 60, 400]
colors = ["#F43F5E", "#D97706", "#0D9488", "#0284C7"]

fig, axes = plt.subplots(1, 4, figsize=(12.0, 3.6))
fig.suptitle("Влияние количества точек N на плавность кривой (a = 3, b = 2, δ = π/2)",
             fontsize=13, fontweight="bold")

for ax, n, color in zip(axes, points_list, colors):
    t = np.linspace(0, 2 * np.pi, n)
    x = np.sin(3 * t + np.pi / 2)
    y = np.sin(2 * t)

    ax.plot(x, y, color=color, linewidth=2.0,
            marker="o" if n <= 30 else None, markersize=3.5)
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.2)
    ax.set_aspect("equal", adjustable="box")
    ax.axhline(0, color="#94A3B8", linewidth=0.8)
    ax.axvline(0, color="#94A3B8", linewidth=0.8)
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.set_title(f"N = {n} точек", fontsize=11, fontweight="bold")
    ax.set_xticks([-1, 0, 1])
    ax.set_yticks([-1, 0, 1])

fig.subplots_adjust(left=0.05, right=0.98, top=0.80, bottom=0.12, wspace=0.22)
plt.show()
