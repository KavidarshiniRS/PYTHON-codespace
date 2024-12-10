#28.	Write a program to calculate the sum of the digits of a number.
num=int(input("Enter a number:"))
sum=0
while num!=0:
    sum+=num%10
    num//=10
print("The sum of digits is",sum)