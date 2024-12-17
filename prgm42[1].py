#Write a program to find the smallest number in a list.

small=lst[0]lst=eval(input("Enter a list of integers:"))
for i in lst:
    if i<small:
        small=i
    

print("Smallest number:",small)