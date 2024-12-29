#80.	Write a program to find the largest of three numbers using a function.

# Python program to find the largest

def maximum(x, y, z):

    if (x >= y) and (x >= z):

        largest = x

    elif (y >= x) and (y >= z):

        largest = y

    else:

        largest = z

    return largest

x=int(input("Enter number 1:"))
y=int(input("Enter number 2:"))
z=int(input("Enter number 3:"))
print("The largest number is",maximum(x,y,z))