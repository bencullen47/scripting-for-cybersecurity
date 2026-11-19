a = [10, 20, 30, 20, 10, 50, 60, 40, 80, 50, 40]

# Create an empty list
new_list = []

# Check for duplicates
for number in a:
    if number not in new_list:
        new_list.append(number)

# Print the list without duplicates
print(new_list)
