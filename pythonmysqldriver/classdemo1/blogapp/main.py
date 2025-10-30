from dao.user_dao_impl import UserDAOImpl

def main():
    user_dao = UserDAOImpl()  # ✅ Create object
    while True:
        print("""
===============BLOG APP==========
1.LOGIN
2.REGISTER
3.EXIT
=================================
""")
        choice = input("Enter your choice: ")

        if choice == '1':  # LOGIN
         username = input("Enter username: ")
         password = input("Enter password: ")
         result = user_dao.login_user(username, password)
         print(result["message"])


        elif choice == '2':  # REGISTER
         username = input("Enter username: ")
         password = input("Enter password: ")
         email = input("Enter email: ")
         user_dao.register_user(username, password, email)


if __name__ == "__main__":
    main()


