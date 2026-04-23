from Base_account import Account
class SavingAccount(Account):
        def __init__(self, name, pin, bal = 1000):
            super().__init__(name, pin, bal)
        
        def credit(self,amount):
            if amount > 999:
                self.bal += amount
                print(f"{amount} credited to Savings Account")
            else:
                 print("Amount should be greater than 999")
    

        def debit(self, amount):
            if(amount > 200):
                if(amount <= self.bal):
                    self.bal -= amount
                    print(f"{amount} debited from Savings Account")
                else:
                     print("Insufficient balance")
            else:        
                print("Amount should be withdrawn greater than 200")