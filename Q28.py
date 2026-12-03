filename = input("Enter file name: ")
with open(filename, "w") as file:
    file.write("ABCDEFGHIJ")
with open(filename, "r") as file:
    file.seek(4)
    print("Position:", file.tell())
    print("Remaining text:", file.read())
