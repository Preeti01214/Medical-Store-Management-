import numpy as np
import pandas as pd
from database import get_connection


def data_analysis():
    conn = get_connection()
    if conn is None:
        return

    query = "SELECT * FROM medicines"

    df = pd.read_sql(query, conn)

    conn.close()

    if df.empty:
        print("No Medicine Data Available!")
        return

    print("\n========== PANDAS ANALYSIS ==========")

    print("\nTotal Medicines:")
    print(len(df))

    print("\nMedicine Data:")
    print(df)

    print("\nTotal Stock:")
    print(df["stock_quantity"].sum())

    print("\nAverage Stock:")
    print(df["stock_quantity"].mean())

    print("\n========== NUMPY ANALYSIS ==========")

    stock = np.array(df["stock_quantity"])

    print("Total Stock:", np.sum(stock))
    print("Maximum Stock:", np.max(stock))
    print("Minimum Stock:", np.min(stock))
    print("Average Stock:", np.mean(stock))