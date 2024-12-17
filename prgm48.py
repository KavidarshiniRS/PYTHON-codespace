#48.	Write a program to check if an element exists in a list.
lst=eval(input("Enter a list of any datatype:"))
ele=eval(input("Enter an element to check availability:"))
if ele in lst:
    print("The element is present in the list")
else:
    print("The element is not present in the list")