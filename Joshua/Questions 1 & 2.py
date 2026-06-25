#Question 1: [Implement the below given questions in a single python file]

# a. Create a tuple with 5 different elements and print it
re_tuple = ("Hunter 350", "Thunderbird 350", "Classic 350", "GT 650", "Shotgun 650")
print("a. Original RE Tuple:", re_tuple)

# b. Access the first and last elements using indexing
first_bike = re_tuple[0]
last_bike = re_tuple[-1]
print(f"b. First Bike: {first_bike} | Last Bike: {last_bike}")

# c. Slice a tuple and print the middle 3 elements
middle_three = re_tuple[1:4]
print("c. Middle 3 Bikes:", middle_three)

# d. Concatenate two tuples and print the result
new_launches = ("Himalayan 450", "Interceptor 650")
extended_garage = re_tuple + new_launches
print("d. Concatenated Garage Tuple:", extended_garage)

# e. Reverse a tuple using slicing
reversed_bikes = re_tuple[::-1]
print("e. Reversed Bike Tuple:", reversed_bikes)

# f. Count how many times an element appears in a tuple
count_classic = re_tuple.count("Classic 350")
print(f"f. Number of times 'Classic 350' appears: {count_classic}")

# g. Find the index of a specific element in a tuple
index_of_gt = re_tuple.index("GT 650")
print(f"g. Index of 'GT 650': {index_of_gt}")

# h. Check if an element exists in a tuple
exists = "Hunter 350" in re_tuple
print(f"h. Does 'Hunter 350' exist in our collection?: {exists}")

# i. Convert a list to a tuple
bike_list = ["Meteor 350", "Super Meteor 650"]
converted_tuple = tuple(bike_list)
print("i. Converted Tuple from List:", converted_tuple)

# j. Sort a tuple of numbers in ascending order
cc_tuple = (650, 350, 450, 500, 349)
sorted_cc = tuple(sorted(cc_tuple))
print("j. Sorted Engine Displacements (cc) Ascending:", sorted_cc)

# k. Repeat a tuple 3 times using the * operator
brand_tuple = ("Royal Enfield",)
repeated_brand = brand_tuple * 3
print("k. Repeated Tuple (3 times):", repeated_brand)

# l. Check the immutability property of tuples by trying to modify an element
print("l. Testing Tuple Immutability:")
try:
    re_tuple[1] = "Thunderbird 500"
except TypeError as e:
    print(f"   Caught expected error: {e} (Tuples are structurally frozen!)")


#Question 2: [Implement the below given questions in a single python file]


# a. Find the largest number in a list
engine_capacities = [349, 411, 452, 648]
largest_cc = max(engine_capacities)
print(f"a. The largest engine displacement in {engine_capacities} is: {largest_cc} cc")

# b. Remove duplicates from a list
duplicate_bikes = ["Classic 350", "Hunter 350", "Classic 350", "GT 650", "Hunter 350", "Shotgun 650"]
unique_bikes = list(set(duplicate_bikes))
print(f"b. Showroom inventory after removing duplicates: {unique_bikes}")

# c. Count how many even numbers are in a list
bike_cc_list = [349, 350, 452, 648, 500]
even_cc_count = sum(1 for cc in bike_cc_list if cc % 2 == 0)
print(f"c. Number of even-valued engine sizes in {bike_cc_list}: {even_cc_count}")

# d. Input 5 numbers and store them in a list. Then display the list.
print("d. Please enter 5 Royal Enfield engine cc sizes sequentially:")
user_list = []
for i in range(5):
    cc_input = float(input(f"   Enter CC value for model {i+1}: "))
    user_list.append(cc_input)
print("   Your custom configuration list is:", user_list)

# e. Write a function that returns the average of all numbers in a list
def calculate_average_cc(lst):
    return sum(lst) / len(lst) if lst else 0

sample_cc_list = [350, 350, 350, 650, 650]
avg_cc_result = calculate_average_cc(sample_cc_list)
print(f"e. The average engine displacement of {sample_cc_list} is: {avg_cc_result} cc")

# f. Convert a string into a list of characters using list()
target_bike = "Hunter"
char_list = list(target_bike)
print(f"f. String '{target_bike}' converted to character list: {char_list}")

# g. Join all elements of a list into a single string using join()
bike_words = ["Royal", "Enfield", "Shotgun", "650"]
joined_bike_name = " ".join(bike_words)
print(f"g. Joined list elements into brand name string: '{joined_bike_name}'")
