# -*- coding: utf-8 -*-
"""
Исследование фигур Лиссажу с помощью математики и Python.

Уравнения фигуры Лиссажу в параметрической форме:
    x(t) = A * sin(a * t + delta)
    y(t) = B * sin(b * t)

где:
    A, B  — амплитуды колебаний по осям X и Y (размеры прямоугольника)
    a, b  — частоты колебаний по осям X и Y (форма кривой)
    delta — сдвиг фаз между колебаниями (поворот / «объёмный» эффект)
    t     — параметр (время или угол)

Скрипт создаёт все статические графики (.png) и анимации (.gif)
в папке media/ рядом с этим файлом.
"""

import os
import numpy as np
import matplotlib
matplotlib.use("Agg")  # Режим сохранения в файлы без открытия окон
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.collections import LineCollection
from matplotlib.gridspec import GridSpec

# --- Настройки оформления ---
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "media")
os.makedirs(OUT_DIR, exist_ok=True)

# Цветовая палитра проекта (тёмно-синий + бирюзовый + коралловый)
BG_LIGHT = "#F8FAFC"
DARK_TEXT = "#0F172A"
MUTED_TEXT = "#475569"
GRID_COLOR = "#CBD5E1"
PRIMARY = "#0284C7"      # Насыщенный синий / циан
SECONDARY = "#F43F5E"    # Кораллово-розовый
ACCENT = "#7C3AED"       # Фиолетовый
TEAL = "#0D9488"         # Бирюзовый
AMBER = "#D97706"        # Янтарный
DARK_BG = "#0B1120"      # Тёмный фон для галереи и обложки

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#94A3B8",
    "axes.linewidth": 0.9,
    "axes.facecolor": "#FFFFFF",
    "figure.facecolor": BG_LIGHT,
    "text.color": DARK_TEXT,
    "axes.labelcolor": DARK_TEXT,
    "xtick.color": MUTED_TEXT,
    "ytick.color": MUTED_TEXT,
})


def lissajous(A=1.0, B=1.0, a=3, b=2, delta=np.pi / 2, t_min=0, t_max=2 * np.pi, num_points=1000):
    """Вычисляет координаты x, y фигуры Лиссажу."""
    t = np.linspace(t_min, t_max, num_points)
    x = A * np.sin(a * t + delta)
    y = B * np.sin(b * t)
    return t, x, y


def style_axes(ax, xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), grid=True):
    """Аккуратная настройка осей для графиков фигур Лиссажу."""
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal", adjustable="box")
    ax.axhline(0, color="#94A3B8", linewidth=0.8, zorder=1)
    ax.axvline(0, color="#94A3B8", linewidth=0.8, zorder=1)
    if grid:
        ax.grid(True, linestyle="--", linewidth=0.5, color=GRID_COLOR, alpha=0.8)


def plot_gradient_line(ax, x, y, cmap="cool", lw=2.4):
    """Рисует линию с плавным цветовым градиентом вдоль кривой."""
    points = np.array([x, y]).T.reshape(-1, 1, 2)
    segments = np.concatenate([points[:-1], points[1:]], axis=1)
    norm = plt.Normalize(0, len(x))
    lc = LineCollection(segments, cmap=cmap, norm=norm)
    lc.set_array(np.arange(len(x)))
    lc.set_linewidth(lw)
    ax.add_collection(lc)
    return lc


