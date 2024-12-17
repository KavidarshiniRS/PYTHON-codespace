#57.	Write a program to check if an element exists in a tuple.
tup=eval(input("Enter a tuple:"))
ele=eval(input("Enter element to check availability:"))
if ele in tup:
    print("The element is present in the tuple.")
else:
    print("The elemtn is not present in the tuple.")