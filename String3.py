#3. Check whether a given string is a palindrome using indexing and slicing.

st = input("Enter String: ")

rev = st[::-1]

if st == rev:
    print("Palindrome")
else:
    print("Not Palindrome")