def make_cover_image():
    """00. Эффектная обложка для титульного слайда (тёмный фон, градиент)."""
    fig, ax = plt.subplots(figsize=(6.5, 6.5), facecolor=DARK_BG)
    ax.set_facecolor(DARK_BG)

    _, x, y = lissajous(A=1.0, B=1.0, a=5, b=4, delta=np.pi / 2, num_points=2500)
    # Мягкое свечение (несколько слоёв разной толщины и прозрачности)
    for lw, alpha in [(12, 0.08), (7, 0.16), (3.5, 0.35)]:
        ax.plot(x, y, color="#38BDF8", linewidth=lw, alpha=alpha)
    plot_gradient_line(ax, x, y, cmap="cool", lw=2.4)

    # Тонкая рамка-подсказка амплитуд
    rect = plt.Rectangle((-1, -1), 2, 2, fill=False, edgecolor="#334155", linestyle="--", linewidth=1)
    ax.add_patch(rect)

    ax.set_xlim(-1.18, 1.18)
    ax.set_ylim(-1.18, 1.18)
    ax.set_aspect("equal")
    ax.axis("off")

    fig.tight_layout(pad=0.2)
    fig.savefig(os.path.join(OUT_DIR, "00_cover_lissajous.png"), dpi=200, facecolor=DARK_BG)
    plt.close(fig)


def make_base_curve_image():
    """01. Как из двух колебаний x(t) и y(t) рождается фигура Лиссажу."""
    t, x, y = lissajous(A=1.0, B=1.0, a=3, b=2, delta=np.pi / 2, num_points=1200)

    fig = plt.figure(figsize=(10.5, 5.2), facecolor=BG_LIGHT)
    gs = GridSpec(2, 2, width_ratios=[1.15, 1.0], height_ratios=[1, 1], wspace=0.28, hspace=0.45)

    # Левый большой график — сама фигура
    ax_main = fig.add_subplot(gs[:, 0])
    style_axes(ax_main, (-1.2, 1.2), (-1.2, 1.2))
    plot_gradient_line(ax_main, x, y, cmap="winter", lw=2.6)
    ax_main.set_title("Фигура Лиссажу (A=1, B=1, a=3, b=2, δ=π/2)", fontsize=12, fontweight="bold", pad=10)
    ax_main.set_xlabel("x(t)")
    ax_main.set_ylabel("y(t)")

    # Подсветка одной точки соответствия
    idx = 180
    ax_main.scatter([x[idx]], [y[idx]], color=SECONDARY, s=75, zorder=5, label=f"t = {t[idx]:.2f} рад")
    ax_main.legend(loc="upper right", fontsize=9, framealpha=0.92)

    # Правый верхний — x(t)
    ax_x = fig.add_subplot(gs[0, 1])
    ax_x.plot(t, x, color=PRIMARY, linewidth=2.2)
    ax_x.scatter([t[idx]], [x[idx]], color=SECONDARY, s=55, zorder=5)
    ax_x.axhline(0, color="#94A3B8", linewidth=0.8)
    ax_x.set_title("Колебание по X:  x(t) = sin(3t + π/2)", fontsize=10.5, fontweight="bold")
    ax_x.set_xlim(0, 2 * np.pi)
    ax_x.set_ylim(-1.25, 1.25)
    ax_x.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
    ax_x.set_xticklabels(["0", "π/2", "π", "3π/2", "2π"])
    ax_x.grid(True, linestyle="--", linewidth=0.5, color=GRID_COLOR)

    # Правый нижний — y(t)
    ax_y = fig.add_subplot(gs[1, 1])
    ax_y.plot(t, y, color=TEAL, linewidth=2.2)
    ax_y.scatter([t[idx]], [y[idx]], color=SECONDARY, s=55, zorder=5)
    ax_y.axhline(0, color="#94A3B8", linewidth=0.8)
    ax_y.set_title("Колебание по Y:  y(t) = sin(2t)", fontsize=10.5, fontweight="bold")
    ax_y.set_xlabel("Параметр t (радианы)")
    ax_y.set_xlim(0, 2 * np.pi)
    ax_y.set_ylim(-1.25, 1.25)
    ax_y.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
    ax_y.set_xticklabels(["0", "π/2", "π", "3π/2", "2π"])
    ax_y.grid(True, linestyle="--", linewidth=0.5, color=GRID_COLOR)

    fig.subplots_adjust(left=0.07, right=0.97, top=0.89, bottom=0.12)
    fig.savefig(os.path.join(OUT_DIR, "01_base_curve.png"), dpi=180, facecolor=BG_LIGHT)
    plt.close(fig)


