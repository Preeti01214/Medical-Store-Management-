from database import get_connection


def admin_login():
    conn = get_connection()

    if conn is None:
        return

    cursor = conn.cursor()

    print("\n--- ADMIN LOGIN ---")
    username = input("Enter Admin Username: ")
    password = input("Enter Admin Password: ")

    cursor.execute(
        "SELECT * FROM admin WHERE username=%s AND password=%s",
        (username, password)
    )

    result = cursor.fetchone()

    cursor.close()
    conn.close()

    if result:
        print("\nAdmin Login Successful!")
        admin_menu()
    else:
        print("\nInvalid Admin Username or Password!")


def admin_menu():

    from medicine import (
        add_medicine,
        view_medicine,
        update_medicine,
        delete_medicine,
        search_medicine
    )

    from stock import stock_report, low_stock_report
    from reports import expiry_report
    from analysis import data_analysis
    from charts import stock_graph

    # Display Admin Menu only once

    print("\n========== ADMIN MENU ==========")
    print("1. Add Medicine")
    print("2. View Medicine")
    print("3. Update Medicine")
    print("4. Delete Medicine")
    print("5. Search Medicine")
    print("6. Stock Report")
    print("7. Low Stock Report")
    print("8. Expiry Report")
    print("9. Data Analysis")
    print("10. Stock Graph")
    print("11. Logout")
    print("================================")

    while True:

        choice = input("\nEnter Choice: ")

        if choice == "1":
            add_medicine()

        elif choice == "2":
            view_medicine()

        elif choice == "3":
            update_medicine()

        elif choice == "4":
            delete_medicine()

        elif choice == "5":
            search_medicine()

        elif choice == "6":
            stock_report()

        elif choice == "7":
            low_stock_report()

        elif choice == "8":
            expiry_report()

        elif choice == "9":
            data_analysis()

        elif choice == "10":
            stock_graph()

        elif choice == "11":
            print("\nAdmin Logout Successful!")
            break

        else:
            print("\nInvalid Choice! Please try again.")