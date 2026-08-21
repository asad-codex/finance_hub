from database import get_connection

class FinanceManager:
    def add_record(self,user_id,transaction):
        connection = get_connection()
        cursor = connection.cursor()
        query = "INSERT INTO transactions (user_id,title,amount,trans_type,category) Values(%s,%s,%s,%s,%s)"
        values = (user_id,transaction.title,transaction.amount,transaction.trans_type,transaction.category)
        cursor.execute(query,values)
        connection.commit()
        return True

    def all_record(self,user_id):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("Select title,amount,trans_type,category from transactions where user_id = %s",(user_id,))
        rows = cursor.fetchall()
        return rows


