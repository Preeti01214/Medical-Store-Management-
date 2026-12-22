from database import get_connection


def add_medicine():
    conn = get_connection()
    if conn is None:
        return

    cursor = conn.cursor()

    name = input("Enter Medicine Name: ")
    category = input("Enter Category: ")
    company = input("Enter Company Name: ")
    batch = input("Enter Batch Number: ")
    purchase = float(input("Enter Purchase Price: "))
    selling = float(input("Enter Selling Price: "))
    stock = int(input("Enter Stock Quantity: "))
    mfg = input("Enter Manufacturing Date (YYYY-MM-DD): ")
    exp = input("Enter Expiry Date (YYYY-MM-DD): ")

    sql = """INSERT INTO medicines
    (medicine_name, category, company_name, batch_no,
    purchase_price, selling_price, stock_quantity,
    manufacturing_date, expiry_date)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)"""

    values = (name, category, company, batch,
              purchase, selling, stock, mfg, exp)

    cursor.execute(sql, values)
    conn.commit()

    print("Medicine Added Successfully!")

    cursor.close()
    conn.close()


def view_medicine():
    conn = get_connection()
    if conn is None:
        return

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM medicines")
    records = cursor.fetchall()

    for row in records:
        print(row)

    cursor.close()
    conn.close()


def update_medicine():
    conn = get_connection()
    if conn is None:
        return

    cursor = conn.cursor()

    med_id = int(input("Enter Medicine ID: "))
    quantity = int(input("Enter New Stock Quantity: "))

    sql = """UPDATE medicines
             SET stock_quantity=%s
             WHERE medicine_id=%s"""

    cursor.execute(sql, (quantity, med_id))
    conn.commit()

    if cursor.rowcount > 0:
        print("Medicine Updated Successfully!")
    else:
        print("Medicine ID Not Found!")

    cursor.close()
    conn.close()


def delete_medicine():
    conn = get_connection()
    if conn is None:
        return

    cursor = conn.cursor()

    med_id = int(input("Enter Medicine ID: "))

    cursor.execute(
        "DELETE FROM medicines WHERE medicine_id=%s",
        (med_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Medicine Deleted Successfully!")
    else:
        print("Medicine ID Not Found!")

    cursor.close()
    conn.close()


def search_medicine():
    conn = get_connection()
    if conn is None:
        return

    cursor = conn.cursor()

    name = input("Enter Medicine Name: ")

    cursor.execute(
        "SELECT * FROM medicines WHERE medicine_name LIKE %s",
        ("%" + name + "%",)
    )

    records = cursor.fetchall()

    if records:
        for row in records:
            print(row)
    else:
        print("Medicine Not Found!")

    cursor.close()
    conn.close()