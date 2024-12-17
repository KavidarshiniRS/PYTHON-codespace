#Write a program to count the occurance of element in a list.
'''
merge two lists and sort them
check if an element exists in a list
find the secound largest number in a list
rotate a list by n positions.
lst=eval(input("Enter a list of"))'''

lst=eval(input("Enter a list of integers:"))
dict={}
for i in lst:
    if i in dict:
        dict[i]+=1
    else:
        dict[i]=1
for i in dict:
    print(i,":",dict[i])