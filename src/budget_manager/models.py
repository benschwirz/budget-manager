KINDS= ["income", "expense"]
CATEGORIES = ["food", "transport", "leisure", "coffee", "salary", "allowance", "rent", "sports", "other"]
CURRENCIES = ["EUR", "USD"]

class Transaction:
    def __init__(self, id, date, kind, category, amount, currency):
        self.id = id
        self.date = date
        self.kind = kind
        self.category = category
        self.amount = amount
        self.currency = currency

    def to_dict(self):
        return {"id": self.id,
            "date": self.date,
            "kind": self.kind,
            "category": self.category,
            "amount": self.amount,
            "currency": self.currency,
        }


