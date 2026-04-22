def palindrome(s):
    s = str(s)
    return s == s[::-1]

print(palindrome("racecar"))
print(palindrome("hello"))
print(palindrome("madam"))