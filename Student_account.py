from Base_account import Account
class StudentAccount(Account):
    def __init__(self, name, pin, bal = 0):
            super().__init__(name, pin, bal)
    def credit(self,amount):
        self.bal += amount
        print(f"{amount} credited to Student Account")

    def debit(self,amount):
        if(self.amount <= self.bal):
            self.bal -= amount
            print(f"{amount} debited from Student Account")
        else:
             print("Insufficient balance")