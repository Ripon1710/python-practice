def divide(a,b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"
try:
    a = int(input("First: "))
    b = int(input("Secound: "))
    print("Result: ", divide(a,b))
except ValueError:
    print("Please write a number")
