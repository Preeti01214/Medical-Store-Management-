from database import get_connection


def expiry_report():
    conn = get_connection()
    if conn is None:
        return

    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM medicines
        WHERE expiry_date <= DATE_ADD(CURDATE(), INTERVAL 30 DAY)
        ORDER BY expiry_date
    """)

    records = cursor.fetchall()

    print("\n========== EXPIRY STOCK REPORT ==========")

    if records:
        for row in records:
            print(row)
    else:
        print("No Expiring Medicines!")

    cursor.close()
    conn.close()