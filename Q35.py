filename = input("Enter file name: ")
word = input("Enter word to search: ")
try:
    with open(filename, "r") as file:
        content = file.read()
    if word.lower() in content.lower():
        print("Word exists in file.")
    else:
        print("Word does not exist.")
except FileNotFoundError:
    print("File not found.")
