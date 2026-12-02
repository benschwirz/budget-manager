from budget_manager.validation import validate_row, validate_amount, validate_date
from budget_manager.services import summarize
from budget_manager.storage import save_transactions, load_transactions

# Test 1
income = validate_row({"id": "T001", "date": "2026-11-01", "kind": "income",
                       "category": "salary", "amount": "2500.00", "currency": "EUR"})
rent = validate_row({"id": "T002", "date": "2026-11-02", "kind": "expense",
                     "category": "rent", "amount": "745.00", "currency": "EUR"})
summary = summarize([income, rent])
assert summary["Balance"] == 1755.0
print("Test 1 passed: normal case")

# Test 2 Boundary
assert validate_amount("0.01") == 0.01
try:
    validate_amount("0")
    assert False, "0 was accepted"
except ValueError:
    pass
print("Test 2 passed: amount boundary")

# Test 3 Boundary
assert validate_date("2026-12-31") == "2026-12-31"
assert validate_date("2026-02-28") == "2026-02-28"
try:
    validate_date("2026-13-01")
    assert False, "month 13 was accepted"
except ValueError:
    pass
try:
    validate_date("2026-02-29")
    assert False, "2026-02-29 was accepted"
except ValueError:
    pass
print("Test 3 passed: date boundary")

#Test 4 (Feedback)
save_transactions("test4.json", [income, rent])
loaded = load_transactions("test4.json")
assert len(loaded) == 2
assert loaded[0].to_dict() == income.to_dict()
assert loaded[1].to_dict() == rent.to_dict()
print("Test 4 passed: save and reload")