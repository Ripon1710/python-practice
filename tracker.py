expenses = []
def get_total(expenses):
    total = 0
    for e in expenses:
        total += e["amount"]
    return total
while True:
    print("1. Add expense")
    print("2. Show all")
    print("3. Total")
    print("4. Quit")
    choice = input("Choice: ")
    if choice == "4":
        print("Bye!")
        break
    elif choice == "1":
        try:
            item = input("Item: ")
            amount = int(input("Amount: "))
            expense = {"item": item, "amount": amount}
            expenses.append(expense)
            with open("expenses.txt", "a") as f:
                f.write(item + ": " + str(amount) + "\n")
            print("Added!")
        except ValueError:
            print("Please write a number")
    elif choice == "2":
        for e in expenses:
            print(e["item"] + ": " + str(e["amount"]))
    elif choice == "3":
        print("Total", get_total(expenses), "yen")
    