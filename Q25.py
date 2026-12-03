filename = input("Enter file name: ")
with open(filename, "w+") as file:
    file.write("Written using w+ mode.")
    file.seek(0)
    print(file.read())
