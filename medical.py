from admin import admin_login
from user import user_login



while True:

    print("\n================================")
    print("    MEDICAL STORE MANAGEMENT")
    print("================================")
    print("1. Admin Login")
    print("2. User Login")
    print("3. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        admin_login()

    

    elif choice == "2":
        user_login()

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")   