class Account():

    def __init__(self, balance, acc):
        self.balance = balance
        self.account_no = acc
        print("bank transaction--")

    #debit balance
    def debit(self,amount):
        self.balance -= amount
        print("Rs.", amount, "was debited.")
        print("Now total amount is : Rs.", self.balance)

    #credit balaence 
    def credit(self,amount):
        self.balance += amount
        print("Rs.", amount, "was credited.")
        print("Now total amount is : Rs.", self.balance)

    # def get_balance(self):
    #     return self.balance
        
acc1 = Account(5000, 43221)
acc1.debit(500)
acc1.credit(1000)
acc1.credit(7000)



acc2 = Account(10000, 12345)
acc2.debit(1000)
acc2.credit(5000)

