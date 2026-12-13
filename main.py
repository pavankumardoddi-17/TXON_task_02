import json
import os
from datetime import datetime
from collections import defaultdict

DATA_FILE = "expenses.json"


def load_expenses():
    """Load expenses from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read expenses.json. Starting with an empty list.")
        return []


def save_expenses(expenses):
    """Save all expenses to the JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


def get_next_id(expenses):
    return max((expense["id"] for expense in expenses), default=0) + 1


def add_expense(expenses):
    print("\n--- Add New Expense ---")

    while True:
        try:
            amount = float(input("Enter amount (₹): ").strip())
            if amount <= 0:
                print("Amount must be greater than zero.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    category = input("Enter category (e.g. Food, Travel, Bills): ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Enter category: ").strip()

    date_text = input("Enter date (DD-MM-YYYY) or press Enter for today: ").strip()
    if not date_text:
        expense_date = datetime.today().strftime("%d-%m-%Y")
    else:
        try:
            expense_date = datetime.strptime(date_text, "%d-%m-%Y").strftime("%d-%m-%Y")
        except ValueError:
            print("Invalid date. Using today's date.")
            expense_date = datetime.today().strftime("%d-%m-%Y")

    description = input("Short description: ").strip()
    if not description:
        description = "No description"

    expense = {
        "id": get_next_id(expenses),
        "amount": round(amount, 2),
        "category": category.title(),
        "date": expense_date,
        "description": description
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added and saved successfully.")


def view_expenses(expenses):
    print("\n--- Expense History ---")
    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"{'ID':<5}{'Date':<13}{'Category':<16}{'Amount (₹)':>13}  Description")
    print("-" * 75)
    for expense in sorted(expenses, key=lambda item: (item["date"], item["id"])):
        print(
            f"{expense['id']:<5}"
            f"{expense['date']:<13}"
            f"{expense['category']:<16}"
            f"{expense['amount']:>13.2f}  "
            f"{expense['description']}"
        )


def show_total(expenses):
    total = sum(expense["amount"] for expense in expenses)
    print(f"\nTotal spending: ₹{total:,.2f}")


def category_summary(expenses):
    print("\n--- Category-wise Summary ---")
    if not expenses:
        print("No expenses recorded yet.")
        return

    totals = defaultdict(float)
    for expense in expenses:
        totals[expense["category"]] += expense["amount"]

    for category, amount in sorted(totals.items()):
        print(f"{category:<20} ₹{amount:,.2f}")

    print("-" * 32)
    print(f"{'TOTAL':<20} ₹{sum(totals.values()):,.2f}")


def search_by_category(expenses):
    category = input("\nEnter category to search: ").strip().casefold()
    matches = [
        expense for expense in expenses
        if expense["category"].casefold() == category
    ]

    if matches:
        view_expenses(matches)
        print(f"Matching expenses: {len(matches)}")
        print(f"Category total: ₹{sum(item['amount'] for item in matches):,.2f}")
    else:
        print("No expenses found for that category.")


def search_by_date(expenses):
    date_text = input("\nEnter date (DD-MM-YYYY): ").strip()
    try:
        search_date = datetime.strptime(date_text, "%d-%m-%Y").strftime("%d-%m-%Y")
    except ValueError:
        print("Invalid date format. Use DD-MM-YYYY.")
        return

    matches = [item for item in expenses if item["date"] == search_date]
    if matches:
        view_expenses(matches)
        print(f"Total for {search_date}: ₹{sum(item['amount'] for item in matches):,.2f}")
    else:
        print("No expenses found for that date.")


def delete_expense(expenses):
    view_expenses(expenses)
    if not expenses:
        return

    try:
        expense_id = int(input("\nEnter the ID of the expense to delete: "))
    except ValueError:
        print("Please enter a valid numeric ID.")
        return

    for index, expense in enumerate(expenses):
        if expense["id"] == expense_id:
            confirmation = input(
                f"Delete '{expense['description']}' (₹{expense['amount']:.2f})? (y/n): "
            ).strip().lower()
            if confirmation == "y":
                expenses.pop(index)
                save_expenses(expenses)
                print("Expense deleted.")
            else:
                print("Deletion cancelled.")
            return

    print("Expense ID not found.")


def display_menu():
    print("\n========== PERSONAL EXPENSE TRACKER ==========")
    print("1. Add new expense")
    print("2. View all expenses")
    print("3. View total spending")
    print("4. Category-wise summary")
    print("5. Search expenses by category")
    print("6. Search expenses by date")
    print("7. Delete an expense")
    print("0. Exit")
    print("===============================================")


def main():
    expenses = load_expenses()
    print("Welcome to Personal Expense Tracker!")

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            category_summary(expenses)
        elif choice == "5":
            search_by_category(expenses)
        elif choice == "6":
            search_by_date(expenses)
        elif choice == "7":
            delete_expense(expenses)
        elif choice == "0":
            print("Thank you for using Personal Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please select an option from the menu.")


if __name__ == "__main__":
    main()
