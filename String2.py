#2. Given a string, reverse each word individually without changing the word order.'''

s = input("Enter String: ")
words = ""
result = ""
for char in s:
    if char != " ":
        words = char + words
    else:
        result = result + words + " "
        words = ""

result = result + words
print("reversed string: ",result)