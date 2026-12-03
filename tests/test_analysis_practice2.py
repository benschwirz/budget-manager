import pandas as pd
from budget_manager.analysis import load_csv, identify_invalid, overview_1, monthly_2, expense_ranking_3, \
    filtered_view_5, export_views, category_percentages_4

df =load_csv("data/sample_transactions_p2.csv")
valid, invalid = identify_invalid(df)

# Test 1, normal summary
summary = overview_1(valid)
euro = summary.loc[summary["currency"]=="EUR"]
assert euro["total_income"].iloc[0] == 5600.0
assert round(euro["balance"].iloc[0], 2) == 3680.82
print("Test 1 passed: normal summary")

# Test 2, boundary: no expenses, so percentage should be /
only_income = pd.DataFrame([{"id": "T1", "date": "2026-11-01", "kind": "income", "category": "salary", "amount": "100", "currency": "EUR"}])
valid_income, invalid_income = identify_invalid(only_income)
assert category_percentages_4(valid_income).empty
print("Test 2 passed: boundary income only")

# Test 3, filtered views
filtered = filtered_view_5(valid, "2026-10", "food")
assert filtered["id"].tolist() == ["T103", "T109"]
print("Test 3 passed: filtered views")

# Test 4, invalid data
bad_data = load_csv("data/sample_invalid.csv")
bad_data_valid, bad_data_invalid = identify_invalid(bad_data)
assert len(bad_data_valid) == 1
assert len(bad_data_invalid) == 11
assert bad_data_invalid.loc[bad_data_invalid["id"] == "T202", "Why"].tolist() == ["duplicate id", "duplicate id"]
print("test 4 passed: invalid data")

# Test 5, export and read back
monthly_path, ranking_path = export_views(valid, 'test_reports', "data/sample_transactions_p2.csv")
reloaded = pd.read_csv(monthly_path)
pd.testing.assert_frame_equal(reloaded, monthly_2(valid).round(2))
print("Test 5 passed: exporting and read back")