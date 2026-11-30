# MONEYMINDS
# Student Expense Tracker

expenses = []

budget = 5000


def add_expense():
    print("\n--- Add Expense ---")

    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food/Travel/Shopping/Other): ")

    expense = [name, amount, category]

    expenses.append(expense)

    print("Expense added successfully!")


def view_expenses():
    print("\n--- All Expenses ---")

    if len(expenses) == 0:
        print("No expenses found.")

    else:
        for expense in expenses:
            print("Name:", expense[0])
            print("Amount: Rs.", expense[1])
            print("Category:", expense[2])
            print("-------------------")


def total_expenses():
    total = 0

    for expense in expenses:
        total = total + expense[1]

    print("\nTotal Spending: Rs.", total)


def category_summary():
    food = 0
    travel = 0
    shopping = 0
    other = 0

    for expense in expenses:

        if expense[2].lower() == "food":
            food = food + expense[1]

        elif expense[2].lower() == "travel":
            travel = travel + expense[1]

        elif expense[2].lower() == "shopping":
            shopping = shopping + expense[1]

        else:
            other = other + expense[1]

    print("\n--- Category Summary ---")
    print("Food: Rs.", food)
    print("Travel: Rs.", travel)
    print("Shopping: Rs.", shopping)
    print("Other: Rs.", other)


def check_budget():
    total = 0

    for expense in expenses:
        total = total + expense[1]

    print("\nMonthly Budget: Rs.", budget)
    print("Total Spending: Rs.", total)

    if total > budget:
        print("Warning! Budget exceeded.")

    else:
        print("You are within your budget.")
        print("Remaining Budget: Rs.", budget - total)


# Main Program

while True:

    print("\n==============================")
    print("       MONEYMINDS")
    print("  STUDENT EXPENSE TRACKER")
    print("==============================")

    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Calculate Total Spending")
    print("4. Category-wise Summary")
    print("5. Check Monthly Budget")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        category_summary()

    elif choice == "5":
        check_budget()

    elif choice == "6":
        print("Thank you for using MoneyMinds!")
        break

    else:
        print("Invalid choice! Please try again.")
