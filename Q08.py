filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        words = file.read().split()
    print("Words =", len(words))
except FileNotFoundError:
    print("File not found.")
