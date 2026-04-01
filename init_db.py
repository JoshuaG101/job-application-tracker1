import mysql.connector
import os

try:
    # First connect without db to ensure the server is up
    conn = mysql.connector.connect(host="localhost", user="root", password="")
    cursor = conn.cursor()

    with open('schema.sql', 'r') as f:
        sql_script = f.read()

    # Enable multi=True to execute multiple statements 
    for result in cursor.execute(sql_script, multi=True):
        pass

    conn.commit()
    cursor.close()
    conn.close()
    print("SUCCESS: Database schema imported successfully!")
except mysql.connector.Error as err:
    print(f"Error connecting or executing: {err}")
    print("Please make sure MySQL is running, and the root user has no password.")
