
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

while True:
    print("1.Add  2.Subtract  3.Multiply  4.Divide  5.Exit")
    ch = input("Enter choice: ")

    if ch == "5":
        break

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    if ch == "1":
        print(add(a, b))
    elif ch == "2":
        print(subtract(a, b))
    elif ch == "3":
        print(multiply(a, b))
    elif ch == "4":
        if b == 0:
            print("Cannot divide by zero")
        else:
            print(divide(a, b))
