"""Simple Expense Tracker using a text file (beginner-friendly)."""

from datetime import date

FILE_NAME = "expenses.txt"


def load_expenses():
    """Read saved expenses from the text file into a list."""
    expenses = []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) == 4:
                    expense_date, category, amount, description = parts
                    try:
                        expenses.append([expense_date, category, float(amount), description])
                    except ValueError:
                        continue  # Skip a line if its amount is not a number.
    except FileNotFoundError:
        pass  # The file will be created when the first expense is added.

    return expenses


def add_expense():
    """Ask for expense information and append it to the file."""
    category = input("Enter category (e.g., Food): ").strip().title()
    if not category or "|" in category:
        print("Enter a valid category (without |).")
        return

    try:
        amount = float(input("Enter amount (Rs.): "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    description = input("Enter description (optional): ").strip()
    if "|" in description:
        print("Description cannot contain |.")
        return

    today = str(date.today())

    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(f"{today}|{category}|{amount:.2f}|{description}\n")

    print("Expense added successfully!")


def view_expenses(expenses):
    """Display numbered expenses."""
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n--- Your Expenses ---")
    for number, expense in enumerate(expenses, start=1):
        expense_date, category, amount, description = expense
        print(f"{number}. {expense_date} | {category} | Rs. {amount:.2f} | {description}")


def show_total(expenses):
    """Calculate the total amount spent."""
    total = 0
    for expense in expenses:
        total += expense[2]
    print(f"Total spending: Rs. {total:.2f}")


def category_summary(expenses):
    """Calculate the spending total for each category."""
    if not expenses:
        print("No expenses recorded yet.")
        return

    totals = {}
    for expense in expenses:
        category = expense[1]
        amount = expense[2]
        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount

    print("\n--- Spending by Category ---")
    for category, amount in totals.items():
        print(f"{category}: Rs. {amount:.2f}")


def delete_expense(expenses):
    """Remove one expense and rewrite the remaining lines."""
    if not expenses:
        print("No expenses to delete.")
        return

    view_expenses(expenses)

    try:
        number = int(input("Enter the expense number to delete: "))
    except ValueError:
        print("Please enter a valid whole number.")
        return

    if number < 1 or number > len(expenses):
        print("That expense number does not exist.")
        return

    expenses.pop(number - 1)

    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for expense in expenses:
            expense_date, category, amount, description = expense
            file.write(f"{expense_date}|{category}|{amount:.2f}|{description}\n")

    print("Expense deleted successfully!")


def main():
    """Show the menu until the user chooses to exit."""
    while True:
        print("\n===== SIMPLE EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total Spending")
        print("4. Show Category Summary")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses(load_expenses())
        elif choice == "3":
            show_total(load_expenses())
        elif choice == "4":
            category_summary(load_expenses())
        elif choice == "5":
            delete_expense(load_expenses())
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-6.")


if __name__ == "__main__":
    main()
