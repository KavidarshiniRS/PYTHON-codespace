#Write a program to find the frequency of each character in a string
s=input("Enter a string:")
dict={}
for i in s:
    if i in dict:
        dict[i]+=1
    else:
        dict[i]=1
for i in dict:
    print(i,":",dict[i])