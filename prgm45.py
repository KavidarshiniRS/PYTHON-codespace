#Write a program to count the occurance of element in a list.
lst=eval(input("Enter a list of integers:"))
dict={}
for i in lst:
    if i in dict:
        dict[i]+=1
    else:
        dict[i]=1
for i in dict:
    print(i,":",dict[i])