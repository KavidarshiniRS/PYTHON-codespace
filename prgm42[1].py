#Write a program to find the smallest number in a list.

lst=eval(input("Enter a list of integers:"))
small =lst[0]
for i in lst:
    if i<small:
        small=i
    

print("Smallest number:",small)