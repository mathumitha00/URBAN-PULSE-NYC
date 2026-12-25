import mysql.connector
from getpass import getpass

password = getpass("Enter MySQL root password: ")

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="urban_pulse_nyc"
    )

    if connection.is_connected():
        print("Python and MySQL connected successfully!")

    connection.close()

except mysql.connector.Error as error:
    print("Connection failed:", error)