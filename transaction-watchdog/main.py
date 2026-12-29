import csv


def load_transactions(file_path):
    with open(file_path, mode= "r", newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        transactions = []
        for row in reader:
           transactions.append(row)
        return transactions

def main():
    for transaction in load_transactions('transactions.csv'):
        print(transaction)

if __name__ == "__main__":
    main()