#TASK2
#Create a Simple Calculator Using Python

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Number is not divisible by zero"
    return a / b

def main():
    print("===== Simple Calculator =====")
    print("Addition [+]")
    print("Subtraction [-]")
    print("Multiplication [*]")
    print("Division [/]")

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    choice = input("Enter your choice (+, -, *, /): ")

    if choice == "+":
        print("Result is:", add(num1, num2))

    elif choice == "-":
        print("Result is:", subtract(num1, num2))

    elif choice == "*":
        print("Result is:", multiply(num1, num2))

    elif choice == "/":
        print("Result is:", divide(num1, num2))

    else:
        print("You chose the wrong operator")

main()