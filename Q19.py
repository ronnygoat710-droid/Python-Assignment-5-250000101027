n = int(input("Enter table number: "))
with open("table.txt", "w") as file:
    for i in range(1, 11):
        file.write(f"{n} x {i} = {n * i}\n")
print("Table saved in table.txt")
