import os
path = input("Enter a path: ")
if os.path.exists(path):
    print("Path exists.")
    print("Size in bytes =", os.path.getsize(path))
else:
    print("Path does not exist.")
