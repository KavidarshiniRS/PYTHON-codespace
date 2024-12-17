#Write a program to check if a string is a valid python identifier
s=input("Enter a string:")
if s.isidentifier()==True:
    print("The entered string is a valid pyhton identifier!!")
else:
    print("The entered string is not a valid python identifier!!")