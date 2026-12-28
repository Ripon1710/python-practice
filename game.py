import random
correct_number = int(random.randint(1,20))
count = 1
while True:
    try:
        guess_number = int(input("Guess a number (1-20): "))
        if correct_number == guess_number:
            print("Correct! you got it in", count, "tries. Well done!" )
            break
    
        elif correct_number > guess_number:
            print("Bigger")
        elif correct_number < guess_number:
            print("Smaller")
        count += 1
    except ValueError:
        print("Please write a number")