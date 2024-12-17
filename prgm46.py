#Write a program to remove duplicates from a list.
lst=eval(input("Enter a list of any datatype:"))
updated_lst=list(dict.fromkeys(lst))
print(updated_lst)
