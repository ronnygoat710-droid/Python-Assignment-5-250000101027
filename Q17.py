source = input("Enter source file: ")
destination = input("Enter destination file: ")
try:
    with open(source, "r") as file:
        content = file.read()
    with open(destination, "w") as file:
        file.write(content)
    print("File copied.")
except FileNotFoundError:
    print("Source file not found.")
