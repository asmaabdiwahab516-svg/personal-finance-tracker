from transactions import add_transaction, get_transactions, update_transaction, delete_transaction
# PERSONAL FINANCE TRACKER

print("\n==========================================")
print("          PERSONAL FINANCE TRACKER")
print("==========================================")

# GET USER INFORMATION

name = input("Enter your name: ")
print(f"Welcome,{name}!")

#transactions = []

# FUNCTION TO GET A VALID AMOUNT

def get_amount(message):

    while True:

        try:
            amount = float(input(message))

            if amount < 0:
                print("Amount cannot be negative. Try again.")

            else:
                return amount

        except ValueError:
            print("Invalid input! Please enter a number.")

# 3. FUNCTION TO ADD INITIAL INCOME

#def add_initial_income():

    income = get_amount("Enter your monthly income (KSh): ")

    transaction = {
        "type": "Income",
        "category": "Monthly income",
        "amount": income
    }

    transactions.append(transaction)

# Get starting income
#add_initial_income()

def add_initial_income():

    income = get_amount("Enter your monthly income (KSh): ")
    if income == 0:
        print("Income must be greater than zero.")
        return          
    add_transaction(
        "Income",
        "Monthly income",
        "Initial monthly income",
        income
    )
    print("Initial income saved successfully!")

# CHECK IF INITIAL INCOME ALREADY EXISTS

existing_transactions = get_transactions()

initial_income_exists = False

for transaction in existing_transactions:

    if transaction[1] == "Income" and transaction[2] == "Monthly income":

        initial_income_exists = True

        break

if not initial_income_exists:

    add_initial_income()


# 4. FUNCTION TO ADD MORE INCOME
def add_income():

    amount = get_amount("Enter additional income (KSh): ")

    if amount == 0:
        print("Income must be greater than zero.")

    else:

        add_transaction(
            "Income",
            "Additional income",
            "Additional income",
            amount
        )

        print("Income added successfully!")



# 5. FUNCTION TO ADD EXPENSE

def add_expense():

    print("Select expense category:")
    print("1. Food")
    print("2. Transport")
    print("3. Shopping")
    print("4. Rent")
    print("5. Bills")
    print("6. Entertainment")
    print("7. Other")

    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        category = "Food"
    elif choice == "2":
        category = "Transport"
    elif choice == "3":
        category = "Shopping"
    elif choice == "4":
        category = "Rent"
    elif choice == "5":
        category = "Bills"
    elif choice == "6":
        category = "Entertainment"
    elif choice == "7":
        category = "Other"
    else:
        print("Invalid category choice.")
        return

    description = input("Enter expense description: ").strip()

    amount = get_amount("Enter expense amount (KSh): ")

    if amount == 0:
        print("Expense must be greater than zero.")
        return

    add_transaction(

        "Expense",

        category,

        description,

        amount

    )

    print("Expense added successfully!")

# 6. FUNCTION TO CALCULATE TOTAL INCOME
def calculate_total_income():

    total_income = 0

    transactions = get_transactions()

    for transaction in transactions:

        if transaction[1] == "Income":

            total_income = total_income + transaction[4]

    return total_income

# 7. FUNCTION TO CALCULATE TOTAL EXPENSES

def calculate_total_expenses():

    total_expenses = 0

    transactions = get_transactions()

    for transaction in transactions:

        if transaction[1] == "Expense":

            total_expenses = total_expenses + transaction[4]

    return total_expenses


# 8. FUNCTION TO CALCULATE BALANCE

def calculate_balance():

    total_income = calculate_total_income()

    total_expenses = calculate_total_expenses()

    balance = total_income - total_expenses

    return balance

# 9. FUNCTION TO VIEW TRANSACTION HISTORY

def view_transactions():
    
    print("\n==========================================")
    print("             TRANSACTION HISTORY   ")
    print("==========================================")
    transactions = get_transactions()

    if len(transactions) == 0:

        print("No transactions recorded yet.")

    else:

        for transaction in transactions:

            print("\nTransaction ID:", transaction[0])

            print("Type:", transaction[1])

            print("Category:", transaction[2])

            print("Description:", transaction[3])

            print("Amount: KSh", transaction[4])

            print("------------------------------------------")
