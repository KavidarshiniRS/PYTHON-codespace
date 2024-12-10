#28.	Write a program to calculate the sum of the digits of a number.
num=input("Enter a number:")
sum=0
for i in num:
    sum=sum+int(i)
print("The sum of digits of a number is",sum)