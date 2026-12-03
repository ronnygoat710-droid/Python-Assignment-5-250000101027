names = ["Aman", "Riya", "Lakshya", "Neha", "Rahul"]
with open("students.txt", "w") as file:
    for name in names:
        file.write(name + "\n")
print("Five names written to students.txt")
