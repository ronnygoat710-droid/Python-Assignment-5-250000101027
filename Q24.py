filename = input("Enter file name: ")
with open(filename, "w") as file:
    file.write("This is a read and write mode example.")
with open(filename, "r+") as file:
    print("Existing text:", file.read())
    file.seek(0, 2)
    file.write("\nAdded using r+ mode.")
print("Updated file.")
