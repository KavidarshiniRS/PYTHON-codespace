#49.	Write a program to find the second largest number in a list.
lst=eval(input("Enter a list of integers:"))
lst.sort()
print("The second largest number is",lst[-2])