
import mysql.connector
from getpass import getpass

password = getpass("Enter MySQL root password: ")

connection = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password=password,
    database="financial_analytics"
)

cursor = connection.cursor()

print("\n========== MYSQL CONNECTION TEST ==========")

cursor.execute("SELECT VERSION()")
print("MySQL Version:", cursor.fetchone()[0])

cursor.execute("SELECT DATABASE()")
print("Connected Database:", cursor.fetchone()[0])

cursor.execute("SHOW TABLES")
tables = cursor.fetchall()

print("Total Tables:", len(tables))

print("\nAvailable Tables:")

for table in tables:
    print("-", table[0])

cursor.close()
connection.close()

print("\nConnection test completed successfully.")
