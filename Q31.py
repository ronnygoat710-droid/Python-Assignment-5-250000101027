filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        text = file.read()
    count = 0
    for ch in text.lower():
        if ch in "aeiou":
            count += 1
    print("Vowels =", count)
except FileNotFoundError:
    print("File not found.")