def make_amplitudes_image():
    """02. Исследование влияния амплитуд A и B."""
    cases = [
        (1, 1, "A = 1, B = 1\n(квадрат 2×2)"),
        (2, 1, "A = 2, B = 1\n(растяжение по X)"),
        (1, 2, "A = 1, B = 2\n(растяжение по Y)"),
        (2.5, 1.5, "A = 2.5, B = 1.5\n(прямоугольник 5×3)"),
    ]
    colors = [PRIMARY, SECONDARY, ACCENT, TEAL]

    fig, axes = plt.subplots(1, 4, figsize=(12.2, 3.6), facecolor=BG_LIGHT)
    fig.suptitle("Влияние амплитуд A и B на размер фигуры (a = 3, b = 2, δ = π/2)",
                 fontsize=13, fontweight="bold", y=0.98)

    for ax, (A, B, title), color in zip(axes, cases, colors):
        _, x, y = lissajous(A=A, B=B, a=3, b=2, delta=np.pi / 2, num_points=800)
        style_axes(ax, (-3.0, 3.0), (-2.4, 2.4))
        # Прямоугольник [-A, A] x [-B, B]
        rect = plt.Rectangle((-A, -B), 2 * A, 2 * B, fill=False,
                             edgecolor="#64748B", linestyle="--", linewidth=1.1, zorder=2)
        ax.add_patch(rect)
        ax.plot(x, y, color=color, linewidth=2.3, zorder=3)
        ax.set_title(title, fontsize=10, fontweight="bold", pad=6)
        ax.set_xlabel("x")
        ax.set_ylabel("y" if ax is axes[0] else "")

    fig.subplots_adjust(left=0.05, right=0.98, top=0.79, bottom=0.14, wspace=0.22)
    fig.savefig(os.path.join(OUT_DIR, "02_amplitudes_A_B.png"), dpi=180, facecolor=BG_LIGHT)
    plt.close(fig)


def make_freq_ratio_table():
    """03. Таблица фигур Лиссажу для разных частот a и b (от 1 до 5)."""
    vals = [1, 2, 3, 4, 5]
    fig, axes = plt.subplots(len(vals), len(vals), figsize=(10.0, 10.0), facecolor=BG_LIGHT)
    fig.suptitle("Влияние отношения частот a : b  (A = B = 1, δ = π/2)",
                 fontsize=15, fontweight="bold", y=0.97)

    palette = [PRIMARY, TEAL, ACCENT, SECONDARY, AMBER]

    for i, b in enumerate(vals):
        for j, a in enumerate(vals):
            ax = axes[i, j]
            _, x, y = lissajous(A=1, B=1, a=a, b=b, delta=np.pi / 2, num_points=1200)
            ax.plot(x, y, color=palette[(i + j) % len(palette)], linewidth=1.9)
            ax.set_xlim(-1.18, 1.18)
            ax.set_ylim(-1.18, 1.18)
            ax.set_aspect("equal")
            ax.set_xticks([])
            ax.set_yticks([])
            for spine in ax.spines.values():
                spine.set_edgecolor("#CBD5E1")
                spine.set_linewidth(0.9)
            ax.text(0.0, -1.08, f"{a}:{b}", ha="center", va="bottom",
                    fontsize=8.2, color=MUTED_TEXT,
                    bbox=dict(boxstyle="round,pad=0.15", facecolor="#FFFFFF", edgecolor="none", alpha=0.8))

            if i == 0:
                ax.set_title(f"a = {a}", fontsize=11.5, fontweight="bold", pad=8)
            if j == 0:
                ax.set_ylabel(f"b = {b}", fontsize=11.5, fontweight="bold", labelpad=8)

    fig.subplots_adjust(left=0.07, right=0.97, top=0.90, bottom=0.04, wspace=0.12, hspace=0.12)
    fig.savefig(os.path.join(OUT_DIR, "03_freq_ratio_table.png"), dpi=170, facecolor=BG_LIGHT)
    plt.close(fig)


