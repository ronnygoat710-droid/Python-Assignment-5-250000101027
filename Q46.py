import os
folder = input("Enter directory path: ")
if os.path.isdir(folder):
    for name in os.listdir(folder):
        print(name)
else:
    print("Directory not found.")
