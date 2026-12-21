# -*- coding: utf-8 -*-
"""Рисунок 9: Неоновая фигура Лиссажу 5 : 4 (обложка проекта) со свечением."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

DARK_BG = "#0B1120"

# Можно менять частоты a, b и сдвиг фаз delta
a, b = 5, 4
delta = np.pi / 2

t = np.linspace(0, 2 * np.pi, 2500)
x = np.sin(a * t + delta)
y = np.sin(b * t)

fig, ax = plt.subplots(figsize=(6.5, 6.5), facecolor=DARK_BG)
ax.set_facecolor(DARK_BG)

# Эффект свечения: несколько полупрозрачных слоёв разной толщины
for lw, alpha in [(12, 0.08), (7, 0.16), (3.5, 0.35)]:
    ax.plot(x, y, color="#38BDF8", linewidth=lw, alpha=alpha)

# Основная градиентная линия
points = np.array([x, y]).T.reshape(-1, 1, 2)
segments = np.concatenate([points[:-1], points[1:]], axis=1)
lc = LineCollection(segments, cmap="cool", norm=plt.Normalize(0, len(x)))
lc.set_array(np.arange(len(x)))
lc.set_linewidth(2.4)
ax.add_collection(lc)

# Пунктирная рамка амплитуд
rect = plt.Rectangle((-1, -1), 2, 2, fill=False, edgecolor="#334155",
                     linestyle="--", linewidth=1)
ax.add_patch(rect)

ax.set_xlim(-1.18, 1.18)
ax.set_ylim(-1.18, 1.18)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title(f"Фигура Лиссажу {a} : {b} (δ = π/2)", color="#F8FAFC",
             fontsize=13, fontweight="bold", pad=12)

plt.tight_layout()
plt.show()
