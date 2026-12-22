from database import get_connection


def stock_report():
    conn = get_connection()
    if conn is None:
        return

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM medicines")
    records = cursor.fetchall()

    print("\n========== COMPLETE STOCK REPORT ==========")

    for row in records:
        print(row)

    cursor.close()
    conn.close()


def low_stock_report():
    conn = get_connection()
    if conn is None:
        return

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM medicines WHERE stock_quantity <= 10"
    )

    records = cursor.fetchall()

    print("\n========== LOW STOCK REPORT ==========")

    if records:
        for row in records:
            print(row)
    else:
        print("No Low Stock Medicines!")

    cursor.close()
    conn.close()