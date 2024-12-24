#74.	Write a program to check if a number is prime using a function.
def prime(num):
        if num > 1:
  
            for i in range(2, (num//2)+1):
      
                if (num % i) == 0:
                    print(num, "is not a prime number")
                    break
                else:
                    print(num, "is a prime number")
        elif num==1:
            print("1 is neither prime nor composite number...")
        else:
            print(num, "is not a prime number")
num=int(input("Enter a number to check if prime or not:"))
prime(num)