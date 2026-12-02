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

# Задание 3. Строки и столбцы таблицы

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("форма:", temperatures.shape)
print("число измерений:", temperatures.ndim)
print("число элементов:", temperatures.size)
print("вторая строка, третий столбец:", temperatures[1, 2])   # 16
print("первая строка:", temperatures[0])
print("последний столбец:", temperatures[:, -1])
print("первые две строки без первого столбца:\n", temperatures[:2, 1:])
print("центральный фрагмент 2x2:\n", temperatures[0:2, 1:3])
print("форма центрального фрагмента:", temperatures[0:2, 1:3].shape)

# Задание 4. Прямоугольные срезы

matrix = np.arange(1, 26).reshape(5, 5)

first = matrix[:3]           # первые три строки
last = matrix[3:]            # последние две строки
cols = matrix[:, :2]         # первые два столбца
middle = matrix[1:4, 2:5]    # строки 1-3, столбцы 2-4
corner = matrix[3:, 3:]      # правый нижний блок 2x2

print("первые три строки:\n", first)
print("последние две строки:\n", last)
print("первые два столбца:\n", cols)
print("строки 1-3, столбцы 2-4:\n", middle)
print("правый нижний блок 2x2:\n", corner)

print(first.shape, last.shape, cols.shape, middle.shape, corner.shape)
