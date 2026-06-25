#2a. Write a python code to create nested tuples. 

# 1. Create nested tuple with bike information
bike1 = ("Hunter 350", 349)
bike2 = ("Thunderbird 350", 346)
bike3 = ("Classic 350", 349)
nested_tuple = (bike1, bike2, bike3)
print("Nested Tuple:", nested_tuple)

# 2. Indexing
print("First bike tuple:", nested_tuple[0])
print("Name of second bike:", nested_tuple[1][0])

# 3. Negative indexing
print("Last bike tuple (negative index):", nested_tuple[-1])
print("Name of last bike:", nested_tuple[-1][0])

# 4. Loop through the nested tuple
print("\nAll Bikes:")
for bike in nested_tuple:
    print(f"Bike Name: {bike[0]}, Displacement: {bike[1]}cc")

# 5. Reverse the tuple
reversed_tuple = nested_tuple[::-1]
print("\nReversed Tuple:", reversed_tuple)

# 6. Slice the tuple (first two bikes)
sliced_tuple = nested_tuple[0:2]
print("Sliced Tuple (first two bikes):", sliced_tuple)

# 7. Concatenate another bike tuple
bike4 = ("GT 650", 648)
updated_tuple = nested_tuple + (bike4,)
print("After Concatenation:", updated_tuple)

# 8. Demonstrate immutability
try:
    nested_tuple[0][1] = 999  # Trying to change engine displacement code
except TypeError as e:
    print("\nTuple Immutability Test: Error occurred ->", e)

#2b. Write a python code to sort the nested tuple using sorted() function.

# Original nested tuple of bikes
nested_tuple = (
    ("GT 650", 648),
    ("Thunderbird 350", 346),
    ("Shotgun 650", 649),
    ("Classic 350", 349)
)

# Sorting the nested tuple by actual engine cc value (index 1)
sorted_bikes = sorted(nested_tuple, key=lambda x: x[1])

# Display the sorted result
print("Sorted Bikes (by engine displacement):", sorted_bikes)


#2c. Write a python code to copy or clone list.


# Original list of Royal Enfield bikes
original_list = ["Hunter 350", "Thunderbird 350", "Classic 350", "GT 650", "Shotgun 650"]

# Method 1: Using slicing
copy1 = original_list[:]

# Method 2: Using list() constructor
copy2 = list(original_list)

# Method 3: Using copy() method
copy3 = original_list.copy()

# Print all lists to show successful duplication
print("Original List:", original_list)
print("Copy using slicing:", copy1)
print("Copy using list():", copy2)
print("Copy using copy():", copy3)




#2d.Write a python code to check immutability property of python tuples.   



# Create a bike tuple
bike = ("Shotgun 650", 649)

# Try to modify an element in the tuple
try:
    bike[1] = 750  # Attempt to change engine capacity value
except TypeError as e:
    print("Tuple is immutable! Error:", e)

