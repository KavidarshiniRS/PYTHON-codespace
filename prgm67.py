#67.	Write a program to sort a dictionary by values.
dict1 = {2:99,3:89,1:67,5:84,4:77}
sorted_dict = dict(sorted(dict1.items(), key=lambda item: item[1]))
print(sorted_dict)