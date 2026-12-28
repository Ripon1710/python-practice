def total_price(price, count):
    return price * count
price = int(input("How much? "))
count = int(input("which? "))
print("Total:", total_price(price, count))