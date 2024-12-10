#write a program to count vowels and consonants in a string.
s=input("Enter a string:")
vowel=cons=0
for i in s:
    if i in "aeiouAEIUO":
        vowel+=1
    else:
        cons+=1
print("Number of vowels:",vowel)
print("Number of consonants:",cons)