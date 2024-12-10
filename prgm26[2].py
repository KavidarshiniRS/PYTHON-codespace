#26.	Write a program to check if a number is a palindrome.
num=input("Enter a number:")
rev=num[-1:-len(num)-1:-1]
if num==rev:
    print("The number is a palidrome!!")
else:
    print("The number is not a palindrome!!")