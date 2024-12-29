#79.	Write a program to count vowels in a string using a function.
def vow(string):
    count=0
    for i in string:
        if i in "aeiouAEIOU":
            count+=1

    print(f"The string \'{string}\' contains {count} vowels!")

string=input("Enter a string to count vowel letters in it:")
vow(string)