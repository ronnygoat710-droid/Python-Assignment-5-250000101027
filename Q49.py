import os
old_name = input("Enter current file name: ")
new_name = input("Enter new file name: ")
if os.path.isfile(old_name):
    os.rename(old_name, new_name)
    with open(new_name, "r") as file:
        print(file.read())
else:
    print("File not found.")
