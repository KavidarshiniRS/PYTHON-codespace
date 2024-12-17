#Write a program to find the largest number in a list.
#find average of numbers in a list

lst=eval(input("Enter a list of integers:"))
large=small=lst[0]
for i in lst:
    if i>large:
        large=i
    

print("Largest number:",large)
