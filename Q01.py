filename = input("Enter existing file name: ")
try:
    file = open(filename, "r")
    print(file.read())
    file.close()
except FileNotFoundError:
    print("File not found. Create the file first.")
