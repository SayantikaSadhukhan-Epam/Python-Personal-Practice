"""class Calculator:
    def add(self,*numbers):
        return sum(numbers)

calc = Calculator()

print(calc.add(5))
print(calc.add(5,10))"""


class Calculator:
    def add(self,number1,number2):
        return number1 + number2

    def add(self,number1,number2,number3):
            return number1 + number2

calc = Calculator(1,2)
calc2 = Calculator(1,2,3)

print(calc)
print(calc2)