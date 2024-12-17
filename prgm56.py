#56.	Write a program to find the maximum and minimum elements in a tuple.
tup=eval(input("Enter a tuple:"))
max=min=tup[0]
for i in tup:
    if i>max:
        max=i
    elif i<min:
        min=i

print("Maximum number:",max)
print("Minimum number:",min)