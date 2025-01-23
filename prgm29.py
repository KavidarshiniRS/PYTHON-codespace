#Write a program to find the largest and smallest digits in a number.
def find_largest_and_smallest(number):
    # Convert the number to a string to easily iterate over each digit
    num_str = str(number)
    
    # Initialize variables to store the largest and smallest digits
    largest_digit = int(num_str[0])
    smallest_digit = int(num_str[0])
    
    # Iterate over each character (digit) in the string representation of the number
    for digit in num_str:
        digit = int(digit)  # Convert the character back to an integer
        
        # Update largest and smallest digits if necessary
        if digit > largest_digit:
            largest_digit = digit
        if digit < smallest_digit:
            smallest_digit = digit
    
    return largest_digit, smallest_digit

# Example usage
number = int(input("Enter a number: "))
largest, smallest = find_largest_and_smallest(number)
print(f"The largest digit is: {largest}")
print(f"The smallest digit is: {smallest}")
