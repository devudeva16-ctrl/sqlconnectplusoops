import mysql.connector

def connect_to_mysql():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='Mybro@1989'
    )

# creating database
def create_database():
    dbobj = connect_to_mysql()
    dbcursor = dbobj.cursor()
    dbcursor.execute("CREATE DATABASE IF NOT EXISTS AugustDemo25")
    print("Database created or already exists.")
    dbobj.close()

# connecting the database
def connect_to_database():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='Mybro@1989',
        database='AugustDemo25'
    )

# creating table
def create_table():
    dbobj = connect_to_database()
    dbcursor = dbobj.cursor()
    dbcursor.execute("""
        CREATE TABLE IF NOT EXISTS testing (
            test_id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(20),
            address VARCHAR(30)
        )
    """)
    dbobj.commit()
    print("Table 'testing' created.")
    dbobj.close()

# inserting data
def insert_data():
    dbobj = connect_to_database()
    dbcursor = dbobj.cursor()
    name = input("Enter the name: ")
    address = input("Enter the address: ")
    insertQuery = 'INSERT INTO testing(name, address) VALUES (%s, %s)'
    values = (name, address)
    dbcursor.execute(insertQuery, values)
    dbobj.commit()
    print(dbcursor.rowcount, 'record inserted')
    dbobj.close()

# updating data
def update_data():
    dbobj = connect_to_database()
    dbcursor = dbobj.cursor()
    name = input("Enter the name to update: ")
    new_address = input("Enter the new address: ")
    updateQuery = "UPDATE testing SET address=%s WHERE name=%s"
    values = (new_address, name)
    dbcursor.execute(updateQuery, values)
    dbobj.commit()
    print(dbcursor.rowcount, 'record updated')
    dbobj.close()

# deleting data
def delete_data():
    dbobj = connect_to_database()
    dbcursor = dbobj.cursor()
    name = input("Enter the name to delete: ")
    deleteQuery = "DELETE FROM testing WHERE name=%s"
    value = (name,)
    dbcursor.execute(deleteQuery, value)
    dbobj.commit()
    print(dbcursor.rowcount, 'record deleted')
    dbobj.close()

# displaying all data
def display_all_data():
    dbobj = connect_to_database()
    dbcursor = dbobj.cursor()
    selectQuery = "SELECT * FROM testing"
    dbcursor.execute(selectQuery)
    queryResult = dbcursor.fetchall()
    print("\nAll Records:")
    if queryResult:
        for record in queryResult:
            print(record)
    else:
        print("No records found.")
    dbobj.close()

# displaying particular data
def display_particular_data():
    dbobj = connect_to_database()
    dbcursor = dbobj.cursor()
    name = input("Enter name to search: ")
    selectQuery = "SELECT * FROM testing WHERE name=%s"
    value = (name,)
    dbcursor.execute(selectQuery, value)
    record = dbcursor.fetchone()
    if record:
        print("Record found:", record)
    else:
        print("No record found for that name.")
    dbobj.close()

# menu-driven part
if __name__ == "__main__":
    create_database()
    create_table()

    while True:
        print("\n===== MENU =====")
        print("1. Insert Data")
        print("2. Update Data")
        print("3. Delete Data")
        print("4. Display All Data")
        print("5. Display Particular Data")
        print("6. Exit")

        choice = input("Enter your choice (1–6): ")

        if choice == "1":
            insert_data()
        elif choice == "2":
            update_data()
        elif choice == "3":
            delete_data()
        elif choice == "4":
            display_all_data()
        elif choice == "5":
            display_particular_data()
        elif choice == "6":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 6.")
