# Write a program to calculate simple interest.
p=float(input("Enter principle amount:"))
r=int(input("Enter the rate of interest:"))
t=float(input("Enter the time period:"))
si=(p*r*t)/100
print("The simple interest is ",si)