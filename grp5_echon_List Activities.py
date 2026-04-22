# 🔹 Activity 1: Create a List
fruits = ["apple", "banana", "cherry"]
print("Fruits:", fruits)


# 🔹 Activity 2: Access Items
fruits = ["apple", "banana", "cherry"]

# print first item
print("First item:", fruits[0])

# print last item
print("Last item:", fruits[-1])


# 🔹 Activity 3: List Length
colors = ["red", "blue", "green", "yellow"]

# use len()
print("Number of colors:", len(colors))


# 🔹 Activity 4: Change Item
fruits = ["apple", "banana", "cherry"]

# Replace "banana" with "orange"
fruits[1] = "orange"
print("Updated fruits:", fruits)


# 🔹 Activity 5: Add Items
fruits = ["apple", "banana"]

# Add "mango" to the list
fruits.append("mango")

# Insert "grape" at index 1
fruits.insert(1, "grape")

print("Fruits after adding:", fruits)


# 🔹 Activity 6: Remove Items
fruits = ["apple", "banana", "cherry"]

# Remove "banana"
fruits.remove("banana")

# Remove last item
fruits.pop()

print("Fruits after removing:", fruits)


# 🔹 Activity 7: For Loop
animals = ["dog", "cat", "bird"]

# Print each item
for animal in animals:
    print("Animal:", animal)


# 🔹 Activity 8: With Index
numbers = [10, 20, 30]

# Print index and value
for i, value in enumerate(numbers):
    print(i, ":", value)


# 🔹 Activity 9: Check if Item Exists
fruits = ["apple", "banana", "cherry"]

# Check if "banana" is in the list
if "banana" in fruits:
    print("Banana is in the list")
else:
    print("Banana is not in the list")


# 🔹 Activity 10: Sorting
numbers = [5, 2, 9, 1]

# Sort ascending
numbers.sort()
print("Ascending:", numbers)

# Sort descending
numbers.sort(reverse=True)
print("Descending:", numbers)


# 🔹 Activity 11: Copy List
list1 = ["a", "b", "c"]

# Create a copy of list1 into list2
list2 = list1.copy()

print("Original list:", list1)
print("Copied list:", list2)
