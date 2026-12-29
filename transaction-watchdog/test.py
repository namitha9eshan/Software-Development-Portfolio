import csv

transactions = []
with open("transactions.csv", mode = "r", newline="", encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        transactions.append(row)

