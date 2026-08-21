import matplotlib.pyplot as plt
import csv
from user import User
from transaction import Transaction
from finance_manager import FinanceManager
current_user_id = None
manager = FinanceManager()

def export_csv():
    if current_user_id == None:
        print("Please login first")
        return    
    records = manager.all_record(current_user_id) 
    if not records:
        print("Not transaction yet")
        return
    with open("transaction.csv","w",newline="") as file:
        write = csv.writer(file)
        write.writerow(["Title", "Amount", "Type", "Category"])
        for r in records:
            write.writerow(r)
        print("Exported to transactions.csv")    

def view_charts():
    total_income = 0
    total_expense = 0
    if current_user_id == None:
        print("Please login first")
        return    
    records = manager.all_record(current_user_id) 
    if not records:
        print("Not transaction yet")
        return
    for r in records:
        if r[2] == "Income":
            total_income += float(r[1])
        elif r[2] == "Expense":
            total_expense += float(r[1])
    labels = ["Income","Expense"]  
    values = [total_income,total_expense]  
    plt.pie(values , labels=labels , autopct="%1.1f%%") 
    plt.title("Income vs Expense")
    plt.show()    

def view_analytics():
    total_income = 0
    total_expense = 0
    if current_user_id == None:
        print("Please login first")
        return    
    records = manager.all_record(current_user_id) 
    if not records:
        print("Not transaction yet")
        return
    for r in records:
        if r[2] == "Income":
            total_income += float(r[1])
        elif r[2] == "Expense":
            total_expense += float(r[1])  
    balance = total_income - total_expense
    print("Total Income: ",total_income)
    print("Total Expense: ",total_expense)
    print("Balance: ",balance)

def view_transaction():
    if current_user_id == None:
        print("Please login first")
        return    
    records = manager.all_record(current_user_id) 
    if not records:
        print("Not transaction yet")
        return
    for r in records:
        print(r)    


def add_transaction(trans_type):
    if current_user_id == None:
        print("Please login first")
        return
    title = input("Enter title: ")
    amount = float(input("Enter amount: "))  
    category = input("Enter category: ") 
    t = Transaction(title,amount,trans_type,category)
    result = manager.add_record(current_user_id,t) 
    print(result)

def register():
    user_name= input("Enter your username: ")
    password = input("Enter your Password: ")
    u = User(None,user_name,password)
    result = u.register()
    print(result)

def login():
    global current_user_id   
    user_name= input("Enter your username: ")
    password = input("Enter your Password: ")
    user_id,message =User.login(user_name,password)
    print(message)
    if user_id:
        current_user_id = user_id

while True:
    print("============================")
    print("Press 1 for Register")
    print("Press 2 for Login")
    print("Press 3 for Add Income")
    print("Press 4 for Add Expense")
    print("Press 5 for View Transaction")
    print("Press 6 for View Analytics")
    print("Press 7 for View Charts")
    print("Press 8 for Export csv File")
    print("Press 9 for Exit")
    print("============================")  
    choice = int(input("Enter your Choice: "))
    print("============================")   
    if choice == 1:
        register()
    elif choice == 2:
        login()
    elif choice == 3:
        add_transaction("Income")
    elif choice == 4:
        add_transaction("Expense")
    elif choice == 5:
        view_transaction()
    elif choice == 6:
        view_analytics()
    elif choice == 7:
        view_charts()
    elif choice == 8:
        export_csv()
    elif choice == 9:
        break                
    else:
        print("You Entered Wrong Choice")  

print("You Exit the program")       