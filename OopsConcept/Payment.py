from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod      #abstract class can never be called bc it does not have implementation
    def pay():          # abstract class can be inherited in another class
        pass

class UPI (Payment):
    def pay(self):
        print("payment done by UPI")

class CC (Payment):
    def pay(self):
        print("payment done by Credit Card")

class DC (Payment):
    def pay(self):
        print("payment done by Debit Card")

if __name__ == "__main__":
    u = UPI()
    u.pay()