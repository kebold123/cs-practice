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


def matrix_vector_product(matrix: list[list[float]],
                          vector: list[float]) -> list[float]:
    """Умножает матрицу на вектор через оператор @."""
    return (np.asarray(matrix) @ np.asarray(vector)).tolist()


def matrix_multiply(left: list[list[float]],
                    right: list[list[float]]) -> list[list[float]]:
    """Матричное произведение left @ right как обычный список списков."""
    return (np.asarray(left) @ np.asarray(right)).tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    """Транспонирует матрицу: строки становятся столбцами."""
    return np.asarray(matrix).T.tolist()


def solve_system(matrix: list[list[float]],
                 vector: list[float]) -> list[float]:
    """Решает квадратную систему matrix @ x = vector через np.linalg.solve."""
    x = np.linalg.solve(np.asarray(matrix, dtype=float),
                        np.asarray(vector, dtype=float))
    return np.round(x, 6).tolist()


def tensor_channel_mean(tensor: list) -> list:
    """Усредняет последнюю ось тензора: например RGB-каналы изображения."""
    return np.asarray(tensor).mean(axis=-1).tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    """Евклидово расстояние между двумя точками-векторами."""
    d = np.linalg.norm(np.asarray(first) - np.asarray(second))
    return round(float(d), 6)


print(make_table(2, 3))
print(rectangle([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 0, 2, 1, 3))
print(replace_rectangle([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1, 3, 1, 3, 0))
print(matrix_vector_product([[2, 1], [0, 3]], [4, -1]))   # [7, -3]
print(matrix_multiply([[1, 2], [3, 4]], [[5, 6], [7, 8]]))
print(transpose_matrix([[1, 2, 3], [4, 5, 6]]))
print(solve_system([[2, 1], [1, -1]], [7, 1]))   # [2.666667, 1.666667]
print(tensor_channel_mean([[[10, 20, 30], [40, 50, 60]]]))
print(point_distance([0, 0], [3, 4]))            # 5.0