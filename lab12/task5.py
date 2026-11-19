# Create an empty list
a = []

# Ask how many elements the user wants
n = int(input("Enter number of elements of the list to be created: "))

# Get numbers from the user
for i in range(n):
    number = int(input())
    a.append(number)

# Create a new list with first and last elements
new_list = [a[0], a[-1]]

# Print the new list
print(new_list)
