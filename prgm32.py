#32.	Write a program to check if a string is a palindrome
s=input("Enter a string to check palindrome:")
rev=s[-1:-len(s)-1:-1]
if rev==s:
    print("The string is a palindrome!!")
else:
    print("The string is not a palindrome!!")
    