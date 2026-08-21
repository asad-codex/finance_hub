import mysql.connector
from database import get_connection

class User:
    def __init__(self,user_id,user_name,password):
        self.user_id = user_id
        self.user_name = user_name
        self.password = password   

    def register(self):
        connection = get_connection()
        if connection is None:
            print("Database Connection Failed")
            return "Database Connection Fail"

        cursor = connection.cursor()
        cursor.execute("Select user_name From users Where user_name = %s" , (self.user_name,))
        rows = cursor.fetchone()        
        
        if rows:
            return "User Already Exists"
        else:
            query = "INSERT INTO users (user_name,password) VALUES (%s,%s)"    
            values = (self.user_name,self.password)
            cursor.execute(query,values)
            connection.commit()
            return "Registration Sucessful"
        cursor.close()
        connecton.close()

    @staticmethod
    def login(user_name,password):
        connection = get_connection()
        if connection is None:
            return None,"Database Connection Failed"

        cursor = connection.cursor()
        cursor.execute("Select user_id,password From users Where user_name = %s",(user_name,))    
        rows = cursor.fetchone()
        if rows is None:
            return None,"User Not Found"
        else:
            stored_id , stored_password = rows
            if password == stored_password:
                return stored_id,"Login Sucessfully"
            else:
                return None,"Incorrect Password"