from database import connection
#add new transaction
def add_transaction(transaction_type, catagory, description, amount):

    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO transactions (type, category, description, amount)VALUES(?, ?, ?, ?)

 """,
(transaction_type, catagory, description, amount))
    
    connection.commit()

    print("Transaction saved successfully!")

#add_transaction("Expenses", "Food","Bought lunch", 500)

#get all
def get_transactions():
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM transactions")
    transactions = cursor.fetchall()
    return transactions
#update
def update_transaction(transaction_id, amount):
    cursor = connection.cursor()
    cursor.execute("""
        UPDATE transactions
        SET amount = ?
        WHERE id = ?
    """,
(amount, transaction_id))
    connection.commit()
    print("Transaction updated successfully!")
#get_transactions()

#delet an existing transaction
def delete_transaction(transaction_id):
    cursor = connection.cursor()
    cursor.execute(
       "DELETE FROM transactions WHERE id = ?",
        (transaction_id,)
    )
    connection.commit()
    print("Transaction deleted successfully!")
#delete_transaction()


