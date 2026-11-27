#print("=============================")
#print("personal finance tracker")
#print("==============================")

#print("Welcome to your finance tracker!")

#user information
#name = "asma"
#financial information
#income = 30000
#expenses = 20000
#calculate remaining balance
#balance = income - expenses
#print(f"Name:",name)
#print(f"Income:",income)
#print(f"Expenses:",expenses)
#print(f"Remaining Balance:",balance)
#transaction information
#transaction_name = "Lunch"
#amount = 600.0
#category ="food"
#is_expense = True
#print(f"Transaction:",transaction_name)
#print(f"Amount:",amount)
#print(f"Category:",category)
#print(f"Is this expenses:",is_expense)
#print(type(amount))

#print("\n--- PERSONAL FINANCE TRACKER ---")
print("=============================")
print("personal finance tracker")
print("==============================")

print("Welcome to your finance tracker!")

user_name = input("Enter your name: ")
income = float(input("Enter your monthly income: "))
#expenses = float(input("Enter your total expenses: "))

#collect multiple expenses
total_expenses = 0

number_of_expenses = int(input("How many expenses do you want to enter? "))

count = 1

while count <= number_of_expenses:
    expense = float(input("Enter expense amount: "))
    total_expenses = total_expenses + expense
    count = count + 1

#calculate balance
balance = income - total_expenses

#display financial
print(f"Income: KSh", income)
print(f"Total expenses: KSh", total_expenses)
print(f"Remaining balance: KSh", balance)

balance = income - total_expenses

#print("\n -- FINANCIAL SUMMARY --")

#print("Name:", user_name)
#print("Income: KSh", income)
#print("Expenses: KSh", expenses)
#print("Remaining balance: KSh", balance)

if total_expenses > income:
    print("Warning! You are overspending")
elif total_expenses == income:
    print("You are spending your income")
else:
    print("You have money remaining")

    
