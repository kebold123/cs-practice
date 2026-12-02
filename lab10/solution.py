import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    """Создаёт таблицу формы (rows, columns) из чисел от 0 по порядку."""
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(matrix: list[list[float]],
              row_start: int, row_stop: int,
              column_start: int, column_stop: int) -> list[list[float]]:
    """Возвращает прямоугольный фрагмент матрицы обычным срезом."""
    arr = np.asarray(matrix)
    return arr[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(matrix: list[list[float]],
                      row_start: int, row_stop: int,
                      column_start: int, column_stop: int,
                      value: float) -> list[list[float]]:
    """В независимой копии заменяет прямоугольный срез одним значением."""
    arr = np.asarray(matrix).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()



print(make_table(2, 3))
print(rectangle([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 0, 2, 1, 3))
print(replace_rectangle([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1, 3, 1, 3, 0))