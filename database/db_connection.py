import mysql.connector
from mysql.connector import Error

from database.db_config import DB_CONFIG


def create_connection():
    """
    Creates and returns a MySQL database connection.
    """

    try:
        connection = mysql.connector.connect(**DB_CONFIG)

        if connection.is_connected():
            print("✅ Connected to MySQL successfully!")

        return connection

    except Error as e:
        print(f"❌ Error connecting to MySQL: {e}")
        return None