def make_phase_delta_image():
    """04. Влияние сдвига фаз δ на форму кривой (для 1:1 и 3:2)."""
    deltas = [
        (0, "δ = 0"),
        (np.pi / 6, "δ = π/6"),
        (np.pi / 4, "δ = π/4"),
        (np.pi / 3, "δ = π/3"),
        (np.pi / 2, "δ = π/2"),
        (3 * np.pi / 4, "δ = 3π/4"),
    ]

    fig, axes = plt.subplots(2, len(deltas), figsize=(12.6, 5.0), facecolor=BG_LIGHT)
    fig.suptitle("Влияние сдвига фаз δ на форму фигуры Лиссажу (A = B = 1)",
                 fontsize=14, fontweight="bold", y=0.97)

    row_params = [(1, 1, PRIMARY, "a = 1, b = 1"), (3, 2, SECONDARY, "a = 3, b = 2")]

    for row, (a, b, color, row_label) in enumerate(row_params):
        for col, (delta, label) in enumerate(deltas):
            ax = axes[row, col]
            _, x, y = lissajous(A=1, B=1, a=a, b=b, delta=delta, num_points=900)
            style_axes(ax, (-1.18, 1.18), (-1.18, 1.18))
            ax.plot(x, y, color=color, linewidth=2.1)
            ax.set_xticks([])
            ax.set_yticks([])
            if row == 0:
                ax.set_title(label, fontsize=11, fontweight="bold", pad=6)
            if col == 0:
                ax.set_ylabel(row_label, fontsize=11, fontweight="bold", labelpad=8)

    fig.subplots_adjust(left=0.07, right=0.98, top=0.84, bottom=0.05, wspace=0.14, hspace=0.18)
    fig.savefig(os.path.join(OUT_DIR, "04_phase_delta.png"), dpi=175, facecolor=BG_LIGHT)
    plt.close(fig)


def make_num_points_image():
    """05. Влияние количества точек N (шага параметра t)."""
    points_list = [15, 30, 60, 400]
    colors = [SECONDARY, AMBER, TEAL, PRIMARY]

    fig, axes = plt.subplots(1, 4, figsize=(12.0, 3.5), facecolor=BG_LIGHT)
    fig.suptitle("Влияние количества точек N на плавность кривой (a = 3, b = 2, δ = π/2)",
                 fontsize=13, fontweight="bold", y=0.98)

    for ax, n, color in zip(axes, points_list, colors):
        _, x, y = lissajous(A=1, B=1, a=3, b=2, delta=np.pi / 2, num_points=n)
        style_axes(ax, (-1.2, 1.2), (-1.2, 1.2))
        ax.plot(x, y, color=color, linewidth=2.0, marker="o" if n <= 30 else None, markersize=3.5)
        ax.set_title(f"N = {n} точек", fontsize=11, fontweight="bold", pad=6)
        ax.set_xticks([-1, 0, 1])
        ax.set_yticks([-1, 0, 1])

    fig.subplots_adjust(left=0.05, right=0.98, top=0.80, bottom=0.12, wspace=0.22)
    fig.savefig(os.path.join(OUT_DIR, "05_num_points.png"), dpi=180, facecolor=BG_LIGHT)
    plt.close(fig)


