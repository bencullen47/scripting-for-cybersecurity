# Given string
sentence = "The quick brown fox jumps over the lazy dog"

# Convert string into a list of words
words = sentence.split()

print(words)

# Create an empty list
new_list = []

# Find words longer than 3 characters
for word in words:
    if len(word) > 3:
        new_list.append(word)

# Print the result
print(new_list)
