try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter  second number: "))
    num3 = float(input("Enter third number: "))
except ValueError:
    print("Please enter valid numeric values.")
    raise SystemExit(1)

class Calculator:
    def __init__(self, num1, num2, num3):
        self.num1 = num1
        self.num2 = num2
        self.num3 = num3

    def add(self):
        return self.num1 + self.num2 + self.num3

    def sub(self):
        return self.num1 - self.num2 - self.num3

    def mul(self):
        return self.num1 * self.num2 * self.num3

    def div(self):
        if self.num2 == 0:
            return None
        return self.num1 * self.num3 / self.num2

calculator = Calculator(num1, num2, num3)
opr = input("Enter the operator you want to perform (+, -, *, /): ")

if opr == "+":
    print("The sum of the three numbers is:", calculator.add())
elif opr == "-":
    print("The difference of the three numbers is:", calculator.sub())
elif opr == "*":
    print("The product of the three numbers is:", calculator.mul())
elif opr == "/":
    result = calculator.div()
    if result is None:
        print("Cannot divide by zero.")
    else:
        print("The division result is:", result)
else:
    print("Invalid operator")