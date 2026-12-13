# Personal Expense Tracker

A Python 3 console application for recording daily expenses, reviewing spending, and storing records locally in JSON format.

## Features

- Add expenses with amount, category, date, and description.
- Automatically use today's date when no date is entered.
- Save and load expense records using Python's built-in `json` module.
- View all saved expenses.
- Calculate total spending.
- Display category-wise spending summaries.
- Search expenses by category or date.
- Delete an expense by its ID.

## Requirements

- Python 3.8 or later
- No third-party packages are required.

## Project structure

```text
TXON_Task_02/
├── main.py
├── expenses.json
├── README.md
└── .gitignore
```

## How to run

1. Download or clone this project.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python main.py
   ```

   On some systems, use:

   ```bash
   python3 main.py
   ```

4. Select an option from the menu by entering its number.
5. Choose `0` to exit.

## Data storage

The application creates `expenses.json` automatically when the first expense is added. The file stores a JSON list of expense dictionaries. Keep this file to preserve your records.

Example record:

```json
{
    "id": 1,
    "amount": 250.0,
    "category": "Food",
    "date": "13-06-2026",
    "description": "Lunch"
}
```

## Date format

Enter dates in `DD-MM-YYYY` format, for example `16-06-2026`. Press Enter when prompted for a date to use today's date.

## Notes

- Amounts must be positive numbers.
- Category names are stored in title case.
- This is a local console application; records remain on the computer in `expenses.json`.
- Back up `expenses.json` if you need to preserve your expense history.

## Concepts used

- Python functions
- Lists and dictionaries
- Loops and conditional statements
- Exception handling
- File handling with `json`
- Date handling with `datetime`
- `collections.defaultdict`
