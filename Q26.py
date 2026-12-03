filename = input("Enter file name: ")
with open(filename, "a+") as file:
    file.write("Added using a+ mode.\n")
    file.seek(0)
    print(file.read())
