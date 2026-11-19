# Ask the user to enter an integer
number = int(input("Please enter an integer: "))

# Check the number
if number > 50:
    print("The number greater than 50")

elif number > 30 and number <= 50:
    print("The number between 30 and 50")

else:
    print("The Number less than 30")
