text = input("Enter text to save: ")
with open("user_text.txt", "w") as file:
    file.write(text)
print("Text saved.")
