import mysql.connector
import re
import datetime
from tabulate import tabulate

# Database connection setup with auto-creation
def connect_database():
    try:
        # First, connect without a database to ensure we can create it if missing
        temp_conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='Mybro@1989'
        )
        temp_cursor = temp_conn.cursor()
        temp_cursor.execute("CREATE DATABASE IF NOT EXISTS LoginInfo25")
        temp_conn.commit()
        temp_conn.close()

        # Now connect to the created database
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='Mybro@1989',
            database='LoginInfo25'
        )
        return conn
    except mysql.connector.Error as err:
        print(f"❌ Database connection failed: {err}")
        exit()

# ✅ Connect to database
databaseobj = connect_database()
cursor = databaseobj.cursor()

# ✅ Create required tables if not exist
cursor.execute("""
    CREATE TABLE IF NOT EXISTS LoginInfoTable(
        user_id VARCHAR(50) PRIMARY KEY,
        password VARCHAR(50),
        first_name VARCHAR(50),
        last_name VARCHAR(50)
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS BlogTable(
        Blog_id INT AUTO_INCREMENT PRIMARY KEY,
        Title VARCHAR(50),
        Description VARCHAR(255),
        Time_and_Date VARCHAR(50),
        user_id VARCHAR(50),
        FOREIGN KEY(user_id) REFERENCES LoginInfoTable(user_id)
    )
""")

databaseobj.commit()

# =============== BLOG FUNCTIONS ==================

def viewlist():
    cursor.execute("SELECT * FROM BlogTable")
    rows = cursor.fetchall()
    if rows:
        print(tabulate(rows, headers=["Blog_id", "Title", "Description", "Date_and_time", "User_id"], tablefmt="grid"))
    else:
        print("No posts available.")


def create():
    while True:
        title = input("Enter your blog title: ").strip()
        if title:
            break
        print("Title cannot be empty.")

    while True:
        description = input("Enter the description: ").strip()
        if description:
            break
        print("Description cannot be empty.")

    time_and_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    query = """INSERT INTO BlogTable (Title, Description, Time_and_Date, user_id)
               VALUES (%s, %s, %s, %s)"""
    cursor.execute(query, (title, description, time_and_date, userid))
    databaseobj.commit()
    print("New post added successfully!")


def update_title(blog_id):
    while True:
        new_title = input("Enter new title: ").strip()
        if not new_title:
            print("Title cannot be empty.")
            continue
        time_and_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute("UPDATE BlogTable SET Title=%s, Time_and_Date=%s WHERE Blog_id=%s",
                       (new_title, time_and_date, blog_id))
        databaseobj.commit()
        print("Title updated successfully.")
        break


def update_description(blog_id):
    while True:
        new_descri = input("Enter new description: ").strip()
        if not new_descri:
            print("Description cannot be empty.")
            continue
        time_and_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute("UPDATE BlogTable SET Description=%s, Time_and_Date=%s WHERE Blog_id=%s",
                       (new_descri, time_and_date, blog_id))
        databaseobj.commit()
        print("Description updated successfully.")
        break


def update():
    global userid
    cursor.execute("SELECT Blog_id, Title, Description, Time_and_Date FROM BlogTable WHERE user_id=%s", (userid,))
    rows = cursor.fetchall()
    if not rows:
        print("📭 No posts to update.")
        return

    print(tabulate(rows, headers=["Blog_id", "Title", "Description", "Date_and_Time"], tablefmt="grid"))
    blog_id = input("Enter Blog ID to edit: ").strip()

    cursor.execute("SELECT * FROM BlogTable WHERE Blog_id=%s AND user_id=%s", (blog_id, userid))
    result = cursor.fetchone()
    if not result:
        print("Invalid Blog ID.")
        return

    while True:
        print("""
        1. Edit Title
        2. Edit Description
        3. Go Back
        """)
        choice = input("Enter choice: ").strip()
        if choice == "1":
            update_title(blog_id)
        elif choice == "2":
            update_description(blog_id)
        elif choice == "3":
            break
        else:
            print("Invalid choice. Try again.")


