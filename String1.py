'''1. Write a program to count the number of
vowels, consonants, digits, and special characters in a given string.'''

s = input("Enter String: ")
vowels = consonants = digits = special = 0
for char in s:
    if char.lower() in "aeiou":
        vowels = vowels + 1
    elif char.isalpha():
        consonants = consonants + 1
    elif char.isdigit():
        digits = digits + 1
    else:
        special = special +1
print("vowels: ",vowels)
print("consonants: ",consonants)
print("digits: ",digits)
print("Special Characters: ",special)