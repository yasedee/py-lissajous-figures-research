# -*- coding: utf-8 -*-
"""Рисунок 4: Влияние сдвига фаз δ на форму кривой (для 1:1 и 3:2)."""
import numpy as np
import matplotlib.pyplot as plt

deltas = [
    (0, "δ = 0"),
    (np.pi / 6, "δ = π/6"),
    (np.pi / 4, "δ = π/4"),
    (np.pi / 3, "δ = π/3"),
    (np.pi / 2, "δ = π/2"),
    (3 * np.pi / 4, "δ = 3π/4"),
]
row_params = [
    (1, 1, "#0284C7", "a = 1, b = 1"),
    (3, 2, "#F43F5E", "a = 3, b = 2"),
]

t = np.linspace(0, 2 * np.pi, 900)
fig, axes = plt.subplots(2, len(deltas), figsize=(12.6, 5.0))
fig.suptitle("Влияние сдвига фаз δ на форму фигуры Лиссажу (A = B = 1)",
             fontsize=14, fontweight="bold", y=0.97)

for row, (a, b, color, row_label) in enumerate(row_params):
    for col, (delta, label) in enumerate(deltas):
        ax = axes[row, col]
        x = np.sin(a * t + delta)
        y = np.sin(b * t)

        ax.plot(x, y, color=color, linewidth=2.1)
        ax.set_xlim(-1.18, 1.18)
        ax.set_ylim(-1.18, 1.18)
        ax.set_aspect("equal")
        ax.axhline(0, color="#94A3B8", linewidth=0.7)
        ax.axvline(0, color="#94A3B8", linewidth=0.7)
        ax.set_xticks([])
        ax.set_yticks([])

        if row == 0:
            ax.set_title(label, fontsize=11, fontweight="bold", pad=6)
        if col == 0:
            ax.set_ylabel(row_label, fontsize=11, fontweight="bold", labelpad=8)

fig.subplots_adjust(left=0.07, right=0.98, top=0.84, bottom=0.05, wspace=0.14, hspace=0.18)
plt.show()
