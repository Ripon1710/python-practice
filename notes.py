note = input("Your note: ")
with open("note.txt", "a") as f:
    f.write(note + "\n" )
with open("note.txt", "r") as f:
    text = f.read()
print(text)