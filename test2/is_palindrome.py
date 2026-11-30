def is_palindrome(text):
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]
print(is_palindrome("Level"));              # True
print(is_palindrome("Never odd or even"));  # True
print(is_palindrome("python"));             # False
print(is_palindrome(""));                   # True
