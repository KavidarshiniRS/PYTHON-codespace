#78.	Write a program to find the greatest common divisor (GCD) using a function.

def gcd(x,y):
    gcd = 1
    for i in range(1, min(x, y)):
        if x % i == 0 and y % i == 0:
            gcd = i
    
    print("GCD of", x, "and", y, "is", gcd)    

num1 = int(input("Enter number 1:"))
num2 = int(input("Enter number 2:"))
gcd(num1,num2)