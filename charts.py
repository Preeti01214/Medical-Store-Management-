import pandas as pd
import matplotlib.pyplot as plt
from database import get_connection


def stock_graph():
    conn = get_connection()
    if conn is None:
        return

    df = pd.read_sql(
        "SELECT medicine_name, stock_quantity FROM medicines",
        conn
    )

    conn.close()

    if df.empty:
        print("No Data Available For Graph!")
        return

    plt.figure(figsize=(10, 5))

    plt.bar(
        df["medicine_name"],
        df["stock_quantity"]
    )

    plt.xlabel("Medicine Name")
    plt.ylabel("Stock Quantity")
    plt.title("Medical Store Stock Report")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()