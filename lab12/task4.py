word = input("Please enter a word: ")

# Convert the word into a list
letters = list(word)
print(letters)

# Reverse the word
reverse_word = word[::-1]
print(reverse_word)

# Print original word
print(word)

# Check if palindrome
if word == reverse_word:
    print("palindrome")
else:
    print("not palindrome")
