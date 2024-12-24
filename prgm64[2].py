#write a program to find the key with the maximum value in a dictionary.
dict={"maths":99,"English":89,"tamil":67,"cprogram":84,"os":77}
max=list(dict.values())[0]
key=list(dict.keys())[0]
for i in dict:
    if dict[i]>max:
        max=dict[i]
        key=i
print("The maximum value is",max)
print("The key with maximum value is",key)