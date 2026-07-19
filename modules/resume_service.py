from database.db_connection import create_connection


def save_resume(file_name, resume_text):
    """
    Save uploaded resume information into the database.
    """

    connection = create_connection()

    if connection is None:
        return False

    cursor = connection.cursor()

    query = """
    INSERT INTO resumes (
        uploaded_file,
        resume_text
    )
    VALUES (%s, %s)
    """

    values = (
        file_name,
        resume_text
    )

    cursor.execute(query, values)

    connection.commit()

    cursor.close()
    connection.close()

    return True