# Write a program to ccheck whether a triangle is valid based on its sides
s1=int(input("Enter side 1:"))
s2=int(input("Enter side 2:"))
s3=int(input("Enter side 3:"))
if s1+s2>=s3 and s2+s3>=s1 and s1+s3>=s2:
    print("The given dimensions is valid ")
else:
    print("The given dimensions is invalid")