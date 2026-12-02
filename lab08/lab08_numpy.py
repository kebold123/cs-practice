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

print("Третье задание: ")
print("форма:", temperatures.shape)
print("число измерений:", temperatures.ndim)
print("число элементов:", temperatures.size)
print("вторая строка, третий столбец:", temperatures[1, 2])   # 16
print("первая строка:", temperatures[0])
print("последний столбец:", temperatures[:, -1])
print("первые две строки без первого столбца:\n", temperatures[:2, 1:])
print("центральный фрагмент 2x2:\n", temperatures[0:2, 1:3])
print("форма центрального фрагмента:", temperatures[0:2, 1:3].shape)
print()

# Задание 4. Прямоугольные срезы

matrix = np.arange(1, 26).reshape(5, 5)

first = matrix[:3]           # первые три строки
last = matrix[3:]            # последние две строки
cols = matrix[:, :2]         # первые два столбца
middle = matrix[1:4, 2:5]    # строки 1-3, столбцы 2-4
corner = matrix[3:, 3:]      # правый нижний блок 2x2

print("Четвертое задание: ")
print("первые три строки:\n", first)
print("последние две строки:\n", last)
print("первые два столбца:\n", cols)
print("строки 1-3, столбцы 2-4:\n", middle)
print("правый нижний блок 2x2:\n", corner)

print(first.shape, last.shape, cols.shape, middle.shape, corner.shape)
print()

# Задание 5. Изменение массива с помощью срезов

# Примеры из задания
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9

changed_hours = hours.copy()
changed_hours[2:5] = 99   # индексы 2, 3, 4 — правая граница не входит
changed_hours[::2] = -1   # каждый второй, начиная с первого (индексы 0, 2, 4)

print("Пятое задание: ")
print("changed_hours:", changed_hours)
print("hours:", hours)
# .copy() нужна потому, что срез в NumPy не копирует данные,
# а возвращает представление (view) того же буфера памяти.
# Без .copy() присваивания по срезам изменили бы и исходный hours.

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0           # вся вторая строка
changed_matrix[:, -1] = -1         # последний столбец
changed_matrix[1:4, 1:4] = 100     # центральный блок 3x3 (индексы 1-3)

print("изменённая матрица:\n", changed_matrix)
print("исходная матрица:\n", matrix)
print()
# Задание 6. Изменение формы

numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print("Шестое задание: ")
print("numbers shape:", numbers.shape)
print("table shape:", table.shape)
print("transposed shape:", transposed.shape)
print()

# reshape(3, 4) работает, потому что 3 * 4 = 12 — столько элементов в numbers.
# reshape(5, 3) вызовет ошибку: 5 * 3 = 15, а число элементов нельзя
# ни создать, ни потерять, форма меняет только раскладку тех же данных.