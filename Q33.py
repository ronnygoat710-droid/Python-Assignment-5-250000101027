filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        text = file.read()
    digits = special = 0
    for ch in text:
        if ch.isdigit():
            digits += 1
        elif not ch.isalnum() and not ch.isspace():
            special += 1
    print("Digits =", digits, "Special characters =", special)
except FileNotFoundError:
    print("File not found.")
