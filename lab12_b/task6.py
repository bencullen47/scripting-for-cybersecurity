numbers = [789, -4, 10, 20, 30, 50, 60, 80, 23]

smallest = numbers[0]
largest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

    if num > largest:
        largest = num

print("Smallest number:", smallest)
print("Largest number:", largest)
