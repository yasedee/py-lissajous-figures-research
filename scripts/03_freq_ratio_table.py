# -*- coding: utf-8 -*-
"""Рисунок 3: Таблица фигур Лиссажу для соотношений частот a : b от 1 до 5."""
import numpy as np
import matplotlib.pyplot as plt

vals = [1, 2, 3, 4, 5]
palette = ["#0284C7", "#0D9488", "#7C3AED", "#F43F5E", "#D97706"]
t = np.linspace(0, 2 * np.pi, 1200)

fig, axes = plt.subplots(len(vals), len(vals), figsize=(9.5, 9.5))
fig.suptitle("Влияние отношения частот a : b (A = B = 1, δ = π/2)",
             fontsize=14, fontweight="bold", y=0.97)

for i, b in enumerate(vals):
    for j, a in enumerate(vals):
        ax = axes[i, j]
        x = np.sin(a * t + np.pi / 2)
        y = np.sin(b * t)

        ax.plot(x, y, color=palette[(i + j) % len(palette)], linewidth=1.9)
        ax.set_xlim(-1.18, 1.18)
        ax.set_ylim(-1.18, 1.18)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        ax.text(0.0, -1.08, f"{a}:{b}", ha="center", va="bottom",
                fontsize=8.5, color="#475569",
                bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.85))

        if i == 0:
            ax.set_title(f"a = {a}", fontsize=11, fontweight="bold", pad=6)
        if j == 0:
            ax.set_ylabel(f"b = {b}", fontsize=11, fontweight="bold", labelpad=6)

fig.subplots_adjust(left=0.07, right=0.97, top=0.90, bottom=0.04, wspace=0.12, hspace=0.12)
plt.show()
