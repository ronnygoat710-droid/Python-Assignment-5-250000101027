filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        content = file.read()
    print("Characters =", len(content))
except FileNotFoundError:
    print("File not found.")
