#13.	Write a program to find the largest of three numbers.
n1=int(input("Enter 1st number:"))
n2=int(input("Enter 2nd number:"))
n3=int(input("Enter 3rd number:"))
large=0
lst=[n1,n2,n3]
for i in lst:
    if i>large:
        large=i
print("The largest among the three numbers is:",large)