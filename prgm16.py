#16.	Write a program to classify a character as uppercase, lowercase, digit, or special character.
char=input("Enter a character:")
if char.isupper():
    print("The character is uppercased.")
elif char.islower():
    print("The character is lowercased.")
elif char.isdigit():
    print("The character is a digit.")
else:
    print("The character is a special character.")