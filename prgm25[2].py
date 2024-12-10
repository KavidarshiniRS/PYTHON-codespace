#25.	Write a program to reverse a number.
num=input("Enter any number more than 2 digits:")
rev=num[-1:-len(num)-1:-1]
print("Reversed number is",rev)