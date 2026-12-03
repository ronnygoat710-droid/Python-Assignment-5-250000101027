file1 = input("Enter first file: ")
file2 = input("Enter second file: ")
file3 = input("Enter destination file: ")
try:
    with open(file1, "r") as f:
        text1 = f.read()
    with open(file2, "r") as f:
        text2 = f.read()
    with open(file3, "w") as f:
        f.write(text1 + "\n" + text2)
    print("Files merged.")
except FileNotFoundError:
    print("One of the source files was not found.")
