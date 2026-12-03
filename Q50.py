import os
filename = "temporary_demo.txt"
with open(filename, "w") as file:
    file.write("This is a temporary file.")
with open(filename, "r") as file:
    print("File contents:", file.read())
# The file is automatically closed after each with block.
os.remove(filename)
print("File closed and deleted.")
