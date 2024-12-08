#14.	Write a program to check if a year is a leap year.
year=int(input("Enter year to check leap year:"))
if year%4==0:
    print("It is a leap year.")
else:
    print("It is not a leap year.")
