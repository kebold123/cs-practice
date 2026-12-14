
import csv

def load_data():
    with open("data/vgsales.csv", "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    return data