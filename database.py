import mysql.connector

def get_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="....",
            database="medical_store"
        )
        return conn

    except mysql.connector.Error as e:
        print("Database Error:", e)
        return None