def make_t_range_image():
    """06. Влияние диапазона параметра t."""
    ranges = [
        (np.pi / 2, "t ∈ [0, π/2]\n(25% фигуры)"),
        (np.pi, "t ∈ [0, π]\n(50% фигуры)"),
        (3 * np.pi / 2, "t ∈ [0, 3π/2]\n(75% фигуры)"),
        (2 * np.pi, "t ∈ [0, 2π]\n(замкнута!)"),
    ]
    colors = [AMBER, TEAL, ACCENT, PRIMARY]

    fig, axes = plt.subplots(1, 4, figsize=(12.0, 3.6), facecolor=BG_LIGHT)
    fig.suptitle("Влияние диапазона параметра t на прорисовку кривой (a = 3, b = 2, δ = π/2)",
                 fontsize=13, fontweight="bold", y=0.98)

    # Фоновый контур полной кривой
    _, fx, fy = lissajous(A=1, B=1, a=3, b=2, delta=np.pi / 2, num_points=800)

    for ax, (t_max, title), color in zip(axes, ranges, colors):
        _, x, y = lissajous(A=1, B=1, a=3, b=2, delta=np.pi / 2, t_max=t_max, num_points=800)
        style_axes(ax, (-1.2, 1.2), (-1.2, 1.2))
        ax.plot(fx, fy, color="#CBD5E1", linewidth=1.2, linestyle=":")
        ax.plot(x, y, color=color, linewidth=2.4)
        ax.scatter([x[-1]], [y[-1]], color=SECONDARY, s=48, zorder=5)
        ax.set_title(title, fontsize=10, fontweight="bold", pad=6)
        ax.set_xticks([-1, 0, 1])
        ax.set_yticks([-1, 0, 1])

    fig.subplots_adjust(left=0.05, right=0.98, top=0.78, bottom=0.12, wspace=0.22)
    fig.savefig(os.path.join(OUT_DIR, "06_t_range.png"), dpi=180, facecolor=BG_LIGHT)
    plt.close(fig)


def make_irrational_image():
    """07. Нерациональное отношение частот (a=1, b=√2): кривая не замыкается."""
    ranges = [
        (4 * np.pi, "t ∈ [0, 4π]"),
        (12 * np.pi, "t ∈ [0, 12π]"),
        (30 * np.pi, "t ∈ [0, 30π]"),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(11.2, 3.9), facecolor=BG_LIGHT)
    fig.suptitle("Особый случай: нерациональное отношение частот  a = 1, b = √2  (δ = π/2)",
                 fontsize=13, fontweight="bold", y=0.97)

    for ax, (t_max, label) in zip(axes, ranges):
        _, x, y = lissajous(A=1, B=1, a=1, b=np.sqrt(2), delta=np.pi / 2,
                            t_max=t_max, num_points=4500)
        style_axes(ax, (-1.15, 1.15), (-1.15, 1.15), grid=False)
        ax.plot(x, y, color=ACCENT, linewidth=0.85, alpha=0.82)
        ax.set_title(label, fontsize=11, fontweight="bold", pad=6)
        ax.set_xticks([-1, 0, 1])
        ax.set_yticks([-1, 0, 1])

    fig.subplots_adjust(left=0.05, right=0.98, top=0.81, bottom=0.11, wspace=0.2)
    fig.savefig(os.path.join(OUT_DIR, "07_irrational_freq.png"), dpi=180, facecolor=BG_LIGHT)
    plt.close(fig)


def make_creative_gallery():
    """08. Эффектная галерея фигур Лиссажу на тёмном фоне."""
    art_cases = [
        (5, 4, np.pi / 2, "cool", "5 : 4  (δ = π/2)"),
        (7, 5, np.pi / 2, "spring", "7 : 5  (δ = π/2)"),
        (8, 5, np.pi / 3, "plasma", "8 : 5  (δ = π/3)"),
        (9, 7, np.pi / 2, "viridis", "9 : 7  (δ = π/2)"),
    ]
    fig, axes = plt.subplots(1, 4, figsize=(12.2, 3.6), facecolor=DARK_BG)
    fig.suptitle("Галерея сложных фигур Лиссажу", fontsize=14, fontweight="bold",
                 color="#F8FAFC", y=0.97)

    for ax, (a, b, delta, cmap, title) in zip(axes, art_cases):
        ax.set_facecolor(DARK_BG)
        _, x, y = lissajous(A=1, B=1, a=a, b=b, delta=delta, num_points=2600)
        plot_gradient_line(ax, x, y, cmap=cmap, lw=1.8)
        ax.set_xlim(-1.18, 1.18)
        ax.set_ylim(-1.18, 1.18)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(title, fontsize=10.5, color="#E2E8F0", fontweight="bold", pad=6)

    fig.subplots_adjust(left=0.02, right=0.98, top=0.80, bottom=0.06, wspace=0.08)
    fig.savefig(os.path.join(OUT_DIR, "08_creative_gallery.png"), dpi=180, facecolor=DARK_BG)
    plt.close(fig)


