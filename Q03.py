filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        print(file.read(10))
except FileNotFoundError:
    print("File not found.")
