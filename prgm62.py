#Program to add and remove elements from dictionary.
# Function to add a new element to the dictionary
def add_element(my_dict, key, value):
    my_dict[key] = value
    print(f"Element added: {key}: {value}")
    return my_dict

# Function to remove an element from the dictionary
def remove_element(my_dict, key):
    if key in my_dict:
        del my_dict[key]
        print(f"Element with key '{key}' removed.")
    else:
        print(f"Key '{key}' not found in the dictionary.")
    return my_dict

# Example usage
my_dict = {'a': 1, 'b': 2, 'c': 3}

# Adding an element
print("Before adding an element:", my_dict)
my_dict = add_element(my_dict, 'd', 4)
print("After adding an element:", my_dict)

# Removing an element
print("\nBefore removing an element:", my_dict)
my_dict = remove_element(my_dict, 'b')
print("After removing an element:", my_dict)

# Attempting to remove a non-existing element
print("\nAttempting to remove a non-existing element:")
my_dict = remove_element(my_dict, 'x')