# --- АНИМАЦИИ (GIF) ---

def make_anim_phase():
    """Анимация 1: изменение сдвига фаз δ (эффект 3D-вращения)."""
    fig, ax = plt.subplots(figsize=(5.4, 5.4), facecolor=DARK_BG)
    ax.set_facecolor(DARK_BG)
    deltas = np.linspace(0, 2 * np.pi, 72, endpoint=False)

    def animate(delta):
        ax.clear()
        ax.set_facecolor(DARK_BG)
        _, x, y = lissajous(A=1, B=1, a=3, b=2, delta=delta, num_points=700)
        ax.plot(x, y, color="#38BDF8", linewidth=5.5, alpha=0.18)
        plot_gradient_line(ax, x, y, cmap="cool", lw=2.5)
        ax.set_xlim(-1.22, 1.22)
        ax.set_ylim(-1.22, 1.22)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(f"Сдвиг фаз: δ = {delta:.2f} рад ({np.degrees(delta):.0f}°)\n(a = 3, b = 2)",
                     color="#F1F5F9", fontsize=12, fontweight="bold", pad=10)

    ani = animation.FuncAnimation(fig, animate, frames=deltas, interval=55)
    ani.save(os.path.join(OUT_DIR, "anim_01_phase.gif"), writer="pillow", fps=18)
    plt.close(fig)


def make_anim_draw():
    """Анимация 2: пошаговая прорисовка с движущейся точкой и проекциями."""
    fig, ax = plt.subplots(figsize=(5.6, 5.6), facecolor=BG_LIGHT)
    t_full, x_full, y_full = lissajous(A=1, B=1, a=3, b=2, delta=np.pi / 2, num_points=600)
    frames = np.linspace(4, len(t_full), 65, dtype=int)

    def animate(k):
        ax.clear()
        style_axes(ax, (-1.28, 1.28), (-1.28, 1.28))
        # Еле заметный контур
        ax.plot(x_full, y_full, color="#E2E8F0", linewidth=1.3, linestyle=":")
        # Прорисованная часть
        ax.plot(x_full[:k], y_full[:k], color=PRIMARY, linewidth=2.6)
        cx, cy = x_full[k - 1], y_full[k - 1]
        # Проекции на оси
        ax.plot([cx, cx], [0, cy], color=SECONDARY, linestyle="--", linewidth=1.2, alpha=0.8)
        ax.plot([0, cx], [cy, cy], color=TEAL, linestyle="--", linewidth=1.2, alpha=0.8)
        ax.scatter([cx], [0], color=SECONDARY, s=55, zorder=5)
        ax.scatter([0], [cy], color=TEAL, s=55, zorder=5)
        ax.scatter([cx], [cy], color=DARK_TEXT, s=65, zorder=6)
        ax.set_title(f"Построение фигуры во времени: t = {t_full[k - 1]:.2f} рад\n(a = 3, b = 2, δ = π/2)",
                     fontsize=11.5, fontweight="bold", pad=10)

    ani = animation.FuncAnimation(fig, animate, frames=frames, interval=55)
    ani.save(os.path.join(OUT_DIR, "anim_02_draw.gif"), writer="pillow", fps=18)
    plt.close(fig)


