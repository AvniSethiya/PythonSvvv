from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound():
        pass

class Bird(ABC):
    def sound(self):
        print("kooo.. Kooo..")
    @abstractmethod
    def fly():
        pass

class Pigeon(Animal,Bird):     # Multiple  inheritance ---- multiple classes are inherited in single class
    def sound(self):
        print("Gutur Gu...Gutur Gu")

    def fly(self):
        print("Flying...")


p = Pigeon()
p.sound()
p.fly()
