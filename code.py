FILE_NAME = "expenses.txt"

expenses = []
budgets = {}

categories = [
    "Food",
    "Travel",
    "Education",
    "Shopping",
    "Bills",
    "Health",
    "Other"
]



def is_leap_year(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False


def is_valid_date(date):
    parts = date.split("-")

    if len(parts) != 3:
        return False

    try:
        day = int(parts[0])
        month = int(parts[1])
        year = int(parts[2])
    except ValueError:
        return False

    if month < 1 or month > 12:
        return False

    days_in_month = [31, 28, 31, 30, 31, 30,
                     31, 31, 30, 31, 30, 31]

    if month == 2 and is_leap_year(year):
        max_days = 29
    else:
        max_days = days_in_month[month - 1]

    if day < 1 or day > max_days:
        return False

    return True


def get_valid_date():
    while True:
        date = input("Enter date (DD-MM-YYYY): ").strip()

        if is_valid_date(date):
            return date
        else:
            print("Invalid date! Please enter a valid date.")



def get_valid_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than 0.")
            else:
                return amount

        except ValueError:
            print("Invalid amount! Please enter a number.")



def load_expenses():
    expenses.clear()

    try:
        with open(FILE_NAME, "r") as file:

            for line in file:
                line = line.strip()

                if line == "":
                    continue

                parts = line.split("|")

                if len(parts) == 5:
                    expense = {
                        "id": parts[0],
                        "date": parts[1],
                        "category": parts[2],
                        "description": parts[3],
                        "amount": float(parts[4])
                    }

                    expenses.append(expense)

        print("Expenses loaded successfully.")

    except FileNotFoundError:
        print("No previous expense file found.")
        print("Starting with an empty expense list.")

    except ValueError:
        print("Some data in the file is invalid.")


def save_expenses():
    with open(FILE_NAME, "w") as file:

        for expense in expenses:
            file.write(
                expense["id"] + "|" +
                expense["date"] + "|" +
                expense["category"] + "|" +
                expense["description"] + "|" +
                str(expense["amount"]) + "\n"
            )



def generate_expense_id():

    highest_number = 0

    for expense in expenses:

        expense_id = expense["id"]

        if expense_id.startswith("E"):
            try:
                number = int(expense_id[1:])

                if number > highest_number:
                    highest_number = number

            except ValueError:
                pass

    return "E" + str(highest_number + 1).zfill(3)


def add_expense():

    print("\n========== ADD EXPENSE ==========")

    expense_id = generate_expense_id()

    print("Generated Expense ID:", expense_id)

    date = get_valid_date()

    print("\nSuggested Categories:")
    print("Food | Travel | Education | Shopping | Bills | Health | Other")

    category = input("Enter category: ").strip()

    while category == "":
        print("Category cannot be empty.")
        category = input("Enter category: ").strip()

    description = input("Enter description: ").strip()

    while description == "":
        print("Description cannot be empty.")
        description = input("Enter description: ").strip()

    amount = get_valid_amount()

    expense = {
        "id": expense_id,
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    expenses.append(expense)

    save_expenses()

    print("\nExpense added successfully!")
    print("Expense ID:", expense_id)



def view_expenses():

    print("\n========== ALL EXPENSES ==========")

    if len(expenses) == 0:
        print("No expenses found.")
        return

    print("-" * 80)

    print(
        f"{'ID':<8}"
        f"{'Date':<15}"
        f"{'Category':<15}"
        f"{'Description':<20}"
        f"{'Amount':>10}"
    )

    print("-" * 80)

    for expense in expenses:

        print(
            f"{expense['id']:<8}"
            f"{expense['date']:<15}"
            f"{expense['category']:<15}"
            f"{expense['description']:<20}"
            f"{expense['amount']:>10.2f}"
        )

    print("-" * 80)



def search_expenses():

    print("\n========== SEARCH EXPENSES ==========")

    if len(expenses) == 0:
        print("No expenses found.")
        return

    print("1. Search by Date")
    print("2. Search by Category")

    choice = input("Enter your choice: ").strip()

    if choice == "1":

        date = input("Enter date (DD-MM-YYYY): ").strip()

        found = False

        for expense in expenses:

            if expense["date"] == date:
                print(
                    expense["id"],
                    expense["date"],
                    expense["category"],
                    expense["description"],
                    expense["amount"]
                )

                found = True

        if not found:
            print("No expenses found for this date.")

    elif choice == "2":

        category = input("Enter category: ").strip().lower()

        found = False

        for expense in expenses:

            if expense["category"].lower() == category:

                print(
                    expense["id"],
                    expense["date"],
                    expense["category"],
                    expense["description"],
                    expense["amount"]
                )

                found = True

        if not found:
            print("No expenses found for this category.")

    else:
        print("Invalid choice.")



def find_expense(expense_id):

    for expense in expenses:

        if expense["id"].lower() == expense_id.lower():
            return expense

    return None



def edit_expense():

    print("\n========== EDIT EXPENSE ==========")

    expense_id = input("Enter Expense ID: ").strip()

    expense = find_expense(expense_id)

    if expense is None:
        print("Expense not found.")
        return

    print("Leave blank if you don't want to change a field.")

    new_date = input(
        f"Enter new date [{expense['date']}]: "
    ).strip()

    if new_date != "":
        if is_valid_date(new_date):
            expense["date"] = new_date
        else:
            print("Invalid date. Old date kept.")

    new_category = input(
        f"Enter new category [{expense['category']}]: "
    ).strip()

    if new_category != "":
        expense["category"] = new_category

    new_description = input(
        f"Enter new description [{expense['description']}]: "
    ).strip()

    if new_description != "":
        expense["description"] = new_description

    new_amount = input(
        f"Enter new amount [{expense['amount']}]: "
    ).strip()

    if new_amount != "":

        try:
            amount = float(new_amount)

            if amount > 0:
                expense["amount"] = amount
            else:
                print("Amount must be greater than 0. Old amount kept.")

        except ValueError:
            print("Invalid amount. Old amount kept.")

    save_expenses()

    print("Expense updated successfully!")



def delete_expense():

    print("\n========== DELETE EXPENSE ==========")

    expense_id = input("Enter Expense ID: ").strip()

    expense = find_expense(expense_id)

    if expense is None:
        print("Expense not found.")
        return

    print("\nExpense Details:")
    print("ID:", expense["id"])
    print("Date:", expense["date"])
    print("Category:", expense["category"])
    print("Description:", expense["description"])
    print("Amount:", expense["amount"])

    confirmation = input(
        "\nAre you sure you want to delete this? (Y/N): "
    ).strip().lower()

    if confirmation == "y":

        expenses.remove(expense)

        save_expenses()

        print("Expense deleted successfully.")

    else:
        print("Delete cancelled.")



def total_spending():

    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total



def category_summary():

    print("\n========== CATEGORY SUMMARY ==========")

    if len(expenses) == 0:
        print("No expenses found.")
        return

    category_totals = {}

    for expense in expenses:

        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    for category in category_totals:

        print(
            f"{category:<15} Rs. {category_totals[category]:.2f}"
        )

    print("-" * 35)
    print(f"Total Spending: Rs. {total_spending():.2f}")



def monthly_summary():

    print("\n========== MONTHLY SUMMARY ==========")

    month = input("Enter month (MM): ").strip()
    year = input("Enter year (YYYY): ").strip()

    try:
        month_number = int(month)
        year_number = int(year)

        if month_number < 1 or month_number > 12:
            print("Invalid month.")
            return

    except ValueError:
        print("Month and year must be numbers.")
        return

    total = 0

    for expense in expenses:

        parts = expense["date"].split("-")

        expense_month = int(parts[1])
        expense_year = int(parts[2])

        if expense_month == month_number and expense_year == year_number:
            total += expense["amount"]

    print(
        f"\nTotal spending for {month_number:02d}-{year_number}: "
        f"Rs. {total:.2f}"
    )



def show_highest_expense():

    if len(expenses) == 0:
        print("No expenses found.")
        return

    highest = expenses[0]

    for expense in expenses:

        if expense["amount"] > highest["amount"]:
            highest = expense

    print("\n========== HIGHEST EXPENSE ==========")
    print("ID:", highest["id"])
    print("Date:", highest["date"])
    print("Category:", highest["category"])
    print("Description:", highest["description"])
    print("Amount: Rs.", f"{highest['amount']:.2f}")



def most_used_category():

    if len(expenses) == 0:
        print("No expenses found.")
        return

    category_count = {}

    for expense in expenses:

        category = expense["category"]

        if category in category_count:
            category_count[category] += 1
        else:
            category_count[category] = 1

    most_used = None
    highest_count = 0

    for category in category_count:

        if category_count[category] > highest_count:
            highest_count = category_count[category]
            most_used = category

    print("\n========== MOST USED CATEGORY ==========")
    print("Category:", most_used)
    print("Number of expenses:", highest_count)



def budget_status():

    print("\n========== BUDGET STATUS ==========")

    month = input("Enter month (MM): ").strip()
    year = input("Enter year (YYYY): ").strip()

    try:
        month_number = int(month)
        year_number = int(year)

        if month_number < 1 or month_number > 12:
            print("Invalid month.")
            return

    except ValueError:
        print("Month and year must be numbers.")
        return

    budget_input = input("Enter monthly budget: ")

    try:
        budget = float(budget_input)

        if budget <= 0:
            print("Budget must be greater than 0.")
            return

    except ValueError:
        print("Invalid budget.")
        return

    total = 0

    for expense in expenses:

        parts = expense["date"].split("-")

        expense_month = int(parts[1])
        expense_year = int(parts[2])

        if expense_month == month_number and expense_year == year_number:
            total += expense["amount"]

    print("\nMonth:", f"{month_number:02d}-{year_number}")
    print("Budget: Rs.", f"{budget:.2f}")
    print("Total spent: Rs.", f"{total:.2f}")

    if total <= budget:

        remaining = budget - total

        print("Remaining: Rs.", f"{remaining:.2f}")
        print("Status: Within budget")

    else:

        overspending = total - budget

        print("Overspending: Rs.", f"{overspending:.2f}")
        print("Status: Over budget")



def show_summary():

    print("\n========== EXPENSE SUMMARY ==========")

    print(
        "Total Spending: Rs.",
        f"{total_spending():.2f}"
    )

    show_highest_expense()
    most_used_category()



def main():

    load_expenses()

    while True:

        print("\n")
        print("========== PERSONAL EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search Expenses")
        print("4. Edit Expense")
        print("5. Delete Expense")
        print("6. Category Summary")
        print("7. Monthly Summary")
        print("8. Budget Status")
        print("9. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            search_expenses()

        elif choice == "4":
            edit_expense()

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            category_summary()

        elif choice == "7":
            monthly_summary()

        elif choice == "8":
            budget_status()

        elif choice == "9":
            save_expenses()
            print("Data saved successfully.")
            print("Thank you for using Personal Expense Tracker!")
            break

        else:
            print("Invalid choice! Please enter 1-9.")


if __name__ == "__main__":
    main()