def make_anim_amplitude():
    """Анимация 3: изменение амплитуды A (растяжение/сжатие по X)."""
    fig, ax = plt.subplots(figsize=(5.6, 5.0), facecolor=BG_LIGHT)
    A_values = np.concatenate([np.linspace(0.4, 2.4, 30), np.linspace(2.4, 0.4, 30)])

    def animate(A):
        ax.clear()
        B = 1.2
        style_axes(ax, (-2.8, 2.8), (-1.7, 1.7))
        rect = plt.Rectangle((-A, -B), 2 * A, 2 * B, fill=False,
                             edgecolor="#64748B", linestyle="--", linewidth=1.1)
        ax.add_patch(rect)
        _, x, y = lissajous(A=A, B=B, a=3, b=2, delta=np.pi / 2, num_points=600)
        ax.plot(x, y, color=TEAL, linewidth=2.5)
        ax.set_title(f"Изменение амплитуды A = {A:.2f}  (B = {B:.1f})",
                     fontsize=12, fontweight="bold", pad=10)

    ani = animation.FuncAnimation(fig, animate, frames=A_values, interval=55)
    ani.save(os.path.join(OUT_DIR, "anim_03_amplitude.gif"), writer="pillow", fps=18)
    plt.close(fig)


def make_anim_points():
    """Анимация 4: увеличение числа точек N от ломаной до гладкой кривой."""
    fig, ax = plt.subplots(figsize=(5.4, 5.4), facecolor=BG_LIGHT)
    counts = np.concatenate([np.arange(6, 50, 2), np.arange(50, 201, 6)])

    def animate(n):
        ax.clear()
        style_axes(ax, (-1.22, 1.22), (-1.22, 1.22))
        _, x, y = lissajous(A=1, B=1, a=3, b=2, delta=np.pi / 2, num_points=int(n))
        ax.plot(x, y, color=ACCENT, linewidth=2.2,
                marker="o" if n <= 45 else None, markersize=3.8)
        ax.set_title(f"Количество точек: N = {int(n)}\n(a = 3, b = 2, δ = π/2)",
                     fontsize=12, fontweight="bold", pad=10)

    ani = animation.FuncAnimation(fig, animate, frames=counts, interval=70)
    ani.save(os.path.join(OUT_DIR, "anim_04_points.gif"), writer="pillow", fps=14)
    plt.close(fig)


def make_anim_freq_morph():
    """Анимация 5: плавное изменение частоты b от 1 до 5 (при a=2, δ=π/2)."""
    fig, ax = plt.subplots(figsize=(5.4, 5.4), facecolor=DARK_BG)
    b_values = np.concatenate([np.linspace(1, 5, 48), np.linspace(5, 1, 32)])

    def animate(b):
        ax.clear()
        ax.set_facecolor(DARK_BG)
        _, x, y = lissajous(A=1, B=1, a=2, b=b, delta=np.pi / 2, t_max=4 * np.pi, num_points=1200)
        ax.plot(x, y, color="#F43F5E", linewidth=4.8, alpha=0.16)
        plot_gradient_line(ax, x, y, cmap="spring", lw=2.2)
        ax.set_xlim(-1.22, 1.22)
        ax.set_ylim(-1.22, 1.22)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(f"Плавное изменение частоты: b = {b:.2f}\n(a = 2, δ = π/2)",
                     color="#F1F5F9", fontsize=12, fontweight="bold", pad=10)

    ani = animation.FuncAnimation(fig, animate, frames=b_values, interval=60)
    ani.save(os.path.join(OUT_DIR, "anim_05_freq_b.gif"), writer="pillow", fps=16)
    plt.close(fig)


def main():
    print("Генерация статических графиков...")
    make_cover_image()
    make_base_curve_image()
    make_amplitudes_image()
    make_freq_ratio_table()
    make_phase_delta_image()
    make_num_points_image()
    make_t_range_image()
    make_irrational_image()
    make_creative_gallery()

    print("Генерация GIF-анимаций (это может занять ~20-40 секунд)...")
    make_anim_phase()
    make_anim_draw()
    make_anim_amplitude()
    make_anim_points()
    make_anim_freq_morph()

    print(f"Готово! Все файлы сохранены в: {OUT_DIR}")


if __name__ == "__main__":
    main()
