import mysql.connector
from config import DB_CONFIG

def execute_query(query, values=None):
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor(dictionary=True)

    try:
        if values is not None:
            cursor.execute(query, values)
        else:
            cursor.execute(query)

        # HANDLE ALL SELECT-LIKE QUERIES
        if cursor.with_rows:
            result = cursor.fetchall()
        else:
            conn.commit()
            result = {"message": "Success"}

    except Exception as e:
        print("ERROR:", e)
        result = {"error": str(e)}

    finally:
        cursor.close()
        conn.close()

    return result