import streamlit as st

from transactions import add_transaction, get_transactions, update_transaction, delete_transaction

st.title("Personal Finance Tracker")

st.write("Welcome to my Personal Finance Tracker!")
st.caption("Track your income , expenses and financial balance.")
st.divider()
transactions = get_transactions()

total_income = 0
total_expenses = 0

for transaction in transactions:

    if transaction[1] == "Income":
        total_income = total_income + transaction[4]

    elif transaction[1] == "Expense":
        total_expenses = total_expenses + transaction[4]

balance = total_income - total_expenses

col1, col2, col3 = st.columns(3)

col1.metric("Total Income", total_income)
col2.metric("Total Expenses", total_expenses)
col3.metric("Remaining Balance", balance)
st.divider()
st.sidebar.title("Menu")

page = st.sidebar.selectbox(
    "Choose an option",
    ["Add Income", "Add Expense", "Transaction History", "Financial Summary", "Update Transaction", "Delete Transaction"]
)

# ADD INCOME
if page == "Add Income":

    st.header("Add Income")

    category = st.selectbox(
        "Income source",
         ["Salary", "Business", "Allowance","Gift","Scholarship","Other"]
    )
    amount = st.number_input("Enter amount")

    if st.button("Save Income"):

        if category != "" and  amount > 0:

            add_transaction("Income", category,category, amount)

            st.success("Income saved successfully!")

        else:
            st.write("Please fill in all fields.")

# ADD EXPENSE
elif page == "Add Expense":

    st.header("Add Expense")

    category = st.selectbox(
        "Select category",
        ["Food", "Transport", "Shopping", "Rent", "Bills", "Entertainment", "Other"]
    )

    description = st.text_input("Enter description")
    amount = st.number_input("Enter expense amount")

    if st.button("Save Expense"):

        if description != "" and amount > 0:

            add_transaction("Expense", category, description, amount)

            st.success("Expense saved successfully!")

        else:
            st.write("Please enter a description and amount.")

# TRANSACTION HISTORY
elif page == "Transaction History":

    st.header("Transaction History")

    transactions = get_transactions()

    for transaction in transactions:

        st.write("ID:", transaction[0])
        st.write("Type:", transaction[1])
        st.write("Category:", transaction[2])
        st.write("Description:", transaction[3])
        st.write("Amount:", transaction[4])

        st.write("--------------------")

# FINANCIAL SUMMARY
elif page == "Financial Summary":

    st.header("Financial Summary")

    transactions = get_transactions()

    total_income = 0
    total_expenses = 0

    for transaction in transactions:

        if transaction[1] == "Income":
            total_income = total_income + transaction[4]

        elif transaction[1] == "Expense":
            total_expenses = total_expenses + transaction[4]

    balance = total_income - total_expenses

    st.write("Total Income:", total_income)
    st.write("Total Expenses:", total_expenses)
    st.write("Remaining Balance:", balance)

elif page == "Update Transaction":

        st.header("Update Transaction")

        transaction_id = st.number_input("Enter transaction ID", min_value=1)
        amount = st.number_input("Enter new amount", min_value=0.0)

        if st.button("Update"):
            if amount > 0:
                update_transaction(transaction_id, amount)
                st.success("Transaction updated successfully!")
            else:
                st.write("Enter an amount greater than zero.")

elif page == "Delete Transaction":

        st.header("Delete Transaction")

        transaction_id = st.number_input("Enter transaction ID", min_value=1)

        if st.button("Delete"):
            delete_transaction(transaction_id)
            st.success("Transaction deleted successfully!")