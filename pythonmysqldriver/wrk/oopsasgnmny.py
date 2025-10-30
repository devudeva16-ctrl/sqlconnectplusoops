import mysql.connector
import datetime
import re
from tabulate import tabulate
from abc import ABC, abstractmethod

# =========================================================
# 1️ ABSTRACTION + BASE DATABASE CONNECTION CLASS
# =========================================================
class Database:
    """Handles all database-level connections and queries"""
    def __init__(self):
        self.db = mysql.connector.connect(
            host='localhost',
            user='root',
            password='Mybro@1989',
            database='LoginInfo25'
        )
        self.cursor = self.db.cursor()
        self.__create_tables()

    def __create_tables(self):
        """Private method → encapsulated inside Database"""
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            userid VARCHAR(50) PRIMARY KEY,
            password VARCHAR(255),
            firstname VARCHAR(50),
            lastname VARCHAR(50),
            role VARCHAR(20) DEFAULT 'user'
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS blogs(
            blog_id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(100),
            description TEXT,
            time_and_date DATETIME,
            userid VARCHAR(50),
            FOREIGN KEY(userid) REFERENCES users(userid)
        )
        """)
        self.db.commit()

    def execute(self, query, params=None):
        self.cursor.execute(query, params or ())
        self.db.commit()

    def fetchone(self, query, params=None):
        self.cursor.execute(query, params or ())
        return self.cursor.fetchone()

    def fetchall(self, query, params=None):
        self.cursor.execute(query, params or ())
        return self.cursor.fetchall()


# =========================================================
# 2️ INHERITANCE — Person → User (base → derived class)
# =========================================================
class Person:
    """Base class representing a person"""
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname


# =========================================================
# 3️  ENCAPSULATION — Private data with getters/setters
# =========================================================
class User(Person):
    """Represents a user of the system"""
    def __init__(self, userid, password, firstname, lastname, db: Database, role='user'):
        super().__init__(firstname, lastname)
        self.userid = userid
        self.__password = password  # private
        self.db = db
        self.role = role

    def register(self):
        try:
            self.db.execute(
                "INSERT INTO users(userid, password, firstname, lastname, role) VALUES (%s, %s, %s, %s, %s)",
                (self.userid, self.__password, self.firstname, self.lastname, self.role)
            )
            print("Registration successful!")
        except mysql.connector.Error:
            print(" User already exists. Try another ID.")

    def login(self):
        result = self.db.fetchone(
            "SELECT * FROM users WHERE userid=%s AND password=%s",
            (self.userid, self.__password)
        )
        return result is not None

    def get_userid(self):
        return self.userid

    def get_role(self):
        return self.role


# =========================================================
# 4️ ABSTRACTION — Abstract class for blog actions
# =========================================================
class BlogActions(ABC):
    @abstractmethod
    def create_blog(self): pass

    @abstractmethod
    def view_blogs(self): pass

    @abstractmethod
    def update_blog(self): pass

    @abstractmethod
    def delete_blog(self): pass


# =========================================================
# 5️ POLYMORPHISM — UserBlog & AdminBlog override behavior
# =========================================================
class UserBlog(BlogActions):
    """User-specific blog operations"""
    def __init__(self, db: Database, user: User):
        self.db = db
        self.user = user

    def create_blog(self):
        title = input("Enter blog title: ")
        desc = input("Enter blog description: ")
        self.db.execute(
            "INSERT INTO blogs(title, description, time_and_date, userid) VALUES(%s, %s, %s, %s)",
            (title, desc, datetime.datetime.now(), self.user.get_userid())
        )
        print("✅ Blog created successfully!")

    def view_blogs(self):
        rows = self.db.fetchall("SELECT blog_id, title, description, time_and_date FROM blogs WHERE userid=%s",
                                (self.user.get_userid(),))
        if rows:
            print(tabulate(rows, headers=["Blog ID", "Title", "Description", "Date"], tablefmt="grid"))
        else:
            print("No blogs found.")

    def update_blog(self):
        self.view_blogs()
        blog_id = input("Enter Blog ID to update: ")
        choice = input("1. Update Title\n2. Update Description\nEnter choice: ")

        if choice == "1":
            new_title = input("Enter new title: ")
            self.db.execute("UPDATE blogs SET title=%s, time_and_date=%s WHERE blog_id=%s AND userid=%s",
                            (new_title, datetime.datetime.now(), blog_id, self.user.get_userid()))
            print("✅ Title updated.")
        elif choice == "2":
            new_desc = input("Enter new description: ")
            self.db.execute("UPDATE blogs SET description=%s, time_and_date=%s WHERE blog_id=%s AND userid=%s",
                            (new_desc, datetime.datetime.now(), blog_id, self.user.get_userid()))
            print("✅ Description updated.")
        else:
            print("⚠️ Invalid choice.")

    def delete_blog(self):
        self.view_blogs()
        blog_id = input("Enter Blog ID to delete: ")
        confirm = input("Are you sure? (y/n): ")
        if confirm.lower() == 'y':
            self.db.execute("DELETE FROM blogs WHERE blog_id=%s AND userid=%s",
                            (blog_id, self.user.get_userid()))
            print("🗑️ Blog deleted successfully.")
        else:
            print("Cancelled.")


class AdminBlog(UserBlog):
    """Admin has extended powers (POLYMORPHISM)"""
    def view_blogs(self):
        # Overrides base version
        rows = self.db.fetchall("SELECT blog_id, title, description, time_and_date, userid FROM blogs")
        if rows:
            print(tabulate(rows, headers=["Blog ID", "Title", "Description", "Date", "User ID"], tablefmt="grid"))
        else:
            print("No blogs found.")

    def delete_blog(self):
        # Admin can delete any user's blog
        self.view_blogs()
        blog_id = input("Enter Blog ID to delete (admin access): ")
        confirm = input("Are you sure? (y/n): ")
        if confirm.lower() == 'y':
            self.db.execute("DELETE FROM blogs WHERE blog_id=%s", (blog_id,))
            print("🗑️ Blog deleted by admin.")
        else:
            print("Cancelled.")


# =========================================================
# 6️ MAIN APPLICATION CONTROLLER
# =========================================================
class BlogApplication:
    def __init__(self):
        self.db = Database()

    def main_menu(self):
        while True:
            print("""
            ===========================
                 BLOG APPLICATION
            ===========================
            1. Register
            2. Login
            3. Exit
            """)
            choice = input("Enter your choice: ")

            if choice == "1":
                self.register_user()
            elif choice == "2":
                self.login_user()
            elif choice == "3":
                print("👋 Exiting Blog Application.")
                break
            else:
                print("⚠️ Invalid option.")

    def register_user(self):
        userid = input("Create User ID: ")
        password = input("Create Password: ")
        firstname = input("Enter First Name: ")
        lastname = input("Enter Last Name: ")
        role = input("Enter Role (user/admin): ").lower()

        user = User(userid, password, firstname, lastname, self.db, role)
        user.register()

    def login_user(self):
        userid = input("Enter User ID: ")
        password = input("Enter Password: ")

        user = User(userid, password, "", "", self.db)
        if user.login():
            print(f"✅ Welcome {userid}!")
            if self.db.fetchone("SELECT role FROM users WHERE userid=%s", (userid,))[0] == "admin":
                app = AdminBlog(self.db, user)
            else:
                app = UserBlog(self.db, user)
            self.blog_menu(app)
        else:
            print("❌ Invalid login.")

    def blog_menu(self, app: BlogActions):
        while True:
            print("""
            ---------- BLOG MENU ----------
            1. View Blogs
            2. Create Blog
            3. Update Blog
            4. Delete Blog
            5. Logout
            """)
            choice = input("Enter choice: ")

            if choice == "1":
                app.view_blogs()
            elif choice == "2":
                app.create_blog()
            elif choice == "3":
                app.update_blog()
            elif choice == "4":
                app.delete_blog()
            elif choice == "5":
                print("👋 Logged out successfully.")
                break
            else:
                print("⚠️ Invalid option.")


# =========================================================
# 7️ RUN THE APPLICATION
# =========================================================
if __name__ == "__main__":
    BlogApplication().main_menu()
