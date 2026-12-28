with open("diary.txt", "w") as f:
    f.write("I am learning python\n")
    f.write("Day 8 today")
with open("diary.txt", "r") as f:
    text = f.read()
print(text)
with open("diary.txt", "a") as f:
    f.write("\nFiles are easy")