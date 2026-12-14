import numpy as np
from load_data import load_data

data = load_data()

values = []
table = []

for game in data:
    values.append(float(game["Global_Sales"]))
    table.append([
        float(game["NA_Sales"]),
        float(game["Global_Sales"])
    ])

values = np.array(values)
table = np.array(table)

print("Форма массива:", values.shape)
print(f"Среднее: {values.mean():.2f} млн копий")
print(f"Максимум: {values.max():.2f} млн копий")

above_average = values[values > values.mean()]
print("Выше среднего:", len(above_average))

print("Форма таблицы:", table.shape)
print("Первые три строки:")
print(table[:3, :2])