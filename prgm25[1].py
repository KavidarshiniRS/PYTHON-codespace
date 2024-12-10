#25.	Write a program to reverse a number.
num=int(input("Enter any number more than 2 digits:"))
rev=0
while num!=0:
    digit=num%10
    rev=rev*10+digit
    num//=10
print("Reversed number is",rev)