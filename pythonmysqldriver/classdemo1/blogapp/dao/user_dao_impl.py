#dao stands dor data access object
#its a folder or layer in our project that contains python classes or files 
#responsible for talking to the database
#that means fetching inserting,updating or deleting data

from db.dbconnection import DBconnection

class UserDAOImpl:
    def __init__(self):
        self.conn = DBconnection.get_instance()
        self.cursor = self.conn.cursor()

    def register_user(self, username, password, email):
        username = username.strip()
        password = password.strip()
        email = email.strip()

        # Check if username already exists
        query_check = "SELECT * FROM users WHERE LOWER(username) = LOWER(%s)"
        self.cursor.execute(query_check, (username,))
        if self.cursor.fetchone():
            print(f"Username '{username}' is already taken. Try a different one.")
            return

        # Insert new user
        query_insert = "INSERT INTO users(username, password, email) VALUES (%s, %s, %s)"
        self.cursor.execute(query_insert, (username, password, email))
        self.conn.commit()
        print("Registration successful!!")

    def login_user(self, username, password):
        # Strip input to remove extra spaces
        username = username.strip()
        password = password.strip()

        # Fetch all users from database
        query_user = "SELECT * FROM users"
        self.cursor.execute(query_user)
        users = self.cursor.fetchall()

        # Check username (case-insensitive) and ignore spaces
        user = None
        for u in users:
            db_username = u[1].strip()  # u[1] is username column
            db_password = u[2].strip()  # u[2] is password column
            if db_username.lower() == username.lower():
                user = u
                break

        if not user:
            return {"status": False, "message": "Username not found!"}
        elif user[2].strip() != password:
            return {"status": False, "message": "Incorrect password!"}
        else:
            return {"status": True, "message": f"Welcome back {user[1].strip()}!"}
