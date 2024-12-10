#22.	Write a program to print the sum of the first N natural numbers.
sum=0
n=int(input("Enter any natural number:"))
for i in range(1,n+1):
    sum+=i
print("The sum of first n natural numbers is",sum)