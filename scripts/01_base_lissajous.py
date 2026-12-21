# -*- coding: utf-8 -*-
"""Рисунок 1: Базовая фигура Лиссажу и две образующие синусоиды x(t), y(t)."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.gridspec import GridSpec

# Параметры
A, B = 1.0, 1.0
a, b = 3, 2
delta = np.pi / 2

t = np.linspace(0, 2 * np.pi, 1200)
x = A * np.sin(a * t + delta)
y = B * np.sin(b * t)

# Создаём окно с тремя графиками
fig = plt.figure(figsize=(10.5, 5.2))
gs = GridSpec(2, 2, width_ratios=[1.15, 1.0], wspace=0.28, hspace=0.45)

# Левый график — сама фигура с градиентом
ax_main = fig.add_subplot(gs[:, 0])
points = np.array([x, y]).T.reshape(-1, 1, 2)
segments = np.concatenate([points[:-1], points[1:]], axis=1)
lc = LineCollection(segments, cmap="winter", norm=plt.Normalize(0, len(x)))
lc.set_array(np.arange(len(x)))
lc.set_linewidth(2.6)
ax_main.add_collection(lc)

ax_main.set_xlim(-1.2, 1.2)
ax_main.set_ylim(-1.2, 1.2)
ax_main.set_aspect("equal", adjustable="box")
ax_main.axhline(0, color="#94A3B8", linewidth=0.8)
ax_main.axvline(0, color="#94A3B8", linewidth=0.8)
ax_main.grid(True, linestyle="--", alpha=0.6)
ax_main.set_title("Фигура Лиссажу (A=1, B=1, a=3, b=2, δ=π/2)", fontweight="bold")
ax_main.set_xlabel("x(t)")
ax_main.set_ylabel("y(t)")

# Подсветка одной точки соответствия
idx = 180
ax_main.scatter([x[idx]], [y[idx]], color="#F43F5E", s=75, zorder=5,
                label=f"t = {t[idx]:.2f} рад")
ax_main.legend(loc="upper right")

# Правый верхний — колебание x(t)
ax_x = fig.add_subplot(gs[0, 1])
ax_x.plot(t, x, color="#0284C7", linewidth=2.2)
ax_x.scatter([t[idx]], [x[idx]], color="#F43F5E", s=55, zorder=5)
ax_x.axhline(0, color="#94A3B8", linewidth=0.8)
ax_x.set_title("Колебание по X: x(t) = sin(3t + π/2)", fontweight="bold")
ax_x.set_xlim(0, 2 * np.pi)
ax_x.set_ylim(-1.25, 1.25)
ax_x.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
ax_x.set_xticklabels(["0", "π/2", "π", "3π/2", "2π"])
ax_x.grid(True, linestyle="--", alpha=0.6)

# Правый нижний — колебание y(t)
ax_y = fig.add_subplot(gs[1, 1])
ax_y.plot(t, y, color="#0D9488", linewidth=2.2)
ax_y.scatter([t[idx]], [y[idx]], color="#F43F5E", s=55, zorder=5)
ax_y.axhline(0, color="#94A3B8", linewidth=0.8)
ax_y.set_title("Колебание по Y: y(t) = sin(2t)", fontweight="bold")
ax_y.set_xlabel("Параметр t (радианы)")
ax_y.set_xlim(0, 2 * np.pi)
ax_y.set_ylim(-1.25, 1.25)
ax_y.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
ax_y.set_xticklabels(["0", "π/2", "π", "3π/2", "2π"])
ax_y.grid(True, linestyle="--", alpha=0.6)

fig.subplots_adjust(left=0.07, right=0.97, top=0.89, bottom=0.12)
plt.show()
