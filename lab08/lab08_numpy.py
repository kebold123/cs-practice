import numpy as np

# Задание 1. Создание векторов и матриц

hours = np.arange(0, 22, 3)        # числа от 0 до 21 с шагом 3
line = np.linspace(0, 1, 5)        # пять равноудалённых чисел от 0 до 1 включительно
zeros = np.zeros(6, dtype=int)     # вектор из шести нулей целого типа
unknown_table = np.full((2, 3), -1)  # матрица формы (2, 3), заполненная -1
identity = np.eye(3)               # единичная матрица 3x3

print("Первое задание: ")
print("hours: ", hours)
print("shape: ", hours.shape)
print("ndim: ", hours.ndim)
print("size: ", hours.size)
print("dtype: ", hours.dtype)
print()

# Задание 2. Индексы и срезы в векторе

print("Второе задание: ")
print("третий элемент: ", hours[2])
print("последний элемент: ", hours[-1])
print("элементы с индексами 2-5: ", hours[2:6])
print("каждый второй элемент: ", hours[::2])
print("в обратном порядке: ", hours[::-1])
print()
