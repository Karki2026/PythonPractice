
# Store all expenses
expenses = []


# Function 1: Add Expense
def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: $"))
    category = input("Enter category: ")

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print("\nExpense added successfully.")


# Function 2: View Expenses
def view_expenses():

    # Check if expenses list is empty
    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n===== YOUR EXPENSES =====")

    # Loop through every expense
    for expense in expenses:

        print("\nName:", expense["name"])
        print("Amount: $", expense["amount"])
        print("Category:", expense["category"])
        print("------------------------")


# Function 3: Calculate Total Expenses
def total_expenses():

    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("\nTotal Expenses: $", total)


# Main Menu
while True:

    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        print("\nThank you for using Expense Tracker!")
        break

    else:
        print("\nInvalid option. Please try again.")
