import csv
import json
from pathlib import Path
from budget_manager.models import Transaction
from budget_manager.validation import validate_row

CSV_COLUMNS = ["id", "date", "kind", "category", "amount", "currency"]

def save_transactions(path, transactions):
    data = [t.to_dict() for t in transactions]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def load_transactions(path):
    path = Path(path)
    if not path.exists():
        return[]
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    transactions = []
    for record_number, d in enumerate(data, start=1):
        try:
            transactions.append(validate_row(d))
        except ValueError as error:
            raise ValueError(f"Record {record_number} in {path}: {error}")
    return transactions


def import_csv(path):
    transactions = []
    errors = []
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != CSV_COLUMNS:
            raise ValueError(f"CSV header must be: {','.join(CSV_COLUMNS)}")
        for row_number, row in enumerate(reader, start=2):
            try:
                transactions.append(validate_row(row))
            except ValueError as error:
                errors.append(f"Row {row_number}: {error}")
    return transactions, errors