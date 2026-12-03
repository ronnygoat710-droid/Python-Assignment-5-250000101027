filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        text = file.read()
    upper = lower = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
    print("Uppercase =", upper, "Lowercase =", lower)
except FileNotFoundError:
    print("File not found.")
