class Animal:
    def sound(self):
        print("Animal")

class Dog(Animal):
    def sound(self):
        print("bark")

d = Dog()
d.sound()