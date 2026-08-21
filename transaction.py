class Transaction:
    def __init__(self,title,amount,trans_type,category):
        self.title = title
        self.amount = amount
        self.trans_type = trans_type
        self.category = category

    def __str__(self):
        return f"{self.trans_type} - {self.title} - {self.amount} ({self.category})"   