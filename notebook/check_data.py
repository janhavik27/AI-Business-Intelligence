import csv

with open("data/SampleSuperstore.csv", encoding="utf-8-sig") as file:
    reader = csv.reader(file)
    columns = next(reader)

for column in columns:
    print(column)