source = input("Enter source file: ")
destination = input("Enter destination file: ")
try:
    with open(source, "r") as file:
        text = file.read()
    with open(destination, "w") as file:
        file.write(text.upper())
    print("Uppercase content saved.")
except FileNotFoundError:
    print("Source file not found.")
