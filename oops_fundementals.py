"""
class Dog():
    sound = "bark"

    def __init__(self,name):
        self.name=name

    def __str__(self):
        return f"{self.name} is {self.sound}"
dog1 =Dog("maddy")
dog2=Dog("Tesla")

dog1.sound="barking"
Dog.sound = "meow"
print(dog1)
print(dog2.sound)



class A:
    def __new__(cls):
        print("Creating instance")
        return super().__new__(cls)

    def __init__(self):
        print("Initializing instance")

a1=A()
a2=A()

"""

class square:
    def __init__(self,radi):
        self.radi = radi

    def area(self):
        a = self.radi * self.radi
        return a

ans = square(5)
print(ans.area())


class square:
    side =4

ans =square()
ans.side=56
print(ans.side)