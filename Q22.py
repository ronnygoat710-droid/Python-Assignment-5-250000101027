filename = input("Enter file name to create/overwrite: ")
with open(filename, "w") as file:
    file.write("This file is opened in write mode.\n")
print("Write operation completed.")
