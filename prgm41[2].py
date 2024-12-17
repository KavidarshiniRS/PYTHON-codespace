#Write a program to find the largest number in a list
lst=eval(input("Enter a list of integers:"))
lst.sort()
print("Largest number is:",lst[-1])