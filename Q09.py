filename = input("Enter file name: ")
word = input("Enter word to find: ")
try:
    with open(filename, "r") as file:
        for line in file:
            if word.lower() in line.lower():
                print(line, end="")
except FileNotFoundError:
    print("File not found.")
