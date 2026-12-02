# Personal Budget Manager (Release 1)

A command-line budget manager: add, list and report transactions, import them from a CSV file, and save them to a JSON file. Every transaction is validated when it enters the program.

## Setup

Requires Python 3 and [uv](https://docs.astral.sh/uv/).

```bash
cd budget-manager
uv sync
```

No external libraries are needed (only argparse, csv, json, pathlib and sys from Python's standard library).

## Run

All commands are run from the `src` folder:

```bash
cd src
uv run python -m budget_manager.cli add T001 2026-11-01 income salary 2500.00
uv run python -m budget_manager.cli list
uv run python -m budget_manager.cli list --category food
uv run python -m budget_manager.cli summary
uv run python -m budget_manager.cli import ../data/sample_transactions.csv
uv run python -m budget_manager.cli backup backup.json
```

Transactions are saved in `src/transactions.json`. `add` also takes `--currency` (default `EUR`).

## Example

Importing the sample data (6 valid rows, 8 invalid rows):

```
$ uv run python -m budget_manager.cli import ../data/sample_transactions.csv
Imported 6 transactions
Row 8: Please enter a positive amount.
Row 9: Please enter a positive amount.
Row 10: Amount must be a number.
Row 11: unknown category: tierraburrito, choose from ['food', 'transport', 'leisure', 'coffee', 'salary', 'allowance', 'rent', 'sports', 'other']
Row 12: Please enter valid date format (YYYY-MM-DD).
Row 13: Month must be between 1 and 12.
Row 14: Please enter a valid Transaction ID in T000 format.
id T002 already exists

$ uv run python -m budget_manager.cli summary
Income: 2800.0
Expenses: 871.16
Balance: 1928.84
...
```

## Test

From the project folder (`budget-manager`):

```bash
uv run python tests/test_budget.py
```

Expected output:

```
Test 1 passed: normal case
Test 2 passed: amount boundary
Test 3 passed: date boundary
Test 4 passed: save and reload
```

- Test 1 (normal): two valid transactions give a balance of 1755.0.
- Test 2 (boundary): amount 0.01 is accepted, amount 0 is rejected.
- Test 3 (boundary): month 12 is accepted, month 13 is rejected.
- Test 4: two transactions saved to a JSON file and loaded back are identical.

## Project structure

```
budget-manager/
├── README.md
├── DESIGN.md
├── AI_DISCLOSURE.md
├── data/sample_transactions.csv
├── tests/test_budget.py
└── src/
    └── budget_manager/
        ├── models.py       # Transaction class + allowed values
        ├── validation.py   # checks with clear error messages
        ├── services.py     # add, filter, summarize
        ├── storage.py      # JSON save/load, CSV import
        └── cli.py          # command-line interface
```

## Known limitations

- Commands must be run from the `src` folder; the data file path is relative to it.
- Amounts are stored as floats, so totals can show small rounding differences.
- The date check only verifies the format and the month (1–12), not the day (e.g. `2026-02-31` is accepted).
- Only one currency (EUR) is supported, and totals do not convert currencies.
- Transactions cannot be edited or deleted yet.
- Importing a CSV whose header is not exactly `id,date,kind,category,amount,currency` stops with an error.
- Leap years use a simple year % 4 rule, so 2100 would wrongly count as a leap year.
