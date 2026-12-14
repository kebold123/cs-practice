import matplotlib.pyplot as plt
from load_data import load_data

data = load_data()

years = {}
genres = {}
values = []
na_sales = []
global_sales = []

for game in data:
    year = game["Year"]
    genre = game["Genre"]

    if year != "N/A":
        year = int(float(year))

        if year not in years:
            years[year] = 0

        years[year] += float(game["Global_Sales"])

    if genre not in genres:
        genres[genre] = 0

    genres[genre] += float(game["Global_Sales"])

    values.append(float(game["Global_Sales"]))
    na_sales.append(float(game["NA_Sales"]))
    global_sales.append(float(game["Global_Sales"]))


fig, ax = plt.subplots()
ax.plot(sorted(years), [years[y] for y in sorted(years)])
ax.set_title("Продажи игр по годам")
ax.set_xlabel("Год")
ax.set_ylabel("Продажи, млн копий")
fig.tight_layout()
fig.savefig("charts/by_year.png", dpi=160, bbox_inches="tight")
plt.close(fig)


fig, ax = plt.subplots()

names = list(genres.keys())
sales = list(genres.values())

for i in range(len(sales)):
    for j in range(i + 1, len(sales)):
        if sales[j] > sales[i]:
            sales[i], sales[j] = sales[j], sales[i]
            names[i], names[j] = names[j], names[i]

ax.bar(names, sales)
ax.set_title("Продажи по жанрам")
ax.set_xlabel("Жанр")
ax.set_ylabel("Продажи, млн копий")
ax.tick_params(axis="x", rotation=45)
fig.tight_layout()
fig.savefig("charts/by_genre.png", dpi=160, bbox_inches="tight")
plt.close(fig)


fig, ax = plt.subplots()
ax.hist(values, bins=30)
ax.set_title("Распределение мировых продаж")
ax.set_xlabel("Продажи, млн копий")
ax.set_ylabel("Количество игр")
fig.tight_layout()
fig.savefig("charts/distribution.png", dpi=160, bbox_inches="tight")
plt.close(fig)


fig, ax = plt.subplots()
ax.scatter(na_sales, global_sales, alpha=0.3)
ax.set_title("Продажи в Северной Америке и мире")
ax.set_xlabel("Северная Америка, млн копий")
ax.set_ylabel("Мировые продажи, млн копий")
fig.tight_layout()
fig.savefig("charts/sales_scatter.png", dpi=160, bbox_inches="tight")
plt.close(fig)