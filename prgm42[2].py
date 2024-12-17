#Write a program to find the smallest number in a list.
lst=eval(input("Enter a list of integers:"))
lst.sort()
print("Smallest number is",lst[0])