#  FUNCTION TO UPDATE A TRANSACTION


def update_existing_transaction():

    view_transactions()

    transaction_id = int(input("Enter the transaction ID to update: "))

    new_amount = get_amount("Enter the new amount (KSh): ")

    update_transaction(transaction_id, new_amount)

#  FUNCTION TO DELETE A TRANSACTION

def delete_existing_transaction():

    view_transactions()

    transaction_id = int(input("Enter the transaction ID to delete: "))

    delete_transaction(transaction_id)

# 10. FUNCTION TO VIEW SPENDING BY CATEGORY

def spending_by_category():

    category_totals = {}

    transactions = get_transactions()

    for transaction in transactions:

        if transaction[1] == "Expense":

            category = transaction[2]

            amount = transaction[4]

            if category in category_totals:

                category_totals[category] = category_totals[category] + amount

            else:

                category_totals[category] = amount

    print("\n========== SPENDING BY CATEGORY ==========")

    if len(category_totals) == 0:

        print("No expenses recorded yet.")

    else:

        for category, amount in category_totals.items():

            print(category, ": KSh", amount)

    print("==========================================")

# 11. FUNCTION TO FIND HIGHEST AND LOWEST EXPENSE

def expense_analysis():

    expenses = []

    transactions = get_transactions()

    for transaction in transactions:

        if transaction[1] == "Expense":

            expenses.append(transaction)

    print("\n========== EXPENSE ANALYSIS ==========")

    if len(expenses) == 0:

        print("No expenses available for analysis.")

    else:

        highest = expenses[0]
        lowest = expenses[0]

        for expense in expenses:

            if expense[4] > highest[4]:

                highest = expense

            if expense[4] < lowest[4]:

                lowest = expense

        print("Highest expense:", highest[2])
        print("Amount: KSh", highest[4])

        print("\nLowest expense:", lowest[2])
        print("Amount: KSh", lowest[4])

    print("======================================")

# 12. FUNCTION TO DISPLAY FINANCIAL SUMMARY


def financial_summary():

    total_income = calculate_total_income()

    total_expenses = calculate_total_expenses()

    balance = calculate_balance()

    print("\n==========================================")
    print("              FINANCIAL SUMMARY")
    print("==========================================")

    print("Name:", name)
    print("Total income: KSh", total_income)
    print("Total expenses: KSh", total_expenses)
    print("Remaining balance: KSh", balance)

    if total_income > 0:

        percentage = (total_expenses / total_income) * 100

        print("Percentage spent:", round(percentage, 2), "%")

    if balance < 0:

        print("\nWarning! You are overspending.")

    elif balance == 0:

        print("\nYou have spent all your income.")

    else:

        print("\nGood job! You have money remaining.")

    print("==========================================")

# 13. MAIN MENU

while True:

    print("\n============== MAIN MENU ==============")

    print("1. Add income")
    print("2. Add expense")
    print("3. View transaction history")
    print("4. View financial summary")
    print("5. Spending by category")
    print("6. Highest and lowest expense")
    print("7. Update transaction")
    print("8. Delete transaction")
    print("9. Exit")
    

    print("=======================================")

    choice = input("Choose an option (1-9): ")

    if choice == "1":

        add_income()

    elif choice == "2":

        add_expense()

    elif choice == "3":

        view_transactions()

    elif choice == "4":

        financial_summary()

    elif choice == "5":

        spending_by_category()

    elif choice == "6":

        expense_analysis()

    elif choice == "7":

        update_existing_transaction()

    elif choice == "8":
        delete_existing_transaction()

    elif choice == "9":
        print("\n Thank you for using your Personal Finance Tracker!")
        break

    else:

        print("Invalid choice. Please choose between 1 and 7.")



    
