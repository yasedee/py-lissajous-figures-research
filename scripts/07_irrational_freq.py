# -*- coding: utf-8 -*-
"""Рисунок 7: Нерациональное отношение частот (a = 1, b = √2) — кривая не замыкается."""
import numpy as np
import matplotlib.pyplot as plt

ranges = [
    (4 * np.pi, "t ∈ [0, 4π]"),
    (12 * np.pi, "t ∈ [0, 12π]"),
    (30 * np.pi, "t ∈ [0, 30π]"),
]

fig, axes = plt.subplots(1, 3, figsize=(11.2, 4.0))
fig.suptitle("Особый случай: нерациональное отношение частот a = 1, b = √2 (δ = π/2)",
             fontsize=13, fontweight="bold")

for ax, (t_max, label) in zip(axes, ranges):
    t = np.linspace(0, t_max, 4500)
    x = np.sin(1 * t + np.pi / 2)
    y = np.sin(np.sqrt(2) * t)

    ax.plot(x, y, color="#7C3AED", linewidth=0.9, alpha=0.85)
    ax.set_xlim(-1.15, 1.15)
    ax.set_ylim(-1.15, 1.15)
    ax.set_aspect("equal", adjustable="box")
    ax.axhline(0, color="#94A3B8", linewidth=0.8)
    ax.axvline(0, color="#94A3B8", linewidth=0.8)
    ax.set_title(label, fontsize=11, fontweight="bold")
    ax.set_xticks([-1, 0, 1])
    ax.set_yticks([-1, 0, 1])

fig.subplots_adjust(left=0.05, right=0.98, top=0.81, bottom=0.11, wspace=0.2)
plt.show()
