class A:               
    def start(self):#Overriding -->>This is a core part of runtime polymorphism,allowing different classes to share the same method name but perform different actions
        print("A started..")


class B(A):               #super() will overrides the child class and implement the logic of parent class
    def start(self):
        super().start()
        print("B started..")


if __name__=="__main__":
    b = B()
    b.start()

    
