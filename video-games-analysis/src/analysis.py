from load_data import load_data

data = load_data()

def total_sales(data):
    s = 0
    for game in data:
        s += float(game["Global_Sales"])
    return s

def genre_sales(data):
    genres = {}
    for game in data:
        genre = game["Genre"]
        sales = float(game["Global_Sales"])

        if genre not in genres:
            genres[genre] = 0

        genres[genre] += sales

    return genres

def year_sales(data):
    years = {}
    for game in data:
        if game["Year"] == "N/A":
            continue

        year = int(float(game["Year"]))
        sales = float(game["Global_Sales"])

        if year not in years:
            years[year] = 0

        years[year] += sales

    return years

def platform_sales(data, platform):
    s = 0
    for game in data:
        if game["Platform"] == platform:
            s += float(game["Global_Sales"])
    return s

def average_sales(data):
    return total_sales(data) / len(data)

def regional_sales(data):
    regions = {
        "Северная Америка": "NA_Sales",
        "Европа": "EU_Sales",
        "Япония": "JP_Sales",
        "Другие регионы": "Other_Sales"
    }

    result = {}
    for region, column in regions.items():
        result[region] = sum(float(game[column]) for game in data)

    return result


genres = genre_sales(data)
years = year_sales(data)
regions = regional_sales(data)

best_genre = max(genres, key=genres.get)

ps2 = platform_sales(data, "PS2")
xbox = platform_sales(data, "X360")

answers = [
    f"Строк в файле: {len(data)}",
    f"Общие мировые продажи: {total_sales(data):.2f} млн копий",
    f"Самый продаваемый жанр: {best_genre} ({genres[best_genre]:.2f} млн копий)",
    f"Средние продажи одной игры: {average_sales(data):.2f} млн копий",
    f"Продажи PS2: {ps2:.2f} млн копий",
    f"Продажи Xbox 360: {xbox:.2f} млн копий",
    f"Разница между PS2 и Xbox 360: {abs(ps2 - xbox):.2f} млн копий",
    "Продажи по регионам:",
]

for year in sorted(years):
    answers.append(f"Продажи за {year} год: {years[year]:.2f} млн копий")

for region, sales in regions.items():
    answers.append(f"{region}: {sales:.2f} млн копий")

for answer in answers:
    print(answer)

with open("results/answers.txt", "w", encoding="utf-8") as file:
    for answer in answers:
        file.write(answer + "\n")