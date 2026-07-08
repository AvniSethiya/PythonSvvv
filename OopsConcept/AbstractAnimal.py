#create a class Animal in which you need to add abstract method like sound, eatingType and add some default method like eat, walk, sleep
from abc import ABC, abstractmethod
class Animal:
    @abstractmethod          #abstract method
    def Sound(ABC):
        pass

    @abstractmethod         
    def EatingType(ABC):
        pass
    
    #Default method
    def Eat(self):
        print("Animal is eating")

    def walk(self):
        print("Animal is walking")

    def sleep(self):
        print("Animal is sleeping")

class Dog(Animal):
    def Sound(self):
        print("Dog is barking")

    def EatingType(Animal):
        print("Dog is omnivore")

class Bird(Animal):
    def Sound(self):
        print("Bird is chirping")

    def EatingType(Animal):
        print("Bird is omnivore")

class Lion(Animal):
    def Sound(self):
        print("Lion is roaring ")

    def EatingType(Animal):
        print("Lion is carnivore")

class Elephant(Animal):
    def Sound(self):
        print("Elephant is trumpeting")

    def EatingType(Animal):
        print("Elephant is herbivore")


#creating objects
d = Dog()
b = Bird()
l = Lion()
e = Elephant()

#calling method
d.Sound()
d.EatingType()
d.sleep(Dog)
d.walk(Dog)
d.Eat(Dog)

b.Sound()
b.EatingType()


l.Sound()
l.EatingType()

e.Sound()
e.EatingType()
