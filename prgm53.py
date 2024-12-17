#53.	Write a program to count occurrences of an element in a tuple.
tup=eval(input("Enter a tuple:"))
dict={}
for i in tup:
    if i in dict:
        dict[i]+=1
    else:
        dict[i]=1

print(dict)