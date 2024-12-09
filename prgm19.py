# Write a program to determine the type of a triangle (equilateral,isosceles, or sscalene)
s1=int(input("Enter side 1:"))
s2=int(input("Enter sdie 2:"))
s3=int(input("Enter side 3:"))
if s1==s2==s3:
    print("It is aan equilateral triangle ")
elif s1==s2 or s2==s3 or s1==s3:
    print("It is an isosceles triangle")
else:
    print("It is a scalene triangle ")