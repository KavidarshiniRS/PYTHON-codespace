#Write a program to find the average of numbers in a list
lst=eval(input("Enter a list of integers:"))
sum=count=0
for i in lst:
    sum+=i
    count+=1
avg=sum/count
print("The average of the numbers in the list:",avg)
