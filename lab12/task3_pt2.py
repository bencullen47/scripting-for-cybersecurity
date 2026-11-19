charset = ['f', 'a', 'b', 'c', 'j', 'i', 'e', '*', ')', '£', '2', '/', 's', 'o']

# Check whether the list contains 'e'
i = 0

while i < len(charset):
    if charset[i] == 'e':
        print("Character 'e' found!")
        break
    i += 1
