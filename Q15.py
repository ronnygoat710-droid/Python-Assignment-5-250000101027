text = input("Enter text to append: ")
with open("user_text.txt", "a") as file:
    file.write("\n" + text)
print("Text appended.")
