try:
    a = int(input("First: "))
    b = int(input("Secound: "))
    print(a / b)
except ValueError:
    print("Please write a number")
except ZeroDivisionError:
    print("Cannot divide by zero")
