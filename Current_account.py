from Base_account import Account
class CurrentAccount(Account):
    def __init__(self, name, pin, bal = 2000):
            super().__init__(name, pin, bal)
    def credit(self,amount):
        if amount >= 1500:
            self.bal += amount
            print(f"{amount} deposited to Current Account")
        else:
             print("Amount should be greater than 1500")

    def debit(self, amount):
        if amount >= 1000:
            if self.amount <= self.bal:
                self.bal -= self.amount
                print(f"{amount} deposited from Current Account")
            else:
                print("Insufficient balance")
        else:
             print("Amount should be wihdrawn greater than 1000")