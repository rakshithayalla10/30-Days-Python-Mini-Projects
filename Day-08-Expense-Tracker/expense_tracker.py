
# Day 8 - Expense Tracker

expenses = []

def add_expense():
    amount = float(input("Enter expense amount: "))
    category = input("Enter expense category: ")
    description = input("Enter description: ")

    expense = {
        "amount": amount,
        "category": category,
        "description": description
    }

    expenses.append(expense)
    print("Expense added successfully!")


def view_expenses():
    if not expenses:
        print("No expenses recorded.")
    else:
        print("\n----- Expense Details -----")

        for i, expense in enumerate(expenses, start=1):
            print(f"{i}. Amount: Rs.{expense['amount']}")
            print("   Category:", expense["category"])
            print("   Description:", expense["description"])


def total_expenses():
    total = sum(expense["amount"] for expense in expenses)
    print("Total Expenses: Rs.", total)


while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice! Try again.")
