#Write a program to merge two lists and sort them.
lst1=eval(input("Enter a list of any datatype:"))
lst2=eval(input("Enter a list of any datatype:"))
lst=lst1+lst2
print(lst)
lst.sort()
print("The sorted list is",lst)