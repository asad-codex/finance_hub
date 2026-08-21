import mysql.connector
def get_connection():
    try:
        db_connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Enter your database password",
            database="database name"
        )
        return db_connection
    except mysql.connector.Error as err:
        print("Database Connection Failed",err)
        return None

