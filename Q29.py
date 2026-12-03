filename = input("Enter file name: ")
with open(filename, "w") as file:
    file.write("0123456789")
with open(filename, "r") as file:
    file.seek(5)
    print(file.read())
