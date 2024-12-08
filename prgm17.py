#17.	Write a program to calculate the grade of a student based on marks.
m1=eval(input("Enter subject 1 mark:"))
m2=eval(input("Enter subject 2 mark:"))
m3=eval(input("Enter subject 3 mark:"))
m4=eval(input("Enter subject 4 mark:"))
m5=eval(input("Enter subject 5 mark:"))
avg=(m1+m2+m3+m4+m5)/5
if avg >=90:
    print("A grade.")
elif avg>=75 and avg<90:
    print("B Grade.")
elif avg>45 and avg<75:
    print("C grade.")
else:
    print("Fail!")
