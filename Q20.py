with open("natural_numbers.txt", "w") as file:
    for i in range(1, 101):
        file.write(str(i) + "\n")
print("Numbers 1 to 100 saved.")
