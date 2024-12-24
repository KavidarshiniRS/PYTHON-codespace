#70.	Write a program to find the frequency of elements in a list using a dictionary.
lst=eval(input("Enter a list of integers:"))
dict={}
for i in lst:
    if i in dict:
        dict[i]+=1
    else:
        dict[i]=1
for i in dict:
    print(i,":",dict[i])