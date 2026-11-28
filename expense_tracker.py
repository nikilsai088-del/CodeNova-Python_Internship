import csv
from datetime import datetime
from pathlib import Path

FILE_NAME = Path("expenses.csv")
FIELDNAMES = ["id", "date", "category", "description", "amount"]


def load_expenses():
    """Read saved expenses from the CSV file."""
    if not FILE_NAME.exists():
        return []

    with FILE_NAME.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def save_expenses(expenses):
    """Save all expenses to the CSV file."""
    with FILE_NAME.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(expenses)


def get_next_id(expenses):
    """Create the next expense ID."""
    if not expenses:
        return 1
    return max(int(expense["id"]) for expense in expenses) + 1


def add_expense():
    """Get expense details and save the new record."""
    expenses = load_expenses()

    while True:
        date_text = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date. Example format: 2026-11-19")

    category = input("Enter category (Food/Travel/Shopping/etc.): ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Enter category: ").strip()

    description = input("Enter description: ").strip()

    while True:
        amount_text = input("Enter amount: ").strip()
        try:
            amount = float(amount_text)
            if amount <= 0:
                print("Amount must be greater than zero.")
                continue
            break
        except ValueError:
            print("Please enter a valid number for the amount.")

    new_expense = {
        "id": str(get_next_id(expenses)),
        "date": date_text,
        "category": category.title(),
        "description": description,
        "amount": f"{amount:.2f}"
    }

    expenses.append(new_expense)
    save_expenses(expenses)
    print("Expense added successfully!")


def view_expenses():
    """Display all saved expense records."""
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    print("\nID | Date       | Category   | Description       | Amount")
    print("-" * 65)

    for expense in expenses:
        print(
            f"{expense['id']:>2} | "
            f"{expense['date']} | "
            f"{expense['category']:<10} | "
            f"{expense['description']:<17} | "
            f"₹{float(expense['amount']):.2f}"
        )


def delete_expense():
    """Delete an expense using its ID."""
    expenses = load_expenses()

    if not expenses:
        print("No expenses available to delete.")
        return

    view_expenses()

    expense_id = input("\nEnter the ID of the expense to delete: ").strip()
    updated_expenses = [
        expense for expense in expenses
        if expense["id"] != expense_id
    ]

    if len(updated_expenses) == len(expenses):
        print("Expense ID not found.")
    else:
        save_expenses(updated_expenses)
        print("Expense deleted successfully!")


def monthly_summary():
    """Display category totals and total spending for a month."""
    expenses = load_expenses()

    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month. Example format: 2026-11")
        return

    category_totals = {}

    for expense in expenses:
        if expense["date"].startswith(month):
            category = expense["category"]
            amount = float(expense["amount"])

            if category not in category_totals:
                category_totals[category] = 0

            category_totals[category] += amount

    if not category_totals:
        print(f"No expenses found for {month}.")
        return

    print(f"\n===== SUMMARY FOR {month} =====")
    grand_total = 0

    for category, total in category_totals.items():
        print(f"{category:<15}: ₹{total:.2f}")
        grand_total += total

    print("-" * 30)
    print(f"{'Total':<15}: ₹{grand_total:.2f}")


def main():
    """Display the menu and run the selected operation."""
    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Monthly Summary")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            delete_expense()
        elif choice == "4":
            monthly_summary()
        elif choice == "5":
            print("Thank you for using Personal Expense Tracker!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
