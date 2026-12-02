import numpy as np


def make_hours() -> list[int]:
    """Возвращает вектор часов: от 0 до 21 с шагом 3."""
    hours = np.arange(0, 22, 3)
    return hours.tolist()


def vector_report(values: list[float]) -> dict:
    """Возвращает третий, последний, средний срез,
    каждый второй и развёрнутый вектор."""
    arr = np.asarray(values, dtype=float)

    return {
        "third": arr[2],
        "last": arr[-1],
        "middle": arr[2:6].tolist(),
        "every_second": arr[::2].tolist(),
        "reversed": arr[::-1].tolist(),
    }


def change_vector(values: list[float]) -> list[float]:
    """В независимой копии заменяет индексы 2-4 на 99,
    затем каждый второй элемент — на -1."""
    arr = np.asarray(values, dtype=float).copy()

    arr[2:5] = 99
    arr[::2] = -1

    return arr.tolist()


def cap_above(values: list[float], limit: float) -> list[float]:
    """Заменяет все значения, которые больше limit,
    на limit с помощью одной маски."""
    arr = np.asarray(values, dtype=float).copy()

    arr[arr > limit] = limit

    return arr.tolist()


def celsius_to_fahrenheit(values: list[float]) -> list[float]:
    """Переводит весь вектор температур из Цельсия в Фаренгейт без цикла."""
    arr = np.asarray(values, dtype=float)

    fahrenheit = arr * 9 / 5 + 32   # сразу над всем массивом

    return fahrenheit.tolist()


print(make_hours())
print(vector_report([0, 3, 6, 9, 12, 15, 18, 21]))
print(change_vector([0, 3, 6, 9, 12, 15, 18, 21]))
print(cap_above([12, 27, 19, 30, 22, 31], 25))
print(celsius_to_fahrenheit([0, 20, -40]))