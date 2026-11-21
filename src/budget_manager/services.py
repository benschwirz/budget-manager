def add_transaction(transactions, new_transaction):
    for t in transactions:
        if t.id == new_transaction.id:
            raise ValueError(f"id {new_transaction.id} already exists")
    transactions.append(new_transaction)

def filter_by_category(transactions, category):
    return [t for t in transactions if t.category == category]

def summarize(transactions):
    income = 0
    expenses = 0
    for t in transactions:
        if t.kind == "income":
            income += t.amount
        else:
            expenses += t.amount
    return {"Income": income, "Expenses": expenses, "Balance": income - expenses}

def totals_by_category(transactions):
    totals = {}
    for t in transactions:
        if t.kind == "expense":
            if t.category not in totals:
                totals[t.category] = 0
            totals[t.category] += t.amount
    return totals
