#72.	Write a program to calculate the square of a number using a function.
def square(num):
    sq=num**2
    return sq
num=int(input("Enter any number to find its square:"))
print("The square of the given number is",square(num))