def delete():
    global userid
    cursor.execute("SELECT Blog_id, Title, Description, Time_and_Date FROM BlogTable WHERE user_id=%s", (userid,))
    rows = cursor.fetchall()
    if not rows:
        print("No posts to delete.")
        return

    print(tabulate(rows, headers=["Blog_id", "Title", "Description", "Date_and_Time"], tablefmt="grid"))
    blog_id = input("Enter Blog ID to delete: ").strip()

    cursor.execute("SELECT * FROM BlogTable WHERE Blog_id=%s AND user_id=%s", (blog_id, userid))
    result = cursor.fetchone()

    if not result:
        print("Invalid Blog ID.")
        return

    confirm = input("Are you sure you want to delete this post? (y/n): ").lower()
    if confirm == "y":
        cursor.execute("DELETE FROM BlogTable WHERE Blog_id=%s", (blog_id,))
        databaseobj.commit()
        print("Post deleted successfully.")
    else:
        print("Deletion cancelled.")


# =============== LOGIN & REGISTER ===============

def optionpage():
    while True:
        print("""
        ---------------------------
               WELCOME USER
        ---------------------------
        1. View all
        2. Create post
        3. Update post
        4. Delete post
        5. Logout
        """)
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            viewlist()
        elif choice == "2":
            create()
        elif choice == "3":
            update()
        elif choice == "4":
            delete()
        elif choice == "5":
            print("👋 Logged out successfully.")
            break
        else:
            print("Invalid input.")


def register():
    global userid
    print("📝 Register your details here:")
    while True:
        first_name = input("Enter first name: ").strip()
        if re.fullmatch("[A-Za-z]{2,25}", first_name):
            break
        print("Invalid! Enter alphabets only (2–25 letters).")

    while True:
        last_name = input("Enter last name: ").strip()
        if re.fullmatch("[A-Za-z]{1,25}", last_name):
            break
        print("Invalid! Enter alphabets only (1–25 letters).")

    while True:
        userid = input("Create a user ID: ").strip()
        if " " in userid:
            print("User ID should not contain spaces.")
            continue
        if re.fullmatch(r'^[A-Za-z0-9]{6,16}$', userid):
            break
        print("User ID must be alphanumeric (6–16 characters).")

    while True:
        password = input("Create a password: ").strip()
        if " " in password:
            print("Password should not contain spaces.")
            continue
        if re.fullmatch(r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@#$%^&+!_]).{6,16}$', password):
            break
        print("Password must include uppercase, lowercase, number, special char, and 6–16 chars long.")

    try:
        cursor.execute("INSERT INTO LoginInfoTable (user_id, password, first_name, last_name) VALUES (%s, %s, %s, %s)",
                       (userid, password, first_name, last_name))
        databaseobj.commit()
        print("✅ Registered successfully!")
        optionpage()
    except mysql.connector.IntegrityError:
        print("❌ User ID already exists.")


def login_user():
    global userid
    userid = input("Enter user ID: ").strip()
    password = input("Enter password: ").strip()

    cursor.execute("SELECT * FROM LoginInfoTable WHERE user_id=%s AND password=%s", (userid, password))
    result = cursor.fetchone()

    if result:
        print("✅ Login successful!")
        optionpage()
    else:
        print("❌ Invalid user ID or password.")


# ================= MAIN MENU ===================

while True:
    print("""
    -----------------------------------------------
    |              WELCOME TO BLOG APP            |
    -----------------------------------------------
    1. Login
    2. Register
    3. Exit
    """)
    number = input("Enter your choice: ").strip()
    if number == "1":
        login_user()
    elif number == "2":
        register()
    elif number == "3":
        print("👋 Thanks for using Blog App! Goodbye.")
        break
    else:
        print("Invalid input. Try again.")
