filename = input("Enter file name: ")
with open(filename, "w") as file:
    file.write("Python file handling")
with open(filename, "r") as file:
    print("Position at start:", file.tell())
    file.read(6)
    print("Position after 6 characters:", file.tell())
