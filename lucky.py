import random
import datetime
name = input("Name: ")
print(name + " lucky number: " + str(random.randint(1,100)))
print("Today: " + str(datetime.date.today()))