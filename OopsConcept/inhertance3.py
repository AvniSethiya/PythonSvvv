from abc import ABC, abstractmethod
class Animal(ABC):
   
    def sound(self):
        print("Gutur gu..Gutur gu... from animal")

class Bird(ABC):

    def sound():
        print("Koo..Koo.. from bird")

    @abstractmethod
    def fly():
        pass

class Pigeon(Bird,Animal):     
    def sound(self):
        print("Gutur Gu...Gutur Gu")

    def fly(self):
        print("Flying...")


p = Pigeon()
p.sound()
p.fly()