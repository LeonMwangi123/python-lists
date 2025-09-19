# Step 1: Create an empty list
my_list = []

# Step 2: Append elements 10, 20, 30, 40 to the list
my_list.append(10)   # List becomes [10]
my_list.append(20)   # List becomes [10, 20]
my_list.append(30)   # List becomes [10, 20, 30]
my_list.append(40)   # List becomes [10, 20, 30, 40]

# Step 3: Insert 15 at the second position (index 1)
my_list.insert(1, 15)  # List becomes [10, 15, 20, 30, 40]

# Step 4: Extend the list with another list [50, 60, 70]
my_list.extend([50, 60, 70])  # List becomes [10, 15, 20, 30, 40, 50, 60, 70]

# Step 5: Remove the last element
my_list.pop()  # Removes 70, list becomes [10, 15, 20, 30, 40, 50, 60]

# Step 6: Sort the list in ascending order
my_list.sort()  # List becomes [10, 15, 20, 30, 40, 50, 60]

# Step 7: Find and print the index of the value 30
index_of_30 = my_list.index(30)
print("Index of 30:", index_of_30)  # Output: Index of 30: 3

# Optional: Print the final list to see the result
print("Final list:", my_list)  # Output: Final list: [10, 15, 20, 30, 40, 50, 60]
