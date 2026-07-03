from database.db_connection import create_connection


def main():
    connection = create_connection()

    if connection:
        print("🎉 Database connection test successful!")
        connection.close()
        print("🔒 Database connection closed.")


if __name__ == "__main__":
    main()