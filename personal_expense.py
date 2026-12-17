import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "expenses.json"

CATEGORIES = [
    "food",
    "health",
    "transport",
    "education",
    "shopping",
    "entertainment",
    "bills",
    "other"
]


def load_expenses():
    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r") as file:
            expenses = json.load(file)

        if isinstance(expenses, list):
            return expenses

        print("Invalid expense data format.")
        return None

    except json.JSONDecodeError:
        print("Unable to read file data: The JSON file is empty or invalid.")
        return None

    except OSError as error:
        print(f"Unable to read file data: {error}")
        return None


def save_expenses(expenses):
    try:
        with open(DATA_FILE, "w") as file:
            json.dump(expenses, file, indent=4)

        return True

    except OSError as error:
        print(f"Unable to save expense data: {error}")
        return False


def show_categories():
    print("\nExpense Categories")

    for index, category in enumerate(CATEGORIES, start=1):
        print(f"{index}. {category.capitalize()}")


def select_category():
    show_categories()

    try:
        choice = int(input("\nSelect a category: "))

        if 1 <= choice <= len(CATEGORIES):
            return CATEGORIES[choice - 1]

        print("Invalid category selection.")
        return None

    except ValueError:
        print("Please enter a valid number.")
        return None


def generate_id_number(expenses):
    if not expenses:
        return 1

    existing_ids = [
        expense["id"]
        for expense in expenses
        if isinstance(expense.get("id"), int)
    ]

    if not existing_ids:
        return 1

    return max(existing_ids) + 1


def add_expense(expenses):
    print("\nAdd New Expense")

    description = input("Enter expense description: ").strip()

    if not description:
        print("Description cannot be empty.")
        return

    try:
        amount = float(input("Enter amount (LKR): "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid amount.")
        return

    category = select_category()

    if category is None:
        return

    date_input = input("Enter date (YYYY-MM-DD): ").strip()

    try:
        expense_date = datetime.strptime(date_input, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format.")
        return

    expense = {
        "id": generate_id_number(expenses),
        "description": description,
        "amount": amount,
        "category": category,
        "date": expense_date.strftime("%Y-%m-%d")
    }

    expenses.append(expense)

    if save_expenses(expenses):
        print("Expense added successfully.")
    else:
        expenses.pop()
        print("Expense could not be saved.")


def view_expenses(expenses):
    print("\nAll Expenses")

    if not expenses:
        print("No expenses recorded yet.")
        return

    for expense in expenses:
        print("ID:", expense["id"])
        print("Description:", expense["description"])
        print("Amount: LKR", f'{expense["amount"]:.2f}')
        print("Category:", expense["category"].capitalize())
        print("Date:", expense["date"])
        print()


def search_by_category(expenses):
    print("\nSearch Expenses by Category")

    category = select_category()

    if category is None:
        return

    matching_expenses = [
        expense for expense in expenses
        if expense["category"].lower() == category
    ]

    if not matching_expenses:
        print("No expenses found in this category.")
        return

    total = 0

    for expense in matching_expenses:
        print("\nID:", expense["id"])
        print("Description:", expense["description"])
        print("Amount: LKR", f'{expense["amount"]:.2f}')
        print("Date:", expense["date"])

        total += expense["amount"]

    print("\nTotal for", category.capitalize(), ": LKR", f"{total:.2f}")


def monthly_summary(expenses):
    print("\nMonthly Expense Summary")

    month_input = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month_input, "%Y-%m")
    except ValueError:
        print("Invalid month format.")
        return

    monthly_expenses = [
        expense for expense in expenses
        if expense["date"].startswith(month_input)
    ]

    if not monthly_expenses:
        print("No expenses found for this month.")
        return

    total = sum(expense["amount"] for expense in monthly_expenses)

    print("\nMonth:", month_input)
    print("Total expenses: LKR", f"{total:.2f}")
    print("Number of transactions:", len(monthly_expenses))

    category_totals = {}

    for expense in monthly_expenses:
        category = expense["category"]

        category_totals[category] = (
            category_totals.get(category, 0) + expense["amount"]
        )

    print("\nCategory Breakdown")

    for category, amount in category_totals.items():
        print(category.capitalize(), ": LKR", f"{amount:.2f}")


def delete_expense(expenses):
    print("\nDelete Expense")

    if not expenses:
        print("No expenses available to delete.")
        return

    view_expenses(expenses)

    try:
        expense_id = int(input("Enter expense ID to delete: "))
    except ValueError:
        print("Please enter a valid ID.")
        return

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)

            if save_expenses(expenses):
                print("Expense deleted successfully.")
            else:
                expenses.append(expense)
                print("Unable to delete expense.")
            return

    print("Expense ID not found.")


def display_menu():
    print("\nPersonal Expense Tracker")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search by Category")
    print("4. Monthly Summary")
    print("5. Delete Expense")
    print("6. Exit")


def main():
    expenses = load_expenses()

    if expenses is None:
        print("Program stopped to protect your existing data.")
        return

    while True:
        display_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            search_by_category(expenses)

        elif choice == "4":
            monthly_summary(expenses)

        elif choice == "5":
            delete_expense(expenses)

        elif choice == "6":
            print("Thank you for using Personal Expense Tracker.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
