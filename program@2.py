# 2: palindrome check
def is_palindrome(s):
    cleaned = ''.join(char.lower() for char in s if char.isalnum())

    return cleaned == cleaned[::-1]

print(is_palindrome("A man a plan a canal Panama"))
print(is_palindrome("driver"))
print(is_palindrome("World"))
print(is_palindrome("Hello"))
print(is_palindrome("No pain, no gain"))
print(is_palindrome(""))