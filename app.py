import streamlit as st

from transactions import add_transaction, get_transactions, update_transaction, delete_transaction


st.title("Personal Finance Tracker")

st.write("Welcome to my Personal Finance Tracker!")
st.caption("Track your income, expenses and financial balance.")
st.divider()


# DASHBOARD SUMMARY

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

col1.metric("Total Income", f"KSh {total_income:,.2f}")
col2.metric("Total Expenses", f"KSh {total_expenses:,.2f}")
col3.metric("Remaining Balance", f"KSh {balance:,.2f}")

st.divider()


# MENU

st.sidebar.title("Menu")

page = st.sidebar.selectbox(
    "Choose an option",
    [
        "Add Income",
        "Add Expense",
        "Transaction History",
        "Financial Summary",
        "Update Transaction",
        "Delete Transaction"
    ]
)


# ADD INCOME

if page == "Add Income":

    st.header("Add Income")

    category = st.selectbox(
        "Income source",
        ["Salary", "Business", "Allowance", "Gift", "Scholarship", "Other"]
    )

    if category == "Other":
        description = st.text_input("Describe your income")
    else:
        description = category

    amount = st.number_input("Enter amount", min_value=0.0)

    if st.button("Save Income"):

        if amount > 0 and description != "":

            add_transaction("Income", category, description, amount)

            st.success(
                f"Your income of KSh {amount:,.2f} from {description} has been saved!"
            )

        else:
            st.warning("Please enter an amount greater than zero.")


# ADD EXPENSE

elif page == "Add Expense":

    st.header("Add Expense")

    category = st.selectbox(
        "Select category",
        ["Food", "Transport", "Shopping", "Rent", "Bills", "Entertainment", "Other"]
    )
    if category == "Other":
             description = st.text_input("Describe your income")
    else:
             description = category
   # description = st.text_input("Enter description")
    amount = st.number_input("Enter expense amount", min_value=0.0)

    if st.button("Save Expense"):

        if description != "" and amount > 0:

            add_transaction("Expense", category, description, amount)

            st.success("Expense saved successfully!")

        else:
            st.warning("Please enter a description and an amount greater than zero.")


# TRANSACTION HISTORY

elif page == "Transaction History":

    st.header("Transaction History")

    transactions = get_transactions()

    transaction_data = []

    for transaction in transactions:

        transaction_dict = {
            "ID": transaction[0],
            "Type": transaction[1],
            "Category": transaction[2],
            "Description": transaction[3],
            "Amount": transaction[4]
        }

        transaction_data.append(transaction_dict)

    if transaction_data:
        st.dataframe(transaction_data, use_container_width=True)
    else:
        st.info("No transactions have been recorded yet.")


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

    st.write("Total Income:", f"KSh {total_income:,.2f}")
    st.write("Total Expenses:", f"KSh {total_expenses:,.2f}")
    st.write("Remaining Balance:", f"KSh {balance:,.2f}")


# UPDATE TRANSACTION

elif page == "Update Transaction":

    st.header("Update Transaction")

    transaction_id = st.number_input(
        "Enter transaction ID",
        min_value=1,
        step=1
    )

    amount = st.number_input("Enter new amount", min_value=0.0)

    if st.button("Update"):

        if amount > 0:

            update_transaction(transaction_id, amount)

            st.success("Transaction updated successfully!")

        else:
            st.warning("Enter an amount greater than zero.")


# DELETE TRANSACTION

elif page == "Delete Transaction":

    st.header("Delete Transaction")

    transaction_id = st.number_input(
        "Enter transaction ID",
        min_value=1,
        step=1
    )

    if st.button("Delete"):

        delete_transaction(transaction_id)

        st.success("Transaction deleted successfully!")