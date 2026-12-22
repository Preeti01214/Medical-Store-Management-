from database import get_connection

current_user_id = None
cart = []


# 1. View Medicines
def view_medicines():
    conn = get_connection()
    if conn is None:
        return

    cursor = conn.cursor()

    cursor.execute("""
        SELECT medicine_id, medicine_name, category,
        selling_price, stock_quantity, expiry_date
        FROM medicines
    """)

    records = cursor.fetchall()

    print("\n--- AVAILABLE MEDICINES ---")

    if records:
        for row in records:
            print("\nMedicine ID:", row[0])
            print("Name:", row[1])
            print("Category:", row[2])
            print("Price:", row[3])
            print("Stock:", row[4])
            print("Expiry Date:", row[5])
    else:
        print("No Medicines Found!")

    cursor.close()
    conn.close()


# 2. Search Medicine
def search_medicine():
    conn = get_connection()
    if conn is None:
        return

    cursor = conn.cursor()

    name = input("Enter Medicine Name: ")

    cursor.execute("""
        SELECT medicine_id, medicine_name, selling_price,
        stock_quantity
        FROM medicines
        WHERE medicine_name LIKE %s
    """, ("%" + name + "%",))

    records = cursor.fetchall()

    if records:
        for row in records:
            print("\nMedicine ID:", row[0])
            print("Name:", row[1])
            print("Price:", row[2])
            print("Stock:", row[3])
    else:
        print("Medicine Not Found!")

    cursor.close()
    conn.close()


# 3. View Medicine Details
def medicine_details():
    conn = get_connection()
    if conn is None:
        return

    cursor = conn.cursor()

    medicine_id = input("Enter Medicine ID: ")

    cursor.execute("""
        SELECT * FROM medicines
        WHERE medicine_id = %s
    """, (medicine_id,))

    row = cursor.fetchone()

    if row:
        print("\n--- MEDICINE DETAILS ---")
        print("Medicine ID:", row[0])
        print("Medicine Name:", row[1])
        print("Category:", row[2])
        print("Company:", row[3])
        print("Batch No:", row[4])
        print("Purchase Price:", row[5])
        print("Selling Price:", row[6])
        print("Stock Quantity:", row[7])
        print("Manufacturing Date:", row[8])
        print("Expiry Date:", row[9])
    else:
        print("Medicine Not Found!")

    cursor.close()
    conn.close()


# 4. Check Stock Availability
def check_stock():
    conn = get_connection()
    if conn is None:
        return

    cursor = conn.cursor()

    medicine_id = input("Enter Medicine ID: ")

    cursor.execute("""
        SELECT medicine_name, stock_quantity
        FROM medicines
        WHERE medicine_id = %s
    """, (medicine_id,))

    row = cursor.fetchone()

    if row:
        print("Medicine:", row[0])
        print("Available Stock:", row[1])

        if row[1] > 0:
            print("Medicine is Available!")
        else:
            print("Medicine is Out of Stock!")
    else:
        print("Medicine Not Found!")

    cursor.close()
    conn.close()


# 5. Add to Cart
def add_to_cart():
    conn = get_connection()
    if conn is None:
        return

    cursor = conn.cursor()

    try:
        medicine_id = input("Enter Medicine ID: ")
        quantity = int(input("Enter Quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            return

        cursor.execute("""
            SELECT medicine_name, selling_price, stock_quantity
            FROM medicines
            WHERE medicine_id = %s
        """, (medicine_id,))

        row = cursor.fetchone()

        if row:
            if quantity <= row[2]:
                cart.append({
                    "medicine_id": medicine_id,
                    "name": row[0],
                    "price": float(row[1]),
                    "quantity": quantity
                })

                print("Medicine Added to Cart!")
            else:
                print("Not Enough Stock Available!")
        else:
            print("Medicine Not Found!")

    except ValueError:
        print("Please Enter Valid Quantity!")

    finally:
        cursor.close()
        conn.close()


# 6. Place Order
def place_order():
    global cart

    print("\n--- PLACE ORDER ---")

    if len(cart) == 0:
        print("Your Cart is Empty!")
        return

    conn = get_connection()

    if conn is None:
        print("Database Connection Failed!")
        return

    cursor = conn.cursor()

    try:
        total = 0

        for item in cart:
            total += item["price"] * item["quantity"]

        for item in cart:
            cursor.execute(
                "SELECT stock_quantity FROM medicines WHERE medicine_id=%s",
                (item["medicine_id"],)
            )

            row = cursor.fetchone()

            if row is None or row[0] < item["quantity"]:
                print("Insufficient Stock:", item["name"])
                conn.rollback()
                return

        cursor.execute(
            "INSERT INTO orders (user_id, total_amount) VALUES (%s, %s)",
            (current_user_id, total)
        )

        order_id = cursor.lastrowid

        for item in cart:

            subtotal = item["price"] * item["quantity"]

            cursor.execute("""
                INSERT INTO order_details
                (order_id, medicine_id, medicine_name,
                quantity, price, subtotal)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (
                order_id,
                item["medicine_id"],
                item["name"],
                item["quantity"],
                item["price"],
                subtotal
            ))

            cursor.execute("""
                UPDATE medicines
                SET stock_quantity = stock_quantity - %s
                WHERE medicine_id = %s
            """, (item["quantity"], item["medicine_id"]))

        conn.commit()

        print("Order Placed Successfully!")
        print("Order ID:", order_id)
        print("Total Amount:", total)

        cart.clear()

    except Exception as e:
        conn.rollback()
        print("Order Error:", e)

    finally:
        cursor.close()
        conn.close()


# 7. View Order History
def order_history():
    conn = get_connection()
    if conn is None:
        return

    cursor = conn.cursor()

    cursor.execute("""
        SELECT order_id, order_date, total_amount, status
        FROM orders
        WHERE user_id = %s
        ORDER BY order_id DESC
    """, (current_user_id,))

    records = cursor.fetchall()

    print("\n--- MY ORDER HISTORY ---")

    if records:
        for row in records:
            print("\nOrder ID:", row[0])
            print("Date:", row[1])
            print("Total Amount:", row[2])
            print("Status:", row[3])
    else:
        print("No Previous Orders Found!")

    cursor.close()
    conn.close()


# 8. User Menu
def user_menu():

    # Display User Menu Only Once

    print("\n================================")
    print("           USER MENU")
    print("================================")
    print("1. View Medicines")
    print("2. Search Medicine")
    print("3. View Medicine Details")
    print("4. Check Stock Availability")
    print("5. Add to Cart")
    print("6. Place Order")
    print("7. View Order History")
    print("8. Logout")
    print("================================")

    while True:

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            view_medicines()

        elif choice == "2":
            search_medicine()

        elif choice == "3":
            medicine_details()

        elif choice == "4":
            check_stock()

        elif choice == "5":
            add_to_cart()

        elif choice == "6":
            place_order()

        elif choice == "7":
            order_history()

        elif choice == "8":
            cart.clear()
            print("\nUser Logout Successfully!")
            break

        else:
            print("\nInvalid Choice! Please Try Again!")


# User Login
def user_login():
    global current_user_id

    conn = get_connection()

    if conn is None:
        return

    cursor = conn.cursor()

    print("\n--- USER LOGIN ---")

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    cursor.execute(
        "SELECT user_id, name FROM users WHERE username=%s AND password=%s",
        (username, password)
    )

    result = cursor.fetchone()

    cursor.close()
    conn.close()

    if result:
        current_user_id = result[0]

        print("\nLogin Successful!")
        print("Welcome", result[1])

        user_menu()

        current_user_id = None

    else:
        print("Invalid Username or Password!")