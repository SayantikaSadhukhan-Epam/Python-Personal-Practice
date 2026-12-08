
class Parent:

    def __init__(self):
        # Attributes
        self.name = "Sayantika"          # Public
        self._age = 23                   # Protected
        self.__salary = 50000            # Private

    # Public method
    def public_method(self):
        print("Public method")
        print(self.name)
        print(self._age)
        print(self.__salary)

    # Protected method
    def _protected_method(self):
        print("Protected method")

    # Private method
    def __private_method(self):
        print("Private method")

    # Getter for private attribute
    def get_salary(self):
        return self.__salary

    # Setter for private attribute
    def set_salary(self, salary):
        self.__salary = salary

    # Method to access private method
    def access_private_method(self):
        self.__private_method()


class Child(Parent):

    def child_method(self):
        print("\n--- Inside Child Class ---")

        # Accessing parent attributes
        print(self.name)       # Public
        print(self._age)       # Protected

        # print(self.__salary)  # AttributeError

        # Accessing parent methods
        self.public_method()
        self._protected_method()

        # self.__private_method()  # AttributeError

        # Accessing private members through name mangling
        print(self._Parent__salary)
        self._Parent__private_method()


# Creating objects
p = Parent()
c = Child()


print("--- Inside Parent Class ---")
p.public_method()
p._protected_method()

# Private method through a public wrapper
p.access_private_method()


print("\n--- Outside Class ---")

# Public
print(p.name)
p.public_method()

# Protected (technically accessible)
print(p._age)
p._protected_method()

# Private (direct access fails)
# print(p.__salary)
# p.__private_method()

# Private access through getter and setter
print("Salary:", p.get_salary())

p.set_salary(70000)
print("Updated Salary:", p.get_salary())


# Name mangling
print("Name mangling:", p._Parent__salary)
p._Parent__private_method()


# Child object
c.child_method()
