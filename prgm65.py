#65.	Write a program to check if a key exists in a dictionary.
dict={"maths":99,"English":89,"tamil":67,"cprogram":84,"os":77}
keys=list(dict.keys())
key=input("Enter key name to check availabiloty:")
if key in keys:
    print("The key exists in the dictionary.")
else:
    print("The key does not exist.")