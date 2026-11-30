<<<<<<< HEAD

from db import get_connection

try:
    connection = get_connection()
    print("PostgreSQL connected successfully!")

    cursor = connection.cursor()
    cursor.execute("SELECT version();")
    print(cursor.fetchone()[0])

    cursor.close()
    connection.close()

except Exception as error:
    print("Database connection failed:", error)
=======

from db import get_connection

try:
    connection = get_connection()
    print("PostgreSQL connected successfully!")

    cursor = connection.cursor()
    cursor.execute("SELECT version();")
    print(cursor.fetchone()[0])

    cursor.close()
    connection.close()

except Exception as error:
    print("Database connection failed:", error)
>>>>>>> f94d435ac443bb5084d22019af6ec8ef9e9306bc
