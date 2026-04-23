from abc import ABC, abstractmethod
class Account(ABC):
    def __init__(self, name, pin, bal = 0):
            self.name = name 
            self.pin = pin
            #self.acc_type = acc_type
            self.bal = bal
    @abstractmethod
    def credit(self):
        pass
    @abstractmethod
    def debit(self):
        pass
    @property
    def print_bal(self):
        print(f"Name:{self.name} \nBalance:{self.bal} ")