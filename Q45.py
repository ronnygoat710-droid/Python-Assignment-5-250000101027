import os
folder = input("Enter new directory name: ")
if not os.path.exists(folder):
    os.mkdir(folder)
    print("Directory created.")
else:
    print("Directory already exists.")
