filename = input("Enter file name: ")
word = input("Enter word: ")
try:
    with open(filename, "r") as file:
        words = file.read().split()
    count = 0
    for item in words:
        if item.strip(".,!?;:").lower() == word.lower():
            count += 1
    print("Occurrences =", count)
except FileNotFoundError:
    print("File not found.")
