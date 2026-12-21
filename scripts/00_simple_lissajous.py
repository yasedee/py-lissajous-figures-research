# -*- coding: utf-8 -*-
"""Самый простой пример: одна фигура Лиссажу в окне Matplotlib."""
import numpy as np
import matplotlib.pyplot as plt

# Задаём параметры фигуры Лиссажу
A = 1               # амплитуда по оси X
B = 1               # амплитуда по оси Y
a = 3               # частота по оси X
b = 2               # частота по оси Y
delta = np.pi / 2   # сдвиг фаз (90 градусов)

# Создаём 1000 точек параметра t от 0 до 2π
t = np.linspace(0, 2 * np.pi, 1000)

# Считаем координаты x и y
x = A * np.sin(a * t + delta)
y = B * np.sin(b * t)

# Рисуем и открываем окно с графиком
plt.figure(figsize=(6, 6))
plt.plot(x, y, linewidth=2)
plt.title(f"Фигура Лиссажу (a={a}, b={b}, δ=π/2)")
plt.xlabel("x")
plt.ylabel("y")
plt.axis("equal")
plt.grid(True, linestyle="--", alpha=0.6)
plt.show()
