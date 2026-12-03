import os
filename = input("Enter file name to delete: ")
if os.path.isfile(filename):
    os.remove(filename)
    print("File deleted.")
else:
    print("File not found.")
