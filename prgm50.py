#50.	Write a program to rotate a list by N positions.
a = [1, 2, 3, 4, 5]

# Number of positions to rotate
n = 2 

for _ in range(n):
  
    a.insert(0, a.pop())  